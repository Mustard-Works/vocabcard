"""Contract tests for the VocabCard approval seal.

Every deck is built inline in ``tmp_path`` from the literal strings below; the
suite reads no fixture directory and commits no data. Case numbers are mission
SPEC 5.8's ``tests/test_approval_hash.py`` table. Contract cases run the script
as a process; the canonical form, the digest and the loader identity are judged
by importing it by path, as ``tests/test_schema.py`` already does.
"""

from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import os
import stat
import subprocess
import sys
import unicodedata
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "vocabcard" / "skills" / "vocab-core"
SCRIPT = PLUGIN / "scripts" / "approval_hash.py"
VALIDATOR = PLUGIN / "scripts" / "validate.py"

CARD_KEYS = ["n", "week", "word", "part_of_speech", "definition", "example_sentence"]
PROVENANCE_KEYS = [
    "definition_source",
    "definition_dump_date",
    "definition_url",
    "definition_license",
    "example_source",
    "example_id",
    "example_license",
    "modified",
    "modifications",
]
#: The sealed values read from the card, and the six read from provenance.
SEALED_CARD_FIELDS = ("definition", "example_sentence", "part_of_speech", "word")
SEALED_PROVENANCE_FIELDS = (
    "definition_dump_date",
    "definition_license",
    "definition_url",
    "example_id",
    "example_license",
    "example_source",
)

DEFAULT_PROVENANCE = {
    "definition_source": "Wiktionary",
    "definition_dump_date": "2026-03-01",
    "definition_url": "https://en.wiktionary.org/wiki/plant",
    "definition_license": "CC-BY-SA-4.0",
    "example_source": "wiktionary",
    "example_id": None,
    "example_license": "CC-BY-SA-4.0",
    "modified": False,
    "modifications": "",
}

DEFAULT_CARD = {
    "n": 1,
    "week": 1,
    "word": "plant",
    "part_of_speech": "noun",
    "definition": "A living organism of the kingdom Plantae.",
    "example_sentence": "The plant grew toward the light.",
    "approval_hash": None,
    "provenance": DEFAULT_PROVENANCE,
}

DECK_HEAD = """\
grade_band: "3-5"
title: "Week 1 words"
description: ""
print:
  page_size: "letter"
  grid: "2x2"
  cards_per_page: 4
  type_scale: "standard"
  theme: "color"
source_policy:
  primary_wordlist: "sublex-sample"
  license: "CC-BY-SA-4.0"
  dictionary_source: "Open English WordNet"
  allow_agent_draft_examples: false
cards:
"""


def _load_module(name: str, path: Path) -> ModuleType:
    """Import a plugin script by path, since it is not an installed package."""
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


approval_hash = _load_module("vocabcard_approval_hash", SCRIPT)
#: The same module name the seal asks for, so the identity case sees one loader.
validate = importlib.import_module("vocabcard_validate")


def scalar(value: Any) -> str:
    """Render a Python value as a YAML scalar, ASCII-only for strings."""
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    return json.dumps(value)


def render_card(
    card: dict[str, Any],
    card_order: list[str] | None = None,
    provenance_order: list[str] | None = None,
) -> str:
    """Render one card block, keys emitted in the given order."""
    card_order = card_order or [*CARD_KEYS, "approval_hash"]
    provenance_order = provenance_order or PROVENANCE_KEYS
    lines = [f"  - {card_order[0]}: {scalar(card[card_order[0]])}"]
    lines.extend(f"    {key}: {scalar(card[key])}" for key in card_order[1:])
    lines.append("    provenance:")
    lines.extend(
        f"      {key}: {scalar(card['provenance'][key])}"
        for key in provenance_order
        if key in card["provenance"]
    )
    return "\n".join(lines) + "\n"


def render_deck(cards: list[dict[str, Any]] | None = None, **render: Any) -> str:
    """Render a complete deck document around the given cards."""
    cards = cards if cards is not None else [DEFAULT_CARD]
    return DECK_HEAD + "".join(render_card(card, **render) for card in cards)


def make_card(**overrides: Any) -> dict[str, Any]:
    """Return a deep copy of the default card with card-level overrides applied."""
    card = copy.deepcopy(DEFAULT_CARD)
    card.update(overrides)
    return card


def with_provenance(**overrides: Any) -> dict[str, Any]:
    """Return a deep copy of the default card with provenance overrides applied."""
    card = copy.deepcopy(DEFAULT_CARD)
    card["provenance"].update(overrides)
    return card


def expected_object(card: dict[str, Any]) -> dict[str, Any]:
    """Build the ten-key canonical object independently of the tool."""
    values: dict[str, Any] = {name: card[name] for name in SEALED_CARD_FIELDS}
    values.update({name: card["provenance"][name] for name in SEALED_PROVENANCE_FIELDS})
    return {
        key: unicodedata.normalize("NFC", value) if isinstance(value, str) else value
        for key, value in values.items()
    }


def expected_digest(card: dict[str, Any]) -> str:
    """Hash the independently built canonical object with the mission's parameters."""
    text = json.dumps(
        expected_object(card), sort_keys=True, separators=(",", ":"), ensure_ascii=False
    )
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def write_deck(directory: Path, text: str, name: str = "deck.yaml") -> Path:
    """Write deck text to directory and return its path."""
    path = directory / name
    path.write_text(text, encoding="utf-8")
    return path


def parse(text: str) -> Any:
    """Parse deck text with validate.py's pinned loader settings."""
    return validate._new_yaml().load(text)


def round_trip(text: str) -> Any:
    """Parse deck text with ruamel's round-trip loader."""
    from ruamel.yaml import YAML

    return YAML(typ="rt").load(text)


def run(*arguments: Any) -> subprocess.CompletedProcess[str]:
    """Run the seal as a process."""
    return subprocess.run(
        [sys.executable, str(SCRIPT), *map(str, arguments)],
        capture_output=True,
        text=True,
        check=False,
    )


def temp_names(directory: Path) -> list[str]:
    """List the directory's entries, so a leftover temporary file is visible."""
    return sorted(entry.name for entry in directory.iterdir())


# Case 1: the known-answer vector.
def test_known_answer_vector(tmp_path: Path) -> None:
    """The tool's digest equals one the test builds and hashes itself."""
    document = parse(render_deck())
    card = document["cards"][0]
    object_seen = approval_hash.canonical_object(card, 1)
    assert object_seen == expected_object(DEFAULT_CARD)
    assert set(object_seen) == {
        "definition",
        "definition_dump_date",
        "definition_license",
        "definition_url",
        "example_id",
        "example_license",
        "example_sentence",
        "example_source",
        "part_of_speech",
        "word",
    }
    assert object_seen["example_id"] is None
    assert approval_hash.digest(card) == expected_digest(DEFAULT_CARD)


# Case 2: NFC and the decomposed spelling of the same text.
def test_nfc_equivalent_spellings_seal_identically() -> None:
    """A decomposed spelling normalises to the composed one, so digests match."""
    composed = make_card(definition="A caf\u00e9 with chairs.")
    decomposed = make_card(definition="A cafe\u0301 with chairs.")
    assert approval_hash.digest(parse(render_deck([composed]))["cards"][0]) == approval_hash.digest(
        parse(render_deck([decomposed]))["cards"][0]
    )
    assert approval_hash.digest(parse(render_deck([composed]))["cards"][0]) == expected_digest(
        composed
    )


# Case 3: an inserted space and a changed character.
def test_edits_that_survive_nfc_change_the_digest() -> None:
    """One inserted space and one changed character both move the seal."""
    base = approval_hash.digest(parse(render_deck())["cards"][0])
    spaced = approval_hash.digest(
        parse(render_deck([make_card(definition="A  living organism of the kingdom Plantae.")]))[
            "cards"
        ][0]
    )
    changed = approval_hash.digest(
        parse(render_deck([make_card(definition="A living organism of the kingdom Animalia.")]))[
            "cards"
        ][0]
    )
    assert base != spaced, "an inserted space must not be normalised away"
    assert base != changed


# Case 4: key order, the example_source location, and a null example_id.
def test_key_order_and_provenance_source() -> None:
    """Deck key order is irrelevant, example_source is read from provenance, null is a value."""
    ordered = render_deck()
    reordered = render_deck(
        card_order=[
            "word",
            "n",
            "approval_hash",
            "part_of_speech",
            "week",
            "example_sentence",
            "definition",
        ],
        provenance_order=[
            "example_license",
            "example_id",
            "example_source",
            "modifications",
            "modified",
            "definition_license",
            "definition_url",
            "definition_dump_date",
            "definition_source",
        ],
    )
    assert parse(ordered)["cards"][0] == parse(reordered)["cards"][0]
    assert approval_hash.digest(parse(ordered)["cards"][0]) == approval_hash.digest(
        parse(reordered)["cards"][0]
    )
    other_source = with_provenance(example_source="oewn-2026", example_id="oewn-1")
    seen = approval_hash.canonical_object(parse(render_deck([other_source]))["cards"][0], 1)
    assert seen["example_source"] == "oewn-2026"
    assert seen["example_id"] == "oewn-1"
    null_id = with_provenance(example_source="oewn-2026", example_id=None)
    empty_id = with_provenance(example_source="oewn-2026", example_id="")
    assert approval_hash.digest(parse(render_deck([null_id]))["cards"][0]) != approval_hash.digest(
        parse(render_deck([empty_id]))["cards"][0]
    )


# Case 5: --write over a deck of null hashes.
def test_write_stamps_every_null_card(tmp_path: Path) -> None:
    """Stamps all cards, keeps comments and key order, mode and parsed equality."""
    text = (
        "# authored deck\n"
        + render_deck([make_card(n=1), make_card(n=2, word="leaf")]).replace(
            "  - n: 1\n", "  - n: 1\n    # the seal covers the credits too\n"
        )
        + "\n# end of deck\n"
    )
    path = write_deck(tmp_path, text)
    os.chmod(path, 0o640)
    before_document = parse(text)
    before_rt = round_trip(text)

    result = run(path, "--write")

    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines() == [
        f"card 1: {expected_digest(DEFAULT_CARD)} null",
        f"card 2: {expected_digest(make_card(n=2, word='leaf'))} null",
    ]
    assert result.stderr.splitlines() == [
        f"card 1: stamped {expected_digest(DEFAULT_CARD)}",
        f"card 2: stamped {expected_digest(make_card(n=2, word='leaf'))}",
    ]
    written = path.read_text(encoding="utf-8")
    assert "# authored deck" in written
    assert "# the seal covers the credits too" in written
    assert "# end of deck" in written
    after_rt = round_trip(written)
    assert list(after_rt) == list(before_rt)
    assert [list(card) for card in after_rt["cards"]] == [list(card) for card in before_rt["cards"]]
    expected = copy.deepcopy(before_document)
    for card in expected["cards"]:
        card["approval_hash"] = expected_digest(card)
    assert parse(written) == expected
    assert stat.S_IMODE(path.stat().st_mode) == 0o640
    assert temp_names(tmp_path) == ["deck.yaml"]
    again = run(path)
    assert again.returncode == 0
    assert all(line.endswith(" match") for line in again.stdout.splitlines())


# Case 6: --write over an existing correct hash.
def test_write_leaves_a_correct_hash_alone(tmp_path: Path) -> None:
    """An already-approved deck is reported match and is not replaced."""
    card = make_card(approval_hash=expected_digest(DEFAULT_CARD))
    path = write_deck(tmp_path, render_deck([card]))
    before_bytes = path.read_bytes()
    before_inode = path.stat().st_ino

    result = run(path, "--write")

    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines() == [f"card 1: {expected_digest(DEFAULT_CARD)} match"]
    assert result.stderr == ""
    assert path.read_bytes() == before_bytes
    assert path.stat().st_ino == before_inode
    assert temp_names(tmp_path) == ["deck.yaml"]


# Case 7: --write over a mismatch, with and without --re-approve.
def test_mismatch_refuses_without_re_approve(tmp_path: Path) -> None:
    """A stale hash exits 1 and writes nothing; --re-approve re-stamps it."""
    stale = expected_digest(DEFAULT_CARD)
    path = write_deck(tmp_path, render_deck([make_card(approval_hash=stale)]))
    edited = path.read_text(encoding="utf-8").replace(
        "A living organism of the kingdom Plantae.", "A living organism of the kingdom Fungi."
    )
    path.write_text(edited, encoding="utf-8")
    before_bytes = path.read_bytes()

    refused = run(path, "--write")

    edited_card = make_card(definition="A living organism of the kingdom Fungi.")
    assert refused.returncode == 1
    assert refused.stdout.splitlines() == [f"card 1: {expected_digest(edited_card)} MISMATCH"]
    assert path.read_bytes() == before_bytes
    assert temp_names(tmp_path) == ["deck.yaml"]

    approved = run(path, "--write", "--re-approve")

    assert approved.returncode == 0, approved.stderr
    fresh = expected_digest(make_card(definition="A living organism of the kingdom Fungi."))
    assert approved.stderr.splitlines() == [f"card 1: re-approved {stale} -> {fresh}"]
    assert parse(path.read_text(encoding="utf-8"))["cards"][0]["approval_hash"] == fresh


# Case 8: the malformed-card refusals.
def assert_refused(tmp_path: Path, rendered: str, expected_line: str) -> None:
    """Run all three modes over a malformed deck and assert one named refusal each."""
    path = write_deck(tmp_path, rendered)
    before_bytes = path.read_bytes()
    for mode in ([], ["--write"], ["--write", "--re-approve"]):
        result = run(path, *mode)
        assert result.returncode == 1, (mode, result.stderr)
        assert result.stdout == ""
        assert "Traceback" not in result.stderr
        assert result.stderr.splitlines() == [expected_line], mode
    assert path.read_bytes() == before_bytes
    assert temp_names(tmp_path) == ["deck.yaml"]


def test_missing_field_is_refused_by_name(tmp_path: Path) -> None:
    """A provenance field the card drops is named with its dotted path."""
    provenance = {
        key: value for key, value in DEFAULT_PROVENANCE.items() if key != "example_license"
    }
    assert_refused(
        tmp_path,
        DECK_HEAD + render_card(make_card(provenance=provenance)),
        "card 1: provenance.example_license: missing",
    )


def test_unknown_example_source_is_refused_by_name(tmp_path: Path) -> None:
    """A source outside the schema's four values is named and enumerated."""
    assert_refused(
        tmp_path,
        render_deck([with_provenance(example_source="invented")]),
        "card 1: provenance.example_source: expected one of "
        "agent_draft, oewn-2026, tatoeba-cc0, wiktionary, found invented",
    )


def test_integer_definition_is_refused_by_name(tmp_path: Path) -> None:
    """A YAML integer where a string is required is named with its type."""
    assert_refused(
        tmp_path,
        render_deck([make_card(definition=2024)]),
        "card 1: definition: expected a string, found integer",
    )


def test_lone_surrogate_is_refused_by_name(tmp_path: Path) -> None:
    """A surrogate escape parses to a string that cannot encode, and is named."""
    rendered = render_deck().replace('word: "plant"', 'word: "\\ud800"')
    path = write_deck(tmp_path, rendered)
    before_bytes = path.read_bytes()

    result = run(path, "--write")

    assert result.returncode == 1
    assert result.stdout == ""
    assert result.stderr.splitlines() == ["card 1: word: not encodable as UTF-8 (lone surrogate)"]
    assert "Traceback" not in result.stderr
    assert path.read_bytes() == before_bytes
    assert temp_names(tmp_path) == ["deck.yaml"]


# Case 9: a write that cannot finish leaves the deck byte-identical.
def test_write_failure_in_read_only_directory(tmp_path: Path) -> None:
    """A read-only directory fails the write closed: bytes identical, no temp left."""
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        pytest.skip("root ignores directory permissions")
    locked = tmp_path / "locked"
    locked.mkdir()
    path = write_deck(locked, render_deck())
    before_bytes = path.read_bytes()
    os.chmod(locked, 0o500)
    try:
        result = run(path, "--write")
        assert result.returncode == 1
        assert "Traceback" not in result.stderr
        assert result.stderr.startswith("approval_hash: ")
        assert path.read_bytes() == before_bytes
        assert temp_names(locked) == ["deck.yaml"]
    finally:
        os.chmod(locked, 0o700)
    assert path.read_bytes() == before_bytes


# Case 10: --re-approve without --write.
def test_re_approve_requires_write(tmp_path: Path) -> None:
    """--re-approve alone is a usage error with exit code 2."""
    path = write_deck(tmp_path, render_deck())
    before_bytes = path.read_bytes()

    result = run(path, "--re-approve")

    assert result.returncode == 2
    assert result.stdout == ""
    assert result.stderr.splitlines() == ["approval_hash: --re-approve requires --write"]
    assert path.read_bytes() == before_bytes


# Case 11: one loader implementation.
def test_loader_identity() -> None:
    """The seal and the validator share one loader function object."""
    assert approval_hash.load_deck.__code__ is validate.load_deck.__code__


# Spanning test (R-04; added by the audit for OPR.0.3.0.1). The bytes `--write`
# publishes are read back through the module-level canonical functions that
# slice 02's lint will call, so a stamp the round-trip writer produced cannot
# disagree with the canonical loader that verifies it later.
def test_written_deck_rechecks_through_canonical_functions(tmp_path: Path) -> None:
    """A deck stamped by --write re-verifies through load_deck and digest."""
    path = write_deck(tmp_path, render_deck([make_card(n=1), make_card(n=2, word="leaf")]))
    result = run(path, "--write")
    assert result.returncode == 0, result.stderr
    document, error = approval_hash.load_deck(path)
    assert error is None
    cards = document["cards"]
    assert len(cards) == 2
    for position, card in enumerate(cards, start=1):
        assert card["approval_hash"] is not None
        assert card["approval_hash"] == approval_hash.digest(card, position)
        assert card["approval_hash"] == expected_digest(card)
