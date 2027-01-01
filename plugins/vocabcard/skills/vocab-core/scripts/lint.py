"""Lint a VocabCard deck for the questions the schema and the validator cannot ask.

Usage::

    python3 lint.py <deck.yaml> [--allow-draft] [--strict]

The validator proves the document matches the schema and its four named
invariants. This tool asks the questions a schema cannot express:

* is every required provenance value filled in, and does each licence and id
  match the ``example_source`` it is paired with;
* does an approved card still hash to its seal;
* do a card's ``n`` values ascend, and does each teaching week fill its sheets;
* does each card's text fit the band's budget with its floors (§5.1 of the v0.6.0
  mission): at most two sentences, at least one non-space character and at least
  four whitespace words in the definition, at least four whitespace words in the
  example, and ``len(definition) + len(example_sentence)`` within the band's ``B``.

Every defect is one line. Errors use ``validate.py``'s ``<json-path>: <message>``
shape and are sorted by ``(path, message)``; warnings carry a ``warning: ``
prefix, sort after the errors, and never fail unless ``--strict`` was asked for.
Every line is escaped with the validator's ``escape_message`` rule, so a value
containing a newline cannot forge a second line. A clean deck prints nothing.

It runs after ``validate.py`` and does not repeat it. The deck is loaded through
the validator's own ``load_deck`` — imported from this script's directory with
``importlib.util.spec_from_file_location`` — so the 1 MiB cap, the 1000-alias
cap, strict UTF-8 and duplicate-key refusal are one implementation. A deck the
loader refuses exits 1 with the validator's one-line message; a document that
loads but is not deck-shaped (no ``cards`` list, a card without a
``provenance`` object) exits 1 with ``(document): not a deck lint can read; run
validate.py first``.

The approval digest is ``approval_hash.py``'s own function, loaded the same
way: one canonical form in the project, never two. A card the seal cannot
canonicalise — a missing sealed field, an ``example_source`` outside the four
values — is diagnosed by ``validate.py``; lint does not invent a second wording
for it and never raises, it only skips the hash rule for that card.

The rules, and nothing more:

=======================================  =====================================
error                                    diagnostic
=======================================  =====================================
``approval_hash`` null, no ``--allow-draft``  ``not approved``
hash present but not the recomputed digest    ``does not match the card text (hash_mismatch)``
required provenance string empty          ``empty (provenance_incomplete)``
``definition_license`` not the SPDX form   ``expected CC-BY-SA-4.0 (SPDX form), found <x>``
``example_license`` contradicts its source  ``<source> requires <licence>, found <x>``
``example_id`` contradicts its source     ``<source> requires <null|a non-empty id>, found <x>``
``n`` repeats an earlier card             ``duplicate <n> (n_unique)``
=======================================  =====================================

The text-budget rules, each one error naming the rule (§5.1 of the v0.6.0 mission):

=================================  ==================================================
rule                               fails when
=================================  ==================================================
``definition_sentences``           the definition carries more than two sentences
``definition_floor``               it has no character other than whitespace
``definition_min_words``           it carries fewer than four whitespace words
``example_floor``                  the example carries fewer than four whitespace words
``shared_budget``                  definition + example exceed the band's ``B``
``budget_unmeasured``              the deck's ``(grid, type_scale)`` was never measured
``budget_page_unmeasured``         the page is not the measured Letter (**warning**)
=================================  ==================================================

The five text-budget rules count exactly as the mission's §5.1 does, and the
counts are the whole contract:

* **sentences** are the non-empty segments after a run of ``.`` ``!`` ``?`` or
  ``…`` followed by whitespace or the end of the text; text with no such
  terminator is one sentence and a trailing terminator opens no empty one. Two
  limitations are named and pinned by tests: an abbreviation followed by
  whitespace (``e.g. a tool``) splits, and a terminator followed by a closing
  quote (``He said "go." Then he left.``) does not. ``1 2 3 4`` passes the
  example floor while being no sentence at all.
* **words** are whitespace runs (``str.split()``): ``well-known`` is one word.
  ``whitespace_words`` is that count — the 4–18 window's own arithmetic at
  ``disambiguate.py:494``, deliberately **not** ``disambiguate.tokenize``, which
  counts alphanumeric runs instead and would put the floor at a different
  number. The definition minimum reuses the same count.
* **characters** are Unicode code points, spaces included.

``BUDGET_CHARS`` is keyed by the deck's ``(print.grid, print.type_scale)``, the
physical pair the capacity table measured — never by ``grade_band`` — and holds
the two-sentence, floor and budget numbers the owner chose on 2027-01-01
(``definition-floor: "a"``: a four-word definition minimum). The values are a
**stated choice**, priced against the exact minimum paired total each row of
``data/capacity.json`` records (369, 281, 309, 309, 293, 278) and never read
from that file at run time; the curve is evidence, the constants are the rule.
A layout outside those five pairs has **no** number, so ``budget_unmeasured`` is
an error rather than a silence: the deck is ungated, not cheap.

``split_rule`` is the one function object that answers the five text-budget
rules for one card. The linter turns its names into diagnostics and
``render_duplex.py`` imports it by path to fill each card's
``split_violations``, so the gate and the message cannot drift apart.

The required-non-empty set is exactly ``definition_source``,
``definition_dump_date``, ``definition_url``, ``definition_license``,
``example_source`` and ``example_license``. ``example_id`` is paired instead:
non-empty for ``tatoeba-cc0`` and ``oewn-2026``, ``null`` for ``wiktionary`` and
``agent_draft``. ``modifications`` is required only when ``modified`` is true.
Nothing else is required to be non-empty — ``example_id: null`` and
``modifications: ""`` are what ``fetch_word.py`` writes for every unmodified
card, so a blanket rule would fail every card a clean build produces.

Licence comparison case-folds and strips both sides and expects the SPDX
literal, never the prose spelling. ``definition_license`` is ``CC-BY-SA-4.0``
for every card in v0.3.0, because every definition is Wiktionary-derived. The
required example licence is ``wiktionary -> CC-BY-SA-4.0``,
``tatoeba-cc0 -> CC0-1.0``, ``oewn-2026 -> CC-BY-4.0``, and for ``agent_draft``
the deck's own ``source_policy.license``. ``example_source`` is the
discriminator between a synthetic sentence and a third-party one; the licence
string never is.

Warnings: an ``agent_draft`` example on an unapproved card; an ``n`` that does
not ascend after the previous card's; and, per teaching week, a card count that
is not an exact multiple of ``print.cards_per_page``, naming the week and the
orphan slots. Page arithmetic is per week because a week is the unit a sheet
prints; a deck-global count is wrong whenever a deck spans weeks.

Exit codes: 0 clean or warnings without ``--strict``; 1 any error; 2 usage;
3 no errors but at least one warning under ``--strict``, so a caller can tell
"not publishable" from "publishable but untidy".
"""

from __future__ import annotations

import argparse
import importlib.util
import re
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
VALIDATOR_PATH = SCRIPT_DIR / "validate.py"
APPROVAL_HASH_PATH = SCRIPT_DIR / "approval_hash.py"

DOCUMENT_LABEL = "(document)"
NOT_A_DECK = "not a deck lint can read; run validate.py first"
#: The SPDX literal every definition licence must carry in v0.3.0.
DEFINITION_LICENCE = "CC-BY-SA-4.0"
#: The example licence each third-party source requires.
SOURCE_LICENCES = {
    "oewn-2026": "CC-BY-4.0",
    "tatoeba-cc0": "CC0-1.0",
    "wiktionary": "CC-BY-SA-4.0",
}
#: Sources whose example_id must be a non-empty string.
ID_REQUIRED = frozenset({"oewn-2026", "tatoeba-cc0"})
#: Sources whose example_id must be null.
ID_FORBIDDEN = frozenset({"agent_draft", "wiktionary"})
#: Provenance values that must never be empty after strip().
REQUIRED_PROVENANCE = (
    "definition_source",
    "definition_dump_date",
    "definition_url",
    "definition_license",
    "example_source",
    "example_license",
)

#: The most sentences a definition may carry (mission §5.1, test 1).
DEFINITION_MAX_SENTENCES = 2
#: The definition floor: at least one character that is not whitespace (§5.1, test 2a).
DEFINITION_FLOOR_CHARS = 1
#: The owner's definition minimum, in whitespace words (§5.1, test 2c).
#: Chosen on 2027-01-01, ``definition-floor: "a"`` in row qitem-20270101033638-0f54922a84088905:
#: the mirror of the example's floor, and the smallest minimum that forbids a three-word
#: definition beside a long example. Not a maximum, which forbids nothing short.
DEFINITION_MIN_WORDS = 4
#: The example floor in whitespace words: the 4-18 window's own lower bound (§5.1, test 2b).
EXAMPLE_FLOOR_WORDS = 4
#: The page the capacity table is measured on; a deck on another page is warned, not refused.
BUDGET_PAGE = "letter"
#: The name of this rule set, so a fit report says which rule produced its numbers.
SPLIT_RULE = "text_budget_v1"
#: The per-layout shared budget ``B`` in characters, spaces included, keyed by the physical
#: pair ``(print.grid, print.type_scale)`` the capacity table measured — never by grade band.
#: Each number is the exact minimum paired total ``min(d + ex(d))`` of that row's curve in
#: ``data/capacity.json`` (369, 281, 309, 309, 293, 278): the curve is evidence, this table is
#: the stated choice, and the constants are never read from the curve at run time.
BUDGET_CHARS: dict[tuple[str, str], int] = {
    ("2x2", "extra-large"): 369,
    ("2x3", "large"): 281,
    ("2x4", "standard"): 309,
    ("2x5", "compact-medium"): 293,
    ("2x6", "compact"): 278,
}
#: Every per-card text-budget rule, in the order its diagnostics are emitted.
SPLIT_RULES = (
    "definition_sentences",
    "definition_floor",
    "definition_min_words",
    "example_floor",
    "shared_budget",
)
#: A run of sentence terminators followed by whitespace or the end of the text (§5.1).
TERMINATOR = re.compile(r"[.!?\u2026]+(?=\s|$)")

Error = tuple[str, str]


def _load_module(name: str, path: Path) -> ModuleType:
    """Import a sibling script by path, once per module name, under that name.

    The plugin is not an installed package, so the module is loaded from its
    file. Registering it in ``sys.modules`` before it runs means every caller
    that asks for the same name — a test, or ``approval_hash.py`` asking for the
    validator — receives this one module object rather than a second copy of its
    functions.
    """
    existing = sys.modules.get(name)
    if existing is not None:
        return existing
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    try:
        spec.loader.exec_module(module)
    except BaseException:
        sys.modules.pop(name, None)
        raise
    return module


validate = _load_module("vocabcard_validate", VALIDATOR_PATH)
approval_hash = _load_module("vocabcard_approval_hash", APPROVAL_HASH_PATH)
#: The canonical loader: one function object shared with validate.py, never a copy.
load_deck = validate.load_deck
#: The canonical digest: one function object shared with approval_hash.py, never a copy.
digest = approval_hash.digest
escape_message = validate.escape_message


def shown(value: Any) -> str:
    """Render a provenance value for a diagnostic: strings bare, empty strings quoted."""
    if isinstance(value, str):
        return value if value.strip() else '""'
    return approval_hash.type_name(value)


def same_licence(value: Any, expected: Any) -> bool:
    """Return whether two licence strings agree after stripping and case-folding."""
    if not isinstance(value, str) or not isinstance(expected, str):
        return False
    return value.strip().casefold() == expected.strip().casefold()


def whitespace_words(text: str) -> int:
    """Return the whitespace word count the example window uses (``disambiguate.py:494``).

    This is ``len(text.strip().split())``: runs of non-whitespace, so ``well-known`` is one
    word and ``don't`` is one word. ``disambiguate.tokenize`` counts maximal alphanumeric runs
    instead and would call both of them two; that count ranks candidates in the 4-18 window,
    and the floor reuses the window's own arithmetic rather than inventing a second count.
    """
    return len(text.strip().split())


def sentence_count(text: str) -> int:
    """Return how many sentences a definition carries (mission §5.1, test 1).

    Each non-empty segment after a run of ``.`` ``!`` ``?`` or ``…`` followed by whitespace or
    the end of the text is one sentence; text with no such terminator is one sentence, and a
    trailing terminator opens no empty one. The two named limitations are pinned by tests: an
    abbreviation followed by whitespace (``e.g. a tool``) splits, and a terminator followed by a
    closing quote (``He said "go." Then he left.``) does not.
    """
    return sum(1 for segment in TERMINATOR.split(text) if segment.strip())


def text_budget(grid: Any, type_scale: Any) -> int | None:
    """Return the measured budget for one layout, or None when that pair was never measured."""
    if not isinstance(grid, str) or not isinstance(type_scale, str):
        return None
    return BUDGET_CHARS.get((grid, type_scale))


def split_rule(card: dict[str, Any], budget_chars: int | None) -> list[str]:
    """Return the names of every text-budget rule one card fails, in ``SPLIT_RULES`` order.

    The one function object ``render_duplex.py`` imports: the linter turns these names into
    diagnostic lines and the renderer writes them into a card's ``split_violations``, so the gate
    cannot drift from the message. ``budget_chars`` is None on an unmeasured layout, where
    ``shared_budget`` cannot be asked and ``budget_unmeasured`` is the error instead.
    """
    definition = card.get("definition")
    example = card.get("example_sentence")
    definition = definition if isinstance(definition, str) else ""
    example = example if isinstance(example, str) else ""
    failed: list[str] = []
    if sentence_count(definition) > DEFINITION_MAX_SENTENCES:
        failed.append("definition_sentences")
    if len(definition.strip()) < DEFINITION_FLOOR_CHARS:
        failed.append("definition_floor")
    if whitespace_words(definition) < DEFINITION_MIN_WORDS:
        failed.append("definition_min_words")
    if whitespace_words(example) < EXAMPLE_FLOOR_WORDS:
        failed.append("example_floor")
    if budget_chars is not None and len(definition) + len(example) > budget_chars:
        failed.append("shared_budget")
    return failed


def split_diagnostic(
    name: str, index: int, card: dict[str, Any], budget: int | None, layout_name: str
) -> Error:
    """Return the one diagnostic line for a rule ``split_rule`` named, in the rule's own units."""
    definition = card.get("definition") if isinstance(card.get("definition"), str) else ""
    example = card.get("example_sentence") if isinstance(card.get("example_sentence"), str) else ""
    if name == "definition_sentences":
        return (
            f"cards[{index}].definition",
            f"{sentence_count(definition)} sentences, over the "
            f"{DEFINITION_MAX_SENTENCES}-sentence maximum (definition_sentences)",
        )
    if name == "definition_floor":
        return (
            f"cards[{index}].definition",
            "empty: no character other than whitespace (definition_floor)",
        )
    if name == "definition_min_words":
        return (
            f"cards[{index}].definition",
            f"{whitespace_words(definition)} words, under the "
            f"{DEFINITION_MIN_WORDS}-word minimum (definition_min_words)",
        )
    if name == "example_floor":
        return (
            f"cards[{index}].example_sentence",
            f"{whitespace_words(example)} words, under the "
            f"{EXAMPLE_FLOOR_WORDS}-word minimum (example_floor)",
        )
    return (
        f"cards[{index}]",
        f"{len(definition) + len(example)} characters, over the {budget}-character budget "
        f"for {layout_name} (shared_budget)",
    )


def budget_checks(document: Any) -> tuple[int | None, str, list[Error], list[Error]]:
    """Return the deck's budget, its layout name, and the deck-level errors and warnings.

    An unmeasured ``(grid, type_scale)`` pair is an **error**, not a warning: it is the one pair
    the capacity table measured, and a deck on another pair is ungated rather than cheap (R-06).
    A page other than the measured Letter keeps its number — the budget does apply there — so it
    is a warning, and ``--strict`` is what turns it into exit 3.
    """
    print_block = document.get("print") if isinstance(document, dict) else None
    block = print_block if isinstance(print_block, dict) else {}
    grid = block.get("grid")
    type_scale = block.get("type_scale")
    budget = text_budget(grid, type_scale)
    errors: list[Error] = []
    warnings: list[Error] = []
    if budget is None:
        measured = ", ".join(f"{pair[0]}/{pair[1]}" for pair in BUDGET_CHARS)
        errors.append(
            (
                "print",
                f"no text budget measured for {shown(grid)}/{shown(type_scale)}; "
                f"the measured pairs are {measured} (budget_unmeasured)",
            )
        )
    page = block.get("page_size")
    if page != BUDGET_PAGE:
        warnings.append(
            (
                "print.page_size",
                f"{shown(page)} is not the measured page; the budget is measured on "
                f"{BUDGET_PAGE} (budget_page_unmeasured)",
            )
        )
    return budget, f"{grid}/{type_scale}", errors, warnings


def deck_cards(document: Any) -> list[Any] | None:
    """Return the card list of a deck-shaped document, or None when it is not."""
    if not isinstance(document, dict):
        return None
    cards = document.get("cards")
    if not isinstance(cards, list):
        return None
    for card in cards:
        if not isinstance(card, dict) or not isinstance(card.get("provenance"), dict):
            return None
    return cards


def deck_licence(document: Any) -> Any:
    """Return the deck's published licence, or None when it is not usable."""
    policy = document.get("source_policy")
    licence = policy.get("license") if isinstance(policy, dict) else None
    return licence if isinstance(licence, str) and licence.strip() else None


def provenance_errors(index: int, provenance: dict[str, Any], licence: Any) -> list[Error]:
    """Return the incomplete-provenance and licence-pairing errors of one card.

    ``licence`` is the deck's own published licence, which an ``agent_draft``
    example must carry.
    """
    errors: list[Error] = []
    prefix = f"cards[{index}].provenance"
    for field in REQUIRED_PROVENANCE:
        value = provenance.get(field)
        if isinstance(value, str) and not value.strip():
            errors.append((f"{prefix}.{field}", "empty (provenance_incomplete)"))
    if provenance.get("modified") is True:
        modifications = provenance.get("modifications")
        if isinstance(modifications, str) and not modifications.strip():
            errors.append((f"{prefix}.modifications", "empty (provenance_incomplete)"))
    definition_licence = provenance.get("definition_license")
    if isinstance(definition_licence, str) and definition_licence.strip():
        if not same_licence(definition_licence, DEFINITION_LICENCE):
            errors.append(
                (
                    f"{prefix}.definition_license",
                    f"expected {DEFINITION_LICENCE} (SPDX form), found {definition_licence}",
                )
            )
    source = provenance.get("example_source")
    example_licence = provenance.get("example_license")
    if isinstance(source, str) and isinstance(example_licence, str) and example_licence.strip():
        expected = licence if source == "agent_draft" else SOURCE_LICENCES.get(source)
        if isinstance(expected, str) and not same_licence(example_licence, expected):
            errors.append(
                (
                    f"{prefix}.example_license",
                    f"{source} requires {expected}, found {example_licence}",
                )
            )
    return errors


def identifier_errors(index: int, provenance: dict[str, Any]) -> list[Error]:
    """Return the example_id/source pairing errors of one card."""
    source = provenance.get("example_source")
    identifier = provenance.get("example_id")
    prefix = f"cards[{index}].provenance.example_id"
    if not isinstance(source, str):
        return []
    if source in ID_REQUIRED:
        if not (isinstance(identifier, str) and identifier.strip()):
            return [(prefix, f"{source} requires a non-empty id, found {shown(identifier)}")]
    elif source in ID_FORBIDDEN and identifier is not None:
        return [(prefix, f"{source} requires null, found {shown(identifier)}")]
    return []


def page_fill_warnings(document: Any, cards: list[Any]) -> list[Error]:
    """Return one warning per teaching week whose card count leaves empty slots."""
    print_block = document.get("print")
    per_page = print_block.get("cards_per_page") if isinstance(print_block, dict) else None
    if not isinstance(per_page, int) or isinstance(per_page, bool) or per_page < 1:
        return []
    counts: dict[int, int] = {}
    for card in cards:
        week = card.get("week")
        if isinstance(week, int) and not isinstance(week, bool):
            counts[week] = counts.get(week, 0) + 1
    warnings: list[Error] = []
    for week in sorted(counts):
        count = counts[week]
        remainder = count % per_page
        if remainder:
            warnings.append(
                (
                    f"week {week}",
                    f"{count} cards leave {per_page - remainder} empty slot(s) "
                    f"at cards_per_page={per_page} (page_fill)",
                )
            )
    return warnings


def lint_cards(
    document: Any, cards: list[Any], allow_draft: bool
) -> tuple[list[Error], list[Error]]:
    """Return ``(errors, warnings)`` for a deck-shaped document."""
    errors: list[Error] = []
    warnings: list[Error] = []
    budget, layout_name, budget_errors, budget_warnings = budget_checks(document)
    errors.extend(budget_errors)
    warnings.extend(budget_warnings)
    licence = deck_licence(document)
    first_seen: dict[int, int] = {}
    previous: int | None = None
    for index, card in enumerate(cards):
        provenance = card["provenance"]
        stored = card.get("approval_hash")
        if stored is None:
            if not allow_draft:
                errors.append((f"cards[{index}].approval_hash", "not approved"))
        else:
            try:
                expected = digest(card, index + 1)
            except approval_hash.CardError:
                expected = None  # validate.py names what makes this card unsealable.
            if expected is not None and stored != expected:
                errors.append(
                    (
                        f"cards[{index}].approval_hash",
                        "does not match the card text (hash_mismatch)",
                    )
                )
        errors.extend(provenance_errors(index, provenance, licence))
        errors.extend(identifier_errors(index, provenance))
        errors.extend(
            split_diagnostic(name, index, card, budget, layout_name)
            for name in split_rule(card, budget)
        )
        number = card.get("n")
        if isinstance(number, int) and not isinstance(number, bool):
            if number in first_seen:
                errors.append((f"cards[{index}].n", f"duplicate {number} (n_unique)"))
            else:
                first_seen[number] = index
            if previous is not None and number <= previous:
                warnings.append(
                    (
                        f"cards[{index}].n",
                        f"{number} does not ascend after {previous} (n_ascending)",
                    )
                )
            previous = number
        if provenance.get("example_source") == "agent_draft" and stored is None:
            warnings.append(
                (
                    f"cards[{index}].provenance.example_source",
                    "agent_draft, not yet approved",
                )
            )
    warnings.extend(page_fill_warnings(document, cards))
    return errors, warnings


def emit(errors: list[Error], warnings: list[Error]) -> None:
    """Write every error, then every warning, one escaped and sorted line each."""
    for path, message in sorted(errors, key=lambda item: (item[0], item[1])):
        print(f"{escape_message(path)}: {escape_message(message)}", file=sys.stderr)
    for path, message in sorted(warnings, key=lambda item: (item[0], item[1])):
        print(f"warning: {escape_message(path)}: {escape_message(message)}", file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    """Lint one deck file and return the process exit code."""
    parser = argparse.ArgumentParser(
        prog="lint.py",
        description="Lint a VocabCard deck for provenance, licence, seal, ordering and page fill.",
    )
    parser.add_argument("deck", type=Path, help="path to the deck YAML file")
    parser.add_argument(
        "--allow-draft",
        action="store_true",
        help="accept a null approval_hash, so a draft deck can be linted",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="exit 3 when there are warnings and no errors",
    )
    arguments = parser.parse_args(argv)

    document, error = load_deck(arguments.deck)
    if error is not None:
        emit([(DOCUMENT_LABEL, error)], [])
        return 1
    cards = deck_cards(document)
    if cards is None:
        emit([(DOCUMENT_LABEL, NOT_A_DECK)], [])
        return 1
    errors, warnings = lint_cards(document, cards, arguments.allow_draft)
    emit(errors, warnings)
    if errors:
        return 1
    if warnings and arguments.strict:
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
