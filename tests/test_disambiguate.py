"""Contract tests for the v0.3.0 sense ranker and the content floor it ships.

Every case builds its own fetch document inline and runs the ranker as a process,
asserting exit codes, the rank document, and both output streams. Case numbers are
mission SPEC 5.8's. The suite reads no fixture directory; the loader-failure cases
and the function-level units import the module by path, as ``tests/test_schema.py``
does.
"""

from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "plugins" / "vocabcard" / "skills" / "vocab-core" / "scripts"
RANKER = SCRIPTS / "disambiguate.py"
CONTENT_FLAGS = SCRIPTS.parent / "data" / "content_flags.txt"
NETWORK_MODULES = ("socket", "http", "requests", "urllib", "ssl", "asyncio", "ftplib", "smtplib")
CLOCK_MODULES = ("time", "random", "datetime", "uuid")
SIMPLE = "simple-enwiktionary"
FULL = "enwiktionary"
#: Fourteen whitespace tokens containing ``planted``: a regular verb inflection.
PLANT_VERB_EXAMPLE = "We planted the seeds in the garden before the rain and waited for them"


def load_module(name: str, path: Path) -> ModuleType:
    """Import one project script by path, as the suite's function-level tests do."""
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def example(text: str) -> dict[str, Any]:
    """Return one example record in the shape ``fetch_word.py`` emits."""
    return {
        "text": text,
        "source": "wiktionary",
        "id": None,
        "license": "CC-BY-SA-4.0",
        "attribution": "kaikki.org Wiktextract (simple-enwiktionary)",
        "modified": False,
        "modifications": "",
    }


def candidate(
    word: str,
    pos: str,
    gloss: str,
    *,
    sense_index: int = 0,
    tags: list[str] | None = None,
    example_text: str | None = None,
    edition: str = SIMPLE,
) -> dict[str, Any]:
    """Return one candidate carrying a gloss, optional tags and an optional example."""
    record = {
        "word": word,
        "word_key": word.casefold(),
        "word_display": word,
        "pos": pos,
        "etymology_number": None,
        "sense_index": sense_index,
        "dump_sense_index": sense_index,
        "edition": edition,
        "glosses": [gloss],
        "tags": list(tags or []),
        "definition": {
            "text": gloss,
            "source": f"kaikki.org Wiktextract ({edition})",
            "dump_date": "2026-12-01",
            "url": f"https://en.wiktionary.org/wiki/{word}",
            "license": "CC-BY-SA-4.0",
            "attribution": "kaikki.org Wiktextract",
        },
        "example": None if example_text is None else example(example_text),
        "needs_agent_draft": example_text is None,
    }
    return record


def fetch_document(
    word: str,
    candidates: list[dict[str, Any]],
    *,
    edition: str = SIMPLE,
    found: bool | None = None,
    schema: str = "vocabcard.fetch/v1",
) -> dict[str, Any]:
    """Return one ``vocabcard.fetch/v1`` document for a fixture."""
    return {
        "schema": schema,
        "word": word,
        "word_key": word.casefold(),
        "found": bool(candidates) if found is None else found,
        "index": {
            "path": ".cache/index.sqlite",
            "edition": edition,
            "dump_date": "2026-12-01",
        },
        "sources": [],
        "candidates": candidates,
    }


def run(arguments: list[str], *, stdin: bytes | None = None) -> subprocess.CompletedProcess[bytes]:
    """Run the ranker as a process and return the completed process."""
    return subprocess.run(
        [sys.executable, str(RANKER), *arguments],
        input=stdin if stdin is not None else b"",
        capture_output=True,
        check=False,
    )


def run_document(
    document: dict[str, Any], band: str, *extra: str
) -> subprocess.CompletedProcess[bytes]:
    """Run the ranker over one in-memory document passed on stdin."""
    payload = json.dumps(document).encode("utf-8")
    return run(["--fetch", "-", "--grade-band", band, *extra], stdin=payload)


def rank_of(completed: subprocess.CompletedProcess[bytes]) -> dict[str, Any]:
    """Parse the rank document a successful run printed."""
    return json.loads(completed.stdout.decode("utf-8"))


def lines(stream: bytes) -> list[str]:
    """Return the non-empty lines of one output stream."""
    return [line for line in stream.decode("utf-8").splitlines() if line]


def entry_by_sense(document: dict[str, Any], sense_index: int) -> dict[str, Any]:
    """Return the ranked entry for one sense index."""
    for entry in document["ranked"]:
        if entry["sense_index"] == sense_index:
            return entry
    raise AssertionError(f"sense {sense_index} is not in ranked")


def words(count: int, headword: str) -> str:
    """Return a sentence of exactly ``count`` whitespace tokens holding the headword."""
    assert count >= 1
    tokens = [headword] + ["filler"] * (count - 1)
    return " ".join(tokens)


# Case 1: the illustrated organism sense beats the factory at the same part of speech.


def test_case_1_organism_beats_factory() -> None:
    """One term, one point: 10 vs 0, margin 10, tie false."""
    document = fetch_document(
        "plant",
        [
            candidate(
                "plant", "noun", "A living organism.", example_text="A small plant grows in soil."
            ),
            candidate("plant", "noun", "A factory.", sense_index=1),
        ],
    )
    completed = run_document(document, "k-2")
    assert completed.returncode == 0, completed.stderr
    ranked = rank_of(completed)
    selected = ranked["selected"]
    assert selected["candidate_index"] == 0
    assert selected["sense_index"] == 0
    assert selected["score"] == 10
    assert selected["components"] == {"example": 10}
    assert selected["example_match"] == "exact"
    assert selected["example_tokens"] == 6
    assert selected["margin"] == 10
    assert selected["tie"] is False
    assert "ties candidates" not in completed.stderr.decode("utf-8")


# Case 2: the real *plant* shape — all three 10, the top tied, the verb inflected.


def test_case_2_real_plant_shape_ties() -> None:
    """Three 10s, candidate 0 selected, tie recorded and the tied indexes named."""
    document = fetch_document(
        "plant",
        [
            candidate(
                "plant",
                "noun",
                "A plant is something that lives and grows in one place.",
                example_text="A small plant grows in soil.",
            ),
            candidate(
                "plant",
                "noun",
                "A plant is a factory.",
                sense_index=1,
                # A wrong-sense match: this sentence uses the verb, and the record
                # cannot distinguish it from a correct exact match (P2-07).
                example_text="When should we plant the pepper seeds?",
            ),
            candidate(
                "plant",
                "verb",
                "To put a seed or plant in soil for it to grow.",
                example_text=PLANT_VERB_EXAMPLE,
            ),
        ],
    )
    completed = run_document(document, "k-2")
    assert completed.returncode == 0, completed.stderr
    ranked = rank_of(completed)
    assert [entry["score"] for entry in ranked["ranked"]] == [10, 10, 10]
    assert entry_by_sense(ranked, 0)["example_match"] == "exact"
    assert [entry["example_match"] for entry in ranked["ranked"]].count("inflected") == 1
    selected = ranked["selected"]
    assert selected["candidate_index"] == 0
    assert selected["margin"] == 0
    assert selected["tie"] is True
    assert ranked["scoring"]["tie_break"] == "input_order"
    assert "plant: top score 10 ties candidates 0, 1, 2" in lines(completed.stderr)


# Case 3: the three validity classes, exactly one reason each, precedence pinned.


def test_case_3_validity_classes_and_precedence() -> None:
    """The definition is selected; the three classes are excluded with one reason each."""
    candidates = [
        candidate("cat", "noun", "A small furry animal.", example_text="The cat sat on the mat."),
        candidate("cat", "noun", "Plural form of cat.", sense_index=1),
        candidate("cat", "noun", "Template:en-noun", sense_index=2),
        candidate("cat", "name", "A male given name.", sense_index=3),
        candidate("cat", "name", "The plural form of Bible.", sense_index=4),
    ]
    document = fetch_document("cat", candidates)
    completed = run_document(document, "k-2")
    assert completed.returncode == 0, completed.stderr
    ranked = rank_of(completed)
    assert ranked["selected"]["candidate_index"] == 0
    excluded = {entry["candidate_index"]: entry for entry in ranked["excluded"]}
    assert excluded[1]["reasons"] == ["form_of"]
    assert excluded[2]["reasons"] == ["stub"]
    assert excluded[3]["reasons"] == ["proper_noun"]
    assert excluded[4]["reasons"] == ["proper_noun"]

    module = load_module("vocabcard_disambiguate", RANKER)
    counts = {"form_of": 0, "stub": 0, "proper_noun": 0, "valid": 0}
    for item in candidates:
        reason = module.validity_reason(item)
        counts["valid" if reason is None else reason] += 1
    assert counts == {"form_of": 1, "stub": 1, "proper_noun": 2, "valid": 1}
    assert sum(counts.values()) == len(candidates)


# Case 4: each all-ineligible class refuses, with its own named line.


def test_case_4_refusals_name_the_class() -> None:
    """All-form-of, all-name and all-stub each exit 1 with the pinned line."""
    cases = [
        ("cats", [candidate("cats", "noun", "Plural form of cat.", sense_index=1)], "form_of 1"),
        (
            "april",
            [candidate("april", "name", "The fourth month.", sense_index=0)],
            "proper_noun 1",
        ),
        (
            "stub",
            [candidate("stub", "noun", "This short entry needs someone to add an example.")],
            "stub 1",
        ),
    ]
    for word, candidates, detail in cases:
        completed = run_document(fetch_document(word, candidates), "k-2")
        assert completed.returncode == 1
        assert completed.stdout == b""
        assert lines(completed.stderr) == [
            f"{word}: no candidate carries a definition ({detail}); "
            "this entry is out of scope for a base-form common-word list"
        ]


# Case 5: tag exclusion applies to the school bands only, and is recorded.


def test_case_5_tag_exclusion_is_band_scoped() -> None:
    """The tagged candidate is excluded at school bands and eligible at adult bands."""

    def document(edition: str) -> dict[str, Any]:
        return fetch_document(
            "dog",
            [
                candidate("dog", "noun", "A rare animal.", tags=["rare"], edition=edition),
                candidate("dog", "noun", "A common pet.", sense_index=1, edition=edition),
            ],
            edition=edition,
        )

    for band, edition in (
        ("k-2", SIMPLE),
        ("3-5", SIMPLE),
        ("6-8", FULL),
        ("9-12", FULL),
    ):
        completed = run_document(document(edition), band)
        assert completed.returncode == 0, completed.stderr
        ranked = rank_of(completed)
        excluded = {entry["candidate_index"]: entry for entry in ranked["excluded"]}
        assert excluded[0]["reasons"] == ["tag:rare"]
        assert excluded[0]["tags"] == ["rare"]
        assert ranked["exclusion"]["applied"] is True

    for band, edition in (("college", FULL), ("gre", FULL), ("custom", SIMPLE)):
        completed = run_document(document(edition), band)
        assert completed.returncode == 0, completed.stderr
        ranked = rank_of(completed)
        assert ranked["exclusion"] == {"applied": False, "tags": [], "fallback": False}
        assert {entry["candidate_index"] for entry in ranked["ranked"]} == {0, 1}


# Case 6: tag exclusion falls back rather than emptying the deck.


def test_case_6_tag_fallback_warns_and_ranks() -> None:
    """Every candidate tagged: fallback recorded, the six tags named, a selection made."""
    tags = ["obsolete", "archaic", "rare", "vulgar", "slang", "dialectal"]
    document = fetch_document(
        "dog",
        [
            candidate("dog", "noun", "A common pet.", tags=tags, example_text="The dog ran home."),
            candidate("dog", "noun", "A second pet.", sense_index=1, tags=tags),
        ],
    )
    completed = run_document(document, "k-2")
    assert completed.returncode == 0, completed.stderr
    ranked = rank_of(completed)
    assert ranked["exclusion"]["fallback"] is True
    assert ranked["selected"]["candidate_index"] == 0
    assert ranked["excluded"] == []
    warning = [line for line in lines(completed.stderr) if "archaic" in line]
    assert len(warning) == 1
    assert (
        warning[0].index("archaic")
        < warning[0].index("dialectal")
        < warning[0].index("obsolete")
        < warning[0].index("rare")
        < warning[0].index("slang")
        < warning[0].index("vulgar")
    )


# Case 7: a tied top is decided by the document's order, and the record says so.


def test_case_7_tie_break_is_input_order() -> None:
    """Equal scores: the earlier index wins, margin 0, tie true, both named on stderr."""
    document = fetch_document(
        "plant",
        [
            candidate("plant", "noun", "A living thing.", example_text="A small plant grows."),
            candidate("plant", "verb", "To sow.", example_text="They plant the seeds."),
        ],
    )
    completed = run_document(document, "k-2")
    assert completed.returncode == 0, completed.stderr
    ranked = rank_of(completed)
    assert ranked["selected"]["candidate_index"] == 0
    assert ranked["selected"]["margin"] == 0
    assert ranked["selected"]["tie"] is True
    assert ranked["scoring"]["tie_break"] == "input_order"
    assert ranked["scoring"]["rules"]["input_order"] == (
        "pos asc, etymology_number asc, sense_index asc"
    )
    assert "plant: top score 10 ties candidates 0, 1" in lines(completed.stderr)


# Case 8: determinism, key order, and both halves of the reversal invariant.


def test_case_8_determinism_and_reversal() -> None:
    """Two runs and a key-reordered copy agree; reversal keeps the score and margin."""
    document = fetch_document(
        "plant",
        [
            candidate(
                "plant",
                "verb",
                "To put a seed in soil.",
                example_text=PLANT_VERB_EXAMPLE,
            ),
            candidate(
                "plant",
                "verb",
                "A device.",
                sense_index=1,
                example_text=words(19, "plant"),
            ),
        ],
    )

    first = run_document(document, "k-2")
    second = run_document(document, "k-2")
    assert first.returncode == second.returncode == 0
    assert first.stdout == second.stdout
    assert first.stderr == second.stderr

    reordered = json.dumps(document, sort_keys=False)
    keys = list(document)
    hand_ordered = {key: document[key] for key in reversed(keys)}
    assert reordered
    for payload in (reordered, json.dumps(hand_ordered)):
        copy = run(["--fetch", "-", "--grade-band", "k-2"], stdin=payload.encode("utf-8"))
        assert copy.stdout == first.stdout

    # Strict top: the 10-sense stays selected through a reversal.
    strict = rank_of(first)
    assert strict["selected"]["sense_index"] == 0
    assert strict["selected"]["score"] == 10
    assert strict["selected"]["margin"] == 10
    assert strict["selected"]["tie"] is False
    reversed_document = dict(document)
    reversed_document["candidates"] = list(reversed(document["candidates"]))
    reversed_rank = rank_of(run_document(reversed_document, "k-2"))
    assert reversed_rank["selected"]["sense_index"] == 0
    assert reversed_rank["selected"]["score"] == 10
    assert reversed_rank["selected"]["margin"] == 10
    assert reversed_rank["selected"]["tie"] is False

    # Tied top: every score and the margin survive; the pick may follow the array.
    tied = fetch_document(
        "plant",
        [
            candidate("plant", "noun", "A living thing.", example_text="A small plant grows."),
            candidate("plant", "verb", "To sow.", example_text="They plant the seeds."),
        ],
    )
    tied_rank = rank_of(run_document(tied, "k-2"))
    flipped = dict(tied)
    flipped["candidates"] = list(reversed(tied["candidates"]))
    flipped_rank = rank_of(run_document(flipped, "k-2"))
    assert [entry["score"] for entry in tied_rank["ranked"]] == [10, 10]
    assert [entry["score"] for entry in flipped_rank["ranked"]] == [10, 10]
    assert tied_rank["selected"]["margin"] == flipped_rank["selected"]["margin"] == 0
    assert tied_rank["selected"]["tie"] is True
    assert flipped_rank["selected"]["tie"] is True
    assert flipped_rank["selected"]["pos"] == "verb"


# Case 9: edition routing warns by default and fails only under --strict-edition.


def test_case_9_edition_routing() -> None:
    """A wrong edition warns and continues; strict exits 1; a candidate's own edition counts."""
    wrong = fetch_document(
        "plant",
        [candidate("plant", "noun", "A living thing.", edition=FULL)],
        edition=FULL,
    )
    completed = run_document(wrong, "k-2")
    assert completed.returncode == 0, completed.stderr
    ranked = rank_of(completed)
    assert ranked["edition"] == {
        "expected": SIMPLE,
        "actual": FULL,
        "matches": False,
        "mismatched_candidates": [],
    }
    assert len(lines(completed.stderr)) == 1

    strict = run_document(wrong, "k-2", "--strict-edition")
    assert strict.returncode == 1
    assert strict.stdout == b""
    assert len(lines(strict.stderr)) == 1

    mixed = fetch_document(
        "plant",
        [
            candidate("plant", "noun", "A living thing.", edition=FULL),
            candidate("plant", "noun", "A factory.", sense_index=1, edition=SIMPLE),
        ],
        edition=FULL,
    )
    mixed_rank = rank_of(run_document(mixed, "6-8"))
    assert mixed_rank["edition"]["matches"] is False
    assert mixed_rank["edition"]["mismatched_candidates"] == [1]


# Case 10: every precondition exits 1 with one line and no stdout.


def test_case_10_preconditions() -> None:
    """Broken input never reaches stdout."""
    good = fetch_document("plant", [candidate("plant", "noun", "A living thing.")])
    broken = [
        fetch_document("plant", [candidate("plant", "noun", "x")], found=False),
        fetch_document("plant", [], found=True),
        fetch_document("plant", [candidate("plant", "noun", "x")], schema="vocabcard.fetch/v2"),
        fetch_document(
            "plant", [candidate("plant", "noun", "x", sense_index=0) | {"sense_index": 1.5}]
        ),
        fetch_document("plant", [candidate("plant", "noun", "x") | {"pos": ""}]),
    ]
    for document in broken:
        completed = run_document(document, "k-2")
        assert completed.returncode == 1, completed.stderr
        assert completed.stdout == b""
        assert len(lines(completed.stderr)) == 1

    unparsable = run(["--fetch", "-", "--grade-band", "k-2"], stdin=b"{not json")
    assert unparsable.returncode == 1
    assert unparsable.stdout == b""
    assert len(lines(unparsable.stderr)) == 1

    invalid_utf8 = run(["--fetch", "-", "--grade-band", "k-2"], stdin=b"\xff\xfe")
    assert invalid_utf8.returncode == 1
    assert invalid_utf8.stdout == b""
    assert len(lines(invalid_utf8.stderr)) == 1

    assert good  # the fixtures above are all derived from a valid document


# Case 11: the clean 4-18 window, and example_match recorded outside it.


def test_case_11_example_window_and_match() -> None:
    """Only 4 and 18 tokens score 10; the token match survives a failed window."""
    cases = [
        ("three", words(3, "plant"), 3, "exact", 0),
        ("four", words(4, "plant"), 4, "exact", 10),
        ("eighteen", words(18, "plant"), 18, "exact", 10),
        ("nineteen", words(19, "plant"), 19, "exact", 0),
        ("twenty", words(20, "plant"), 20, "exact", 0),
        ("capital", "Plant the seed here.", 4, "exact", 10),
        ("leading", " plant in the soil.", 4, "exact", 0),
        ("control", "plant\x00 in the soil", 4, "exact", 0),
        ("other", "planet in the sky", 4, None, 0),
    ]
    candidates = [
        candidate("plant", "noun", f"Definition {index}.", sense_index=index, example_text=text)
        for index, (_, text, _, _, _) in enumerate(cases)
    ]
    completed = run_document(fetch_document("plant", candidates), "k-2")
    assert completed.returncode == 0, completed.stderr
    ranked = rank_of(completed)
    by_sense = {entry["sense_index"]: entry for entry in ranked["ranked"]}
    for sense_index, (label, _, tokens, match, score) in enumerate(cases):
        entry = by_sense[sense_index]
        assert entry["example_tokens"] == tokens, label
        assert entry["example_match"] == match, label
        assert entry["score"] == score, label


# Case 12: the token rule is a second copy, pinned against the original.


def test_case_12_tokenizer_equivalence() -> None:
    """The ranker's tokeniser and ``index_kaikki.tokenize`` agree on a fixed table."""
    ranker = load_module("vocabcard_disambiguate", RANKER)
    index_kaikki = load_module("vocabcard_index_kaikki", SCRIPTS / "index_kaikki.py")
    table = [
        "Plant the seed.",
        "CAFÉ au lait",
        "mother-in-law",
        "don't",
        "naïve 42 times",
        "  spaces\tand\nnewlines ",
        "",
        "Straße",
        "e-mail",
        "3rd-place",
    ]
    for text in table:
        assert ranker.tokenize(text) == index_kaikki.tokenize(text), text


# Case 13: validity units, precedence and the inflection table with its rejections.


def test_case_13_validity_and_inflection_units() -> None:
    """The pinned patterns, the precedence, and the pos-gated inflection table."""
    module = load_module("vocabcard_disambiguate", RANKER)

    form_of_heads = [
        "Plural form of cat.",
        ": The past tense of go.",
        "Third-person singular form of run.",
        "a present participle form of walk",
        "Past tense and past participle of see.",
        "Alternate spelling of color.",
        "used to form the plural of ox",
        "A form of the verb be",
    ]
    for gloss in form_of_heads:
        assert module.validity_reason(candidate("x", "noun", gloss)) == "form_of", gloss
    for gloss in ("", "Template:en-noun", "This short section needs someone."):
        assert module.validity_reason(candidate("x", "noun", gloss)) == "stub", gloss
    assert module.validity_reason(candidate("x", "name", "The fourth month.")) == "proper_noun"
    assert module.validity_reason(candidate("x", "noun", "Rock is a form of music.")) is None
    assert module.validity_reason(candidate("x", "noun", ": a person who cannot hear")) is None
    assert module.validity_reason(candidate("x", "name", "The plural form of Bible.")) == (
        "proper_noun"
    )

    accepted = {
        ("verb", "plant"): ("planted", "plants", "planting"),
        ("noun", "plant"): ("plants",),
        ("adj", "big"): ("bigger", "biggest"),
        ("adv", "fast"): ("faster", "fastest"),
        ("verb", "care"): ("cared", "caring", "cares"),
    }
    for (pos, headword), forms in accepted.items():
        table = module.inflections(headword, pos)
        for form in forms:
            assert form in table, (pos, headword, form)

    rejected = [
        ("noun", "plant", "planet"),
        ("verb", "care", "career"),
        ("noun", "pot", "potter"),
    ]
    for pos, headword, form in rejected:
        assert form not in module.inflections(headword, pos), (pos, headword, form)


# Case 14: structural determinism over all three scripts.


def test_case_14_structural_determinism() -> None:
    """No network, clock or randomness import, and no environment read, at any depth."""
    forbidden = NETWORK_MODULES + CLOCK_MODULES
    for path in (RANKER, SCRIPTS / "lint.py", SCRIPTS / "approval_hash.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    assert alias.name.split(".")[0] not in forbidden, (path.name, alias.name)
            elif isinstance(node, ast.ImportFrom):
                assert (node.module or "").split(".")[0] not in forbidden, (
                    path.name,
                    node.module,
                )
            elif isinstance(node, ast.Attribute):
                assert not (
                    isinstance(node.value, ast.Name)
                    and node.value.id == "os"
                    and node.attr in ("environ", "getenv")
                ), (path.name, node.attr)


# Case 15: the content floor is band-scoped and recorded.


def test_case_15_content_floor_is_band_scoped() -> None:
    """A flagged first gloss is excluded at k-2 and ranks at college."""

    def document(edition: str) -> dict[str, Any]:
        return fetch_document(
            "johnson",
            [
                candidate("johnson", "noun", "An act of sex.", edition=edition),
                candidate(
                    "johnson",
                    "noun",
                    "A surname.",
                    sense_index=1,
                    edition=edition,
                    example_text="The johnson family moved in.",
                ),
            ],
            edition=edition,
        )

    school = run_document(document(SIMPLE), "k-2")
    assert school.returncode == 0, school.stderr
    ranked = rank_of(school)
    assert ranked["selected"]["candidate_index"] == 1
    excluded = {entry["candidate_index"]: entry for entry in ranked["excluded"]}
    assert excluded[0]["reasons"] == ["content:sexual"]
    assert ranked["content"]["applied"] is True
    assert ranked["content"]["matches"] == [
        {"candidate_index": 0, "categories": ["sexual"], "terms": ["sex"]}
    ]
    assert ranked["content"]["list"] == "vocabcard.content-flags/v1"
    assert len(ranked["content"]["list_sha256"]) == 64

    adult = run_document(document(FULL), "college")
    assert adult.returncode == 0, adult.stderr
    adult_rank = rank_of(adult)
    assert adult_rank["content"]["applied"] is False
    assert adult_rank["content"]["matches"] == []
    assert adult_rank["excluded"] == []
    assert {entry["candidate_index"] for entry in adult_rank["ranked"]} == {0, 1}


# Case 16: the content refusal, the recorded override, and its misuse.


def test_case_16_content_refusal_and_override() -> None:
    """No fallback when the list empties the set; the override records itself and nothing else."""

    def document(edition: str = SIMPLE) -> dict[str, Any]:
        return fetch_document(
            "bob",
            [
                candidate("bob", "noun", "Slang for a vibrator.", edition=edition),
                candidate("bob", "noun", "Plural form of bob.", sense_index=1, edition=edition),
            ],
            edition=edition,
        )

    refused = run_document(document(), "k-2")
    assert refused.returncode == 1
    assert refused.stdout == b""
    assert lines(refused.stderr) == [
        "bob: no candidate carries an unflagged definition (content:sexual 1); "
        "this entry is out of scope for a school-band deck"
    ]

    allowed = run_document(document(), "k-2", "--allow-flagged", "0")
    assert allowed.returncode == 0, allowed.stderr
    ranked = rank_of(allowed)
    assert ranked["selected"]["candidate_index"] == 0
    assert ranked["content"]["override"] == {"applied": True, "candidates": [0]}
    assert ranked["content"]["matches"] == [
        {"candidate_index": 0, "categories": ["sexual"], "terms": ["vibrator"]}
    ]
    override_lines = [line for line in lines(allowed.stderr) if "content override" in line]
    assert len(override_lines) == 1
    assert "candidate 0" in override_lines[0] and "content:sexual" in override_lines[0]

    unflagged = run_document(document(), "k-2", "--allow-flagged", "1")
    assert unflagged.returncode == 2
    assert unflagged.stdout == b""
    assert len(lines(unflagged.stderr)) == 1

    repeated = run_document(document(), "k-2", "--allow-flagged", "0", "--allow-flagged", "0")
    assert repeated.returncode == 2
    assert repeated.stdout == b""
    assert len(lines(repeated.stderr)) == 1

    adult = run_document(document(FULL), "college", "--allow-flagged", "0")
    assert adult.returncode == 2
    assert adult.stdout == b""
    assert len(lines(adult.stderr)) == 1


# Case 17: the shipped list and its loader failures.


def test_case_17_content_list_shape(tmp_path: Path, monkeypatch: Any, capsysbinary: Any) -> None:
    """The committed list is 63 well-formed entries, and every malformed list is refused."""
    module = load_module("vocabcard_disambiguate", RANKER)
    entries, digest = module.load_content_list(CONTENT_FLAGS)
    terms = [term for term, _ in entries]
    categories = [category for _, category in entries]
    assert len(entries) == 63
    assert categories.count("sexual") == 52
    assert categories.count("sexual-violence") == 11
    assert terms == sorted(terms)
    assert len(terms) == len(set(terms))
    assert all(term.isalnum() and term == term.casefold() for term in terms)
    for term in ("penis", "testicles", "vibrator"):
        assert terms.count(term) == 1, term
    assert digest == hashlib.sha256(CONTENT_FLAGS.read_bytes()).hexdigest()

    good_input = fetch_document("plant", [candidate("plant", "noun", "A living thing.")])
    good_payload = json.dumps(good_input).encode("utf-8")
    cases: list[tuple[str, bytes | None]] = [
        ("missing", None),
        ("invalid_utf8", b"\xff\xfe\n"),
        ("duplicate", b"sex\tsexual\nsex\tsexual\n"),
        ("out_of_order", b"zebra\tsexual\nant\tsexual\n"),
        ("malformed", b"sexsexual\n"),
        ("two_tokens", b"two words\tsexual\n"),
    ]
    for name, payload in cases:
        if payload is None:
            path = tmp_path / "absent-list.txt"
        else:
            path = tmp_path / f"{name}.txt"
            path.write_bytes(payload)
        monkeypatch.setattr(module, "CONTENT_FLAGS_PATH", path)
        assert module.main(["--fetch", "-", "--grade-band", "k-2"]) == 1
        captured = capsysbinary.readouterr()
        assert good_payload  # the list fails first, so stdin is never read
        assert captured.out == b"", name
        assert len([line for line in captured.err.decode("utf-8").splitlines() if line]) == 1, name
        assert str(path).encode("utf-8") in captured.err, name
