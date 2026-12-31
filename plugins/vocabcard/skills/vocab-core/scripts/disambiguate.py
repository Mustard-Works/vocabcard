"""Select one candidate sense for a grade band and print a ``vocabcard.rank/v1`` document.

Usage:
    python3 disambiguate.py --fetch <document.json|-> --grade-band <band>
        [--strict-edition] [--allow-flagged <candidate_index> ...]

The input is a saved ``vocabcard.fetch/v1`` document; this script opens no index
and imports no database or network module, so a rank is reproducible from a file.
Three eligibility rules run in order — tag exclusion (school bands, falls back
with a warning), definition validity (all bands, refuses) and the content floor
(school bands, refuses) — and the candidates that survive are ranked by one
integer term: whether a clean 4-18-token example contains the headword, exactly
or as a regular inflection. That term is a card-readiness signal, not a grade
signal and not a sense signal: an example can illustrate another sense.

The pick is a **proposal**. When the top score ties, the document's own order
(``pos asc, etymology_number asc, sense_index asc``) decides, and
``selected.tie`` records that it did; the score and the margin are invariant
under reordering, the pick is not. The content list is a floor, not a content
clearance, and it changes nothing about the approval seal.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

SCHEMA = "vocabcard.rank/v1"
FETCH_SCHEMA = "vocabcard.fetch/v1"
BANDS = ("k-2", "3-5", "6-8", "9-12", "college", "gre", "custom")
SCHOOL_BANDS = ("k-2", "3-5", "6-8", "9-12")
EXPECTED_EDITION = {
    "k-2": "simple-enwiktionary",
    "3-5": "simple-enwiktionary",
    "6-8": "enwiktionary",
    "9-12": "enwiktionary",
    "college": "enwiktionary",
    "gre": "enwiktionary",
    "custom": None,
}
#: The six tags a school-band deck excludes, in code-point order for the record.
EXCLUDED_TAGS = ("archaic", "dialectal", "obsolete", "rare", "slang", "vulgar")
CONTENT_LIST_ID = "vocabcard.content-flags/v1"
CONTENT_FLAGS_PATH = Path(__file__).resolve().parent.parent / "data" / "content_flags.txt"
EXAMPLE_WEIGHT = 10
EXAMPLE_TOKENS = (4, 18)
VOWELS = "aeiou"
#: Longest-first, so ``past tense and past participle`` wins before ``past tense``.
FORM_OF_TERMS = (
    "past tense and past participle",
    "past and past participle",
    "third-person singular",
    "third person singular",
    "present participle",
    "past participle",
    "simple present",
    "simple past",
    "past tense",
    "comparative",
    "superlative",
    "misspelling",
    "alternative",
    "alternate",
    "negative",
    "singular",
    "plural",
)
_TERM_PATTERN = "|".join(re.escape(term) for term in FORM_OF_TERMS)
_FORM_OF_RE = re.compile(rf"^(?:(?:the|a|an) )?(?:{_TERM_PATTERN})(?: (?:form|spelling))? of\b")
_USED_TO_FORM_RE = re.compile(rf"^used to form the (?:{_TERM_PATTERN}) of\b")
_VERB_BE_RE = re.compile(r"^(?:a|the) (?:(?:present-tense|past-tense) )?form of the verb be\b")
_STUB_NOTICES = (
    "this short section needs someone",
    "this short entry needs someone",
    "template:",
)
_CATEGORY_RE = re.compile(r"[a-z][a-z-]*")


class RankError(Exception):
    """A failure that ends the run with exit code 1 and one stderr line."""


class Refusal(RankError):
    """The word has no eligible candidate; its message is the whole record of that word."""


class UsageError(Exception):
    """A misuse that ends the run with exit code 2 and one stderr line."""


class ContentListError(RankError):
    """The shipped content list is missing or malformed."""


class StrictEdition(RankError):
    """A ``--strict-edition`` mismatch: its warning line is the whole output."""


def emit(message: str) -> None:
    """Write one diagnostic line to stderr under the script's name."""
    sys.stderr.write(f"disambiguate.py: {message}\n")


def tokenize(text: str) -> list[str]:
    """Return the casefolded maximal ``str.isalnum()`` runs of one text.

    A second copy of v0.2.0's token rule (``index_kaikki.tokenize``), because
    this module may not import that one; ``tests/test_disambiguate.py`` pins the
    two together on a fixed table.
    """
    tokens: list[str] = []
    current: list[str] = []
    for character in text:
        if character.isalnum():
            current.append(character)
            continue
        if current:
            tokens.append("".join(current).casefold())
            current = []
    if current:
        tokens.append("".join(current).casefold())
    return tokens


def first_gloss(candidate: dict[str, Any]) -> str:
    """Return the candidate's first gloss, the text the card would print."""
    glosses = candidate.get("glosses")
    if isinstance(glosses, list) and glosses and isinstance(glosses[0], str):
        return glosses[0]
    definition = candidate.get("definition")
    if isinstance(definition, dict) and isinstance(definition.get("text"), str):
        return definition["text"]
    return ""


def normalize_gloss(text: str) -> str:
    """Strip one leading colon, trim, collapse whitespace runs, and case-fold."""
    if text.startswith(":"):
        text = text[1:]
    return " ".join(text.split()).casefold()


def validity_reason(candidate: dict[str, Any]) -> str | None:
    """Return the one validity reason this candidate carries, or ``None``.

    Precedence is ``proper_noun`` > ``form_of`` > ``stub``; the classes are what
    "not a definition" means in this contract and the recall is incomplete.
    """
    if candidate.get("pos") == "name":
        return "proper_noun"
    gloss = normalize_gloss(first_gloss(candidate))
    if _FORM_OF_RE.match(gloss) or _USED_TO_FORM_RE.match(gloss) or _VERB_BE_RE.match(gloss):
        return "form_of"
    if not gloss or gloss.startswith(_STUB_NOTICES):
        return "stub"
    return None


def load_content_list(path: Path) -> tuple[list[tuple[str, str]], str]:
    """Return the content list's ``(term, category)`` entries and its SHA-256.

    The parser iterates the file in order and builds no ``set``; a missing or
    unreadable file, invalid UTF-8, a malformed line, a duplicate or out-of-order
    term, a term that is not one casefolded token, an unknown category shape or
    an empty list raises :class:`ContentListError` naming the file and line.
    """
    try:
        data = path.read_bytes()
    except OSError as exc:
        raise ContentListError(f"{path}: {exc.strerror or exc}") from None
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        raise ContentListError(f"{path}: not valid UTF-8") from None
    entries: list[tuple[str, str]] = []
    previous: str | None = None
    for number, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        fields = line.split("\t")
        if len(fields) != 2:
            raise ContentListError(f"{path}:{number}: expected <term><TAB><category>")
        term, category = fields
        if not term or not term.isalnum() or term != term.casefold():
            raise ContentListError(f"{path}:{number}: {term!r} is not one casefolded token")
        if not _CATEGORY_RE.fullmatch(category):
            raise ContentListError(f"{path}:{number}: bad category {category!r}")
        if previous is not None and term <= previous:
            raise ContentListError(
                f"{path}:{number}: terms must be unique and in code-point order ({term!r})"
            )
        previous = term
        entries.append((term, category))
    if not entries:
        raise ContentListError(f"{path}: content list is empty")
    return entries, hashlib.sha256(data).hexdigest()


def content_match(
    candidate: dict[str, Any], entries: list[tuple[str, str]]
) -> dict[str, list[str]] | None:
    """Return the flagged terms and categories for this candidate, or ``None``.

    A candidate is content-flagged when a whole token of its first gloss equals a
    listed term — casefolded token equality, never a substring.
    """
    tokens = tokenize(first_gloss(candidate))
    terms: list[str] = []
    categories: list[str] = []
    for term, category in entries:
        if term not in tokens:
            continue
        if term not in terms:
            terms.append(term)
        if category not in categories:
            categories.append(category)
    if not terms:
        return None
    return {"terms": sorted(terms), "categories": sorted(categories)}


def inflections(headword: str, pos: str) -> tuple[str, ...]:
    """Return the regular inflected forms a candidate's part of speech admits.

    Only the forms the contract enumerates: no irregular form, no stemming
    library, no external lexicon, and no suffix the part of speech cannot take.
    """
    if not headword.isalpha():
        return ()
    forms: list[str] = []

    def add(form: str) -> None:
        if form and form not in forms:
            forms.append(form)

    final_y_after_consonant = (
        len(headword) > 1 and headword.endswith("y") and headword[-2] not in VOWELS
    )
    doubled = (
        len(headword) > 2
        and headword[-1] not in VOWELS
        and headword[-2] in VOWELS
        and headword[-3] not in VOWELS
        and headword[-1] not in "wxy"
    )
    ends_with_e = headword.endswith("e")

    def noun_forms() -> None:
        add(headword + "s")
        add(headword + "es")
        if final_y_after_consonant:
            add(headword[:-1] + "ies")

    def verb_forms() -> None:
        noun_forms()
        add(headword + "ed")
        add(headword + "d")
        if final_y_after_consonant:
            add(headword[:-1] + "ied")
        add(headword + "ing")
        if ends_with_e:
            add(headword[:-1] + "ing")
        if doubled:
            add(headword + headword[-1] + "ed")
            add(headword + headword[-1] + "ing")

    def comparative_forms() -> None:
        add(headword + "er")
        add(headword + "est")
        if ends_with_e:
            add(headword[:-1] + "er")
            add(headword[:-1] + "est")
        if final_y_after_consonant:
            add(headword[:-1] + "ier")
            add(headword[:-1] + "iest")
        if doubled:
            add(headword + headword[-1] + "er")
            add(headword + headword[-1] + "est")

    if pos in ("noun", "name"):
        noun_forms()
    elif pos == "abbrev":
        add(headword + "s")
    elif pos == "verb":
        verb_forms()
    elif pos == "adj":
        verb_forms()
        comparative_forms()
    elif pos == "adv":
        comparative_forms()
    return tuple(forms)


def example_match_kind(text: str, headword: str, pos: str) -> str | None:
    """Return ``"exact"``, ``"inflected"`` or ``None`` for one example sentence.

    This is the bare token comparison and is recorded whether or not the example
    is clean or inside the window; only the score requires the clean 4-18 test.
    """
    tokens = tokenize(text)
    if headword in tokens:
        return "exact"
    if any(form in tokens for form in inflections(headword, pos)):
        return "inflected"
    return None


def is_clean(text: str) -> bool:
    """Return whether an example is strip-equal and free of control characters."""
    if text != text.strip():
        return False
    return not any(ord(character) < 0x20 or 0x7F <= ord(character) <= 0x9F for character in text)


def read_document(source: str) -> dict[str, Any]:
    """Read and check one fetch document, raising the contract's failure classes."""
    if source == "-":
        data = sys.stdin.buffer.read()
    else:
        try:
            data = Path(source).read_bytes()
        except OSError as exc:
            raise UsageError(f"{source}: {exc.strerror or exc}") from None
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        raise RankError("input is not valid UTF-8") from None
    try:
        document = json.loads(text)
    except ValueError:
        raise RankError("input is not valid JSON") from None
    if not isinstance(document, dict):
        raise RankError(f"unsupported schema {type(document).__name__}")
    if document.get("schema") != FETCH_SCHEMA:
        raise RankError(f"unsupported schema {document.get('schema')!r}")
    if document.get("found") is not True:
        raise RankError(f"{document.get('word', '')}: document carries found: false")
    candidates = document.get("candidates")
    if not isinstance(candidates, list) or not candidates:
        raise RankError(f"{document.get('word', '')}: document carries no candidates")
    for index, candidate in enumerate(candidates):
        if not isinstance(candidate, dict):
            raise RankError(f"candidate {index} is not an object")
        sense_index = candidate.get("sense_index")
        if isinstance(sense_index, bool) or not isinstance(sense_index, int) or sense_index < 0:
            raise RankError(f"candidate {index}: sense_index is not a non-negative integer")
        pos = candidate.get("pos")
        if not isinstance(pos, str) or not pos:
            raise RankError(f"candidate {index}: pos is not a non-empty string")
    return document


def edition_block(document: dict[str, Any], band: str) -> tuple[dict[str, Any], str | None]:
    """Return the ``edition`` record and a mismatch line when there is one."""
    index = document.get("index")
    actual = index.get("edition") if isinstance(index, dict) else None
    expected = EXPECTED_EDITION[band]
    candidates = document["candidates"]
    mismatched = [
        position
        for position, candidate in enumerate(candidates)
        if candidate.get("edition") != actual
    ]
    matches = (expected is None or actual == expected) and not mismatched
    block = {
        "expected": expected,
        "actual": actual,
        "matches": matches,
        "mismatched_candidates": mismatched,
    }
    if matches:
        return block, None
    line = (
        f"{document['word']}: edition mismatch (expected {expected or 'none'}, "
        f"got {actual}); continuing"
    )
    return block, line


def tag_reasons(candidate: dict[str, Any]) -> list[str]:
    """Return the excluded tags this candidate carries, as written, in document order."""
    tags = candidate.get("tags")
    if not isinstance(tags, list):
        return []
    return [tag for tag in tags if isinstance(tag, str) and tag.casefold() in EXCLUDED_TAGS]


def candidate_entry(
    position: int, candidate: dict[str, Any], score: int, tokens: int | None, match: str | None
) -> dict[str, Any]:
    """Return one ranked entry: the candidate plus its one score component."""
    return {
        "candidate_index": position,
        "sense_index": candidate["sense_index"],
        "pos": candidate["pos"],
        "score": score,
        "components": {"example": score},
        "example_tokens": tokens,
        "example_match": match,
        "definition": first_gloss(candidate),
    }


def rank_document(
    document: dict[str, Any],
    args: argparse.Namespace,
    entries: list[tuple[str, str]],
    digest: str,
) -> dict[str, Any]:
    """Apply the three eligibility rules, rank what is left, and return the document."""
    word = str(document["word"])
    band = args.grade_band
    candidates: list[dict[str, Any]] = document["candidates"]
    headword = document.get("word_key")
    if not isinstance(headword, str) or not headword:
        headword = word.casefold()
    headword = headword.casefold()

    edition, mismatch_line = edition_block(document, band)
    if mismatch_line is not None:
        if args.strict_edition:
            raise StrictEdition(mismatch_line)
        sys.stderr.write(mismatch_line + "\n")

    # 1. Tag exclusion: falls back with a warning rather than emptying the set.
    exclusion_applied = band in SCHOOL_BANDS
    tag_hits = [tag_reasons(candidate) for candidate in candidates]
    tag_excluded = [i for i, hits in enumerate(tag_hits) if hits] if exclusion_applied else []
    fallback = exclusion_applied and len(tag_excluded) == len(candidates)
    if fallback:
        tag_excluded = []
        matched_tags: list[str] = []
        for hits in tag_hits:
            for tag in hits:
                if tag not in matched_tags:
                    matched_tags.append(tag)
        sys.stderr.write(
            f"{word}: every candidate carries an excluded tag "
            f"({', '.join(sorted(matched_tags))}); ranking them anyway\n"
        )
    exclusion = {
        "applied": exclusion_applied,
        "tags": list(EXCLUDED_TAGS) if exclusion_applied else [],
        "fallback": fallback,
    }

    # 2. Definition validity: band-independent, and it refuses rather than falls back.
    validity = [validity_reason(candidate) for candidate in candidates]
    validity_eligible = [i for i, reason in enumerate(validity) if reason is None]

    # 3. The content floor: school bands only, recorded, and it refuses too.
    flagged: dict[int, dict[str, list[str]]] = {}
    matches: list[dict[str, Any]] = []
    if band in SCHOOL_BANDS:
        for position, candidate in enumerate(candidates):
            found = content_match(candidate, entries)
            if found is None:
                continue
            flagged[position] = found
            matches.append(
                {
                    "candidate_index": position,
                    "categories": found["categories"],
                    "terms": found["terms"],
                }
            )

    allowed = validate_override(args.allow_flagged, band, flagged, len(candidates))
    for position in allowed:
        categories = ", ".join(f"content:{name}" for name in flagged[position]["categories"])
        sys.stderr.write(f"{word}: content override allowed candidate {position} ({categories})\n")

    eligible = [
        position
        for position in validity_eligible
        if position not in tag_excluded and (position not in flagged or position in allowed)
    ]
    if not eligible:
        raise Refusal(refusal_line(word, validity, flagged))

    # Score every eligible candidate.
    ranked: list[dict[str, Any]] = []
    for position in eligible:
        candidate = candidates[position]
        example = candidate.get("example")
        text = example.get("text") if isinstance(example, dict) else None
        if isinstance(text, str):
            tokens: int | None = len(text.split())
            match = example_match_kind(text, headword, candidate["pos"])
            score = (
                EXAMPLE_WEIGHT
                if match is not None
                and is_clean(text)
                and EXAMPLE_TOKENS[0] <= tokens <= EXAMPLE_TOKENS[1]
                else 0
            )
        else:
            tokens, match, score = None, None, 0
        ranked.append(candidate_entry(position, candidate, score, tokens, match))
    ranked.sort(key=lambda entry: (-entry["score"], entry["candidate_index"]))

    top = ranked[0]["score"]
    margin = top - ranked[1]["score"] if len(ranked) > 1 else 0
    tie = margin == 0 and len(ranked) > 1
    selected = dict(ranked[0])
    selected["margin"] = margin
    selected["tie"] = tie
    if tie:
        tied = sorted(entry["candidate_index"] for entry in ranked if entry["score"] == top)
        sys.stderr.write(
            f"{word}: top score {top} ties candidates {', '.join(str(i) for i in tied)}\n"
        )

    excluded: list[dict[str, Any]] = []
    for position, candidate in enumerate(candidates):
        if position in eligible:
            continue
        reasons: list[str] = []
        if exclusion_applied:
            reasons.extend(f"tag:{tag}" for tag in tag_hits[position])
        if validity[position] is not None:
            reasons.append(validity[position])
        if position in flagged:
            reasons.extend(f"content:{name}" for name in flagged[position]["categories"])
        excluded.append(
            {
                "candidate_index": position,
                "sense_index": candidate["sense_index"],
                "pos": candidate["pos"],
                "definition": first_gloss(candidate),
                "reasons": sorted(reasons),
                "tags": [tag for tag in candidate.get("tags", []) if isinstance(tag, str)],
            }
        )

    return {
        "schema": SCHEMA,
        "word": word,
        "word_key": headword,
        "grade_band": band,
        "candidate_count": len(candidates),
        "edition": edition,
        "scoring": {
            "tie_break": "input_order",
            "grade_signal": "none",
            "band_dependent": [],
            "band_effects": [
                "edition_warning",
                "exclusion_eligibility",
                "content_eligibility",
            ],
            "tables": {"aoa": "unavailable"},
            "weights": {"example": EXAMPLE_WEIGHT},
            "rules": {
                "example_tokens": list(EXAMPLE_TOKENS),
                "example_match": ["exact", "inflected"],
                "input_order": "pos asc, etymology_number asc, sense_index asc",
                "tokenizer": "unicode-alnum-casefold",
                "validity": "first_gloss_not_form_of_stub_or_name",
                "content": "first_gloss_token_not_in_content_list",
            },
        },
        "exclusion": exclusion,
        "content": {
            "applied": band in SCHOOL_BANDS,
            "list": CONTENT_LIST_ID,
            "list_sha256": digest,
            "matches": matches,
            "override": {"applied": bool(allowed), "candidates": allowed},
        },
        "selected": selected,
        "ranked": ranked,
        "excluded": excluded,
    }


def validate_override(
    named: list[int], band: str, flagged: dict[int, dict[str, list[str]]], count: int
) -> list[int]:
    """Return the ascending allowed indexes, or raise :class:`UsageError` on misuse."""
    if not named:
        return []
    if band not in SCHOOL_BANDS:
        raise UsageError(f"--allow-flagged does not apply to the {band} band")
    seen: list[int] = []
    for position in named:
        if position in seen:
            raise UsageError(f"--allow-flagged {position}: index named twice")
        if position < 0 or position >= count:
            raise UsageError(f"--allow-flagged {position}: index out of range")
        if position not in flagged:
            raise UsageError(f"--allow-flagged {position}: the content rule did not flag it")
        seen.append(position)
    return sorted(seen)


def refusal_line(
    word: str, validity: list[str | None], flagged: dict[int, dict[str, list[str]]]
) -> str:
    """Return the one-line refusal, validity first and content second."""
    counts: dict[str, int] = {}
    for reason in validity:
        if reason is not None:
            counts[reason] = counts.get(reason, 0) + 1
    if not any(reason is None for reason in validity):
        details = ", ".join(
            f"{reason} {counts[reason]}"
            for reason in ("form_of", "stub", "proper_noun")
            if reason in counts
        )
        return (
            f"{word}: no candidate carries a definition ({details}); "
            "this entry is out of scope for a base-form common-word list"
        )
    category_counts: dict[str, int] = {}
    for found in flagged.values():
        for category in found["categories"]:
            category_counts[category] = category_counts.get(category, 0) + 1
    details = ", ".join(
        f"content:{name} {category_counts[name]}" for name in sorted(category_counts)
    )
    return (
        f"{word}: no candidate carries an unflagged definition ({details}); "
        "this entry is out of scope for a school-band deck"
    )


def main(argv: list[str] | None = None) -> int:
    """Print one rank document and return the process exit code."""
    parser = argparse.ArgumentParser(
        prog="disambiguate.py",
        description="Select one candidate sense for a grade band and print its rank document.",
    )
    parser.add_argument("--fetch", required=True, help="a vocabcard.fetch/v1 document, or -")
    parser.add_argument("--grade-band", required=True, choices=BANDS, help="the band to rank for")
    parser.add_argument(
        "--strict-edition",
        action="store_true",
        help="exit 1 on an edition mismatch instead of warning",
    )
    parser.add_argument(
        "--allow-flagged",
        action="append",
        type=int,
        default=[],
        metavar="<candidate_index>",
        help="allow one content-flagged candidate through (repeatable)",
    )
    args = parser.parse_args(argv)

    try:
        entries, digest = load_content_list(CONTENT_FLAGS_PATH)
        document = read_document(args.fetch)
        ranked = rank_document(document, args, entries, digest)
    except ContentListError as exc:
        emit(str(exc))
        return 1
    except (Refusal, StrictEdition) as exc:
        sys.stderr.write(f"{exc}\n")
        return 1
    except RankError as exc:
        emit(str(exc))
        return 1
    except UsageError as exc:
        emit(str(exc))
        return 2

    text = json.dumps(ranked, sort_keys=True, ensure_ascii=False)
    sys.stdout.buffer.write((text + "\n").encode("utf-8"))
    sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
