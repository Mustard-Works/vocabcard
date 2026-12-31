"""Contract tests for the VocabCard deck linter.

Every deck is built inline in ``tmp_path`` from the literal strings below; the
suite reads no fixture directory and commits no data. Case numbers are mission
SPEC 5.8's ``tests/test_lint.py`` table. Contract cases run the linter as a
process; the two identity assertions and the digest are judged by importing the
scripts by path, as ``tests/test_schema.py`` already does.
"""

from __future__ import annotations

import copy
import importlib.util
import json
import subprocess
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "vocabcard" / "skills" / "vocab-core"
SCRIPT = PLUGIN / "scripts" / "lint.py"
SEAL = PLUGIN / "scripts" / "approval_hash.py"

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
    "example_sentence": "The plant grew by the window.",
    "approval_hash": None,
    "provenance": DEFAULT_PROVENANCE,
}

DECK_HEAD = """\
grade_band: "k-2"
title: "Lint fixture"
description: "Inline deck for the linter contract tests."
print:
  page_size: "letter"
  grid: "2x2"
  cards_per_page: 4
  type_scale: "large"
  theme: "color"
source_policy:
  primary_wordlist: "Dolch"
  license: "CC-BY-SA-4.0"
  dictionary_source: "Wiktionary"
  allow_agent_draft_examples: true
cards:
"""


def _load_module(name: str, path: Path) -> ModuleType:
    """Import a plugin script by path, since it is not an installed package."""
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


lint = _load_module("vocabcard_lint", SCRIPT)
#: The same module names the linter asks for, so the identity cases see one implementation each.
approval_hash = importlib.import_module("vocabcard_approval_hash")
validate = importlib.import_module("vocabcard_validate")


def scalar(value: Any) -> str:
    """Render a Python value as a YAML scalar that loads back unchanged."""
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


def stamp(cards: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Seal every card with the approval seal's own digest, so only the tested rule can fire."""
    for card in cards:
        card["approval_hash"] = approval_hash.digest(card)
    return cards


def page_of_four(first: dict[str, Any]) -> list[dict[str, Any]]:
    """Return four cards in one week, so one sheet fills exactly and page arithmetic is silent."""
    return [
        first,
        make_card(n=2, word="leaf"),
        make_card(n=3, word="root"),
        make_card(n=4, word="stem"),
    ]


def write_deck(directory: Path, text: str, name: str = "deck.yaml") -> Path:
    """Write deck text to directory and return its path."""
    path = directory / name
    path.write_text(text, encoding="utf-8")
    return path


def run(*arguments: Any) -> subprocess.CompletedProcess[str]:
    """Run the linter as a process."""
    return subprocess.run(
        [sys.executable, str(SCRIPT), *map(str, arguments)],
        capture_output=True,
        text=True,
        check=False,
    )


def diagnostic_lines(result: subprocess.CompletedProcess[str]) -> list[str]:
    """Return the linter's stderr as a list of lines."""
    return result.stderr.splitlines()


def lint_deck_of(deck: Path, *flags: Any) -> list[str]:
    """Lint one deck and return its diagnostic lines, failing loudly on a traceback."""
    result = run(deck, *flags)
    assert "Traceback" not in result.stderr, result.stderr
    return diagnostic_lines(result)


# Case 1: a clean approved deck prints nothing.
def test_clean_approved_deck_is_silent(tmp_path: Path) -> None:
    """Four approved cards in one full week exit 0 with no output on either stream."""
    path = write_deck(tmp_path, render_deck(stamp(page_of_four(make_card()))))
    result = run(path)
    assert result.returncode == 0
    assert result.stdout == ""
    assert result.stderr == ""


# Case 2: one character edited in an approved definition.
def test_one_character_edit_breaks_the_seal(tmp_path: Path) -> None:
    """An edit that survives NFC makes the card's seal a mismatch, named by its path."""
    cards = stamp(page_of_four(make_card()))
    text = render_deck(cards).replace("kingdom Plantae", "kingdom Animalia", 1)
    path = write_deck(tmp_path, text)
    result = run(path)
    assert result.returncode == 1
    assert diagnostic_lines(result) == [
        "cards[0].approval_hash: does not match the card text (hash_mismatch)"
    ]


# Case 3: a null hash, with and without --allow-draft.
def test_null_hash_needs_allow_draft(tmp_path: Path) -> None:
    """A null seal is an error by default and accepted with --allow-draft."""
    cards = page_of_four(make_card())
    stamp(cards[1:])
    path = write_deck(tmp_path, render_deck(cards))
    refused = run(path)
    assert refused.returncode == 1
    assert diagnostic_lines(refused) == ["cards[0].approval_hash: not approved"]
    allowed = run(path, "--allow-draft")
    assert allowed.returncode == 0
    assert allowed.stdout == ""
    assert allowed.stderr == ""


# Case 4: a deck shaped like fetch_word.py's output.
def test_fetch_shaped_deck_has_no_false_positive(tmp_path: Path) -> None:
    """example_id null, modifications "" and modified false are a clean draft, not defects."""
    fetch_provenance = {
        "definition_source": "kaikki.org Wiktextract (simple-enwiktionary)",
        "definition_dump_date": "2026-12-31",
        "definition_url": "https://en.wiktionary.org/wiki/plant",
        "definition_license": "CC-BY-SA-4.0",
        "example_source": "wiktionary",
        "example_id": None,
        "example_license": "CC-BY-SA-4.0",
        "modified": False,
        "modifications": "",
    }
    cards = page_of_four(make_card(provenance=fetch_provenance))
    path = write_deck(tmp_path, render_deck(cards))
    result = run(path, "--allow-draft")
    assert result.returncode == 0
    assert result.stdout == ""
    assert result.stderr == ""


# Case 5: a whitespace-only required provenance value.
def test_whitespace_is_empty_provenance(tmp_path: Path) -> None:
    """definition_source of spaces is provenance_incomplete, named by field."""
    card = with_provenance(definition_source="   ")
    path = write_deck(tmp_path, render_deck(stamp(page_of_four(card))))
    assert lint_deck_of(path) == [
        "cards[0].provenance.definition_source: empty (provenance_incomplete)"
    ]


# Case 5b: modifications is required only when the source text was changed.
def test_modifications_required_only_when_modified(tmp_path: Path) -> None:
    """Modified true with an empty modifications is incomplete; a stated change is clean."""
    changed = with_provenance(modified=True, modifications="   ")
    defective = write_deck(tmp_path, render_deck(stamp(page_of_four(changed))), "defect.yaml")
    assert lint_deck_of(defective) == [
        "cards[0].provenance.modifications: empty (provenance_incomplete)"
    ]
    stated = with_provenance(modified=True, modifications="Lowercased the first word.")
    clean = write_deck(tmp_path, render_deck(stamp(page_of_four(stated))), "clean.yaml")
    result = run(clean)
    assert result.returncode == 0
    assert result.stderr == ""


# Case 6: the licence literal is SPDX, never prose.
@pytest.mark.parametrize("spelling", ["GPL-3.0", "CC BY-SA 4.0"])
def test_definition_licence_must_be_spdx(tmp_path: Path, spelling: str) -> None:
    """Both a wrong licence and the prose spelling fail, and the diagnostic names SPDX."""
    card = with_provenance(definition_license=spelling)
    path = write_deck(tmp_path, render_deck(stamp(page_of_four(card))))
    assert lint_deck_of(path) == [
        "cards[0].provenance.definition_license: "
        f"expected CC-BY-SA-4.0 (SPDX form), found {spelling}"
    ]


# Case 7: example licence and example id are paired with example_source.
def test_example_licence_must_match_source(tmp_path: Path) -> None:
    """A tatoeba example licensed CC-BY-4.0 names the licence the source requires."""
    card = with_provenance(
        example_source="tatoeba-cc0", example_id="11761154", example_license="CC-BY-4.0"
    )
    path = write_deck(tmp_path, render_deck(stamp(page_of_four(card))))
    assert lint_deck_of(path) == [
        "cards[0].provenance.example_license: tatoeba-cc0 requires CC0-1.0, found CC-BY-4.0"
    ]


def test_id_bearing_source_needs_an_id(tmp_path: Path) -> None:
    """A tatoeba example with a null id is one error naming the requirement."""
    card = with_provenance(example_source="tatoeba-cc0", example_id=None, example_license="CC0-1.0")
    path = write_deck(tmp_path, render_deck(stamp(page_of_four(card))))
    assert lint_deck_of(path) == [
        "cards[0].provenance.example_id: tatoeba-cc0 requires a non-empty id, found null"
    ]


# Case 8: a synthetic example on an unapproved card warns, and --strict exits 3.
def test_agent_draft_on_unapproved_card_warns(tmp_path: Path) -> None:
    """The draft example warns with exit 0, and only --strict turns it into exit 3."""
    draft = with_provenance(example_source="agent_draft")
    cards = stamp(
        [make_card(n=2, word="leaf"), make_card(n=3, word="root"), make_card(n=4, word="stem")]
    )
    cards.insert(0, draft)
    path = write_deck(tmp_path, render_deck(cards))
    relaxed = run(path, "--allow-draft")
    assert relaxed.returncode == 0
    assert diagnostic_lines(relaxed) == [
        "warning: cards[0].provenance.example_source: agent_draft, not yet approved"
    ]
    strict = run(path, "--allow-draft", "--strict")
    assert strict.returncode == 3
    assert diagnostic_lines(strict) == diagnostic_lines(relaxed)


# Case 9: an agent_draft example must carry the deck's own licence.
def test_agent_draft_licence_is_the_decks(tmp_path: Path) -> None:
    """A synthetic example licensed CC0-1.0 in a CC-BY-SA-4.0 deck is an error."""
    card = with_provenance(example_source="agent_draft", example_license="CC0-1.0")
    path = write_deck(tmp_path, render_deck(stamp(page_of_four(card))))
    assert lint_deck_of(path) == [
        "cards[0].provenance.example_license: agent_draft requires CC-BY-SA-4.0, found CC0-1.0"
    ]


# Case 10: a duplicate n is an error, a non-ascending n is a warning.
def test_duplicate_and_non_ascending_n(tmp_path: Path) -> None:
    """One error for the repeat, one warning for the descent, in that order."""
    cards = stamp(
        [
            make_card(n=2, word="leaf"),
            make_card(n=1),
            make_card(n=2, word="root"),
            make_card(n=3, word="stem"),
        ]
    )
    path = write_deck(tmp_path, render_deck(cards))
    result = run(path)
    assert result.returncode == 1
    assert diagnostic_lines(result) == [
        "cards[2].n: duplicate 2 (n_unique)",
        "warning: cards[1].n: 1 does not ascend after 2 (n_ascending)",
    ]


# Case 11: page arithmetic is per week, not deck-global.
def test_page_fill_is_per_week(tmp_path: Path) -> None:
    """Two weeks of five at cards_per_page 4 leave three slots each, named per week."""
    cards = stamp(
        [
            make_card(n=number, word=f"word{number}", week=1 if number <= 5 else 2)
            for number in range(1, 11)
        ]
    )
    path = write_deck(tmp_path, render_deck(cards))
    result = run(path)
    assert result.returncode == 0
    assert diagnostic_lines(result) == [
        "warning: week 1: 5 cards leave 3 empty slot(s) at cards_per_page=4 (page_fill)",
        "warning: week 2: 5 cards leave 3 empty slot(s) at cards_per_page=4 (page_fill)",
    ]


def test_page_fill_in_one_week(tmp_path: Path) -> None:
    """Ten cards in one week leave two slots, so the second reading names 2."""
    cards = stamp([make_card(n=number, word=f"word{number}") for number in range(1, 11)])
    path = write_deck(tmp_path, render_deck(cards))
    result = run(path)
    assert result.returncode == 0
    assert diagnostic_lines(result) == [
        "warning: week 1: 10 cards leave 2 empty slot(s) at cards_per_page=4 (page_fill)"
    ]


# Case 12: a document that is not a deck, a duplicate key, and an over-cap deck.
def test_non_deck_document_is_one_line(tmp_path: Path) -> None:
    """A mapping without cards is one line and no traceback."""
    path = write_deck(tmp_path, 'title: "Not a deck"\n')
    result = run(path)
    assert result.returncode == 1
    assert diagnostic_lines(result) == [
        "(document): not a deck lint can read; run validate.py first"
    ]


def test_duplicate_yaml_key_gets_validates_message(tmp_path: Path) -> None:
    """A repeated key is refused by the canonical loader, in the validator's wording."""
    path = write_deck(tmp_path, "cards:\n  - n: 1\n    n: 2\n    week: 1\n")
    result = run(path)
    assert result.returncode == 1
    lines = diagnostic_lines(result)
    assert len(lines) == 1
    assert lines[0].startswith("(document): ")


def test_over_cap_deck_gets_validates_message(tmp_path: Path) -> None:
    """A deck over 1 MiB is refused by the canonical loader, in the validator's wording."""
    path = write_deck(tmp_path, "cards: []\n# " + "x" * (1024 * 1024))
    result = run(path)
    assert result.returncode == 1
    lines = diagnostic_lines(result)
    assert len(lines) == 1
    assert "over the 1048576-byte limit" in lines[0]


# Case 13: the seal and the linter agree on one file.
def test_write_then_lint_round_trip(tmp_path: Path) -> None:
    """A commented deck stamped by approval_hash --write lints clean."""
    text = "# Deck under review.\n" + render_deck(page_of_four(make_card()))
    path = write_deck(tmp_path, text)
    sealed = subprocess.run(
        [sys.executable, str(SEAL), str(path), "--write"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert sealed.returncode == 0, sealed.stderr
    result = run(path)
    assert result.returncode == 0, result.stderr
    assert result.stdout == ""
    assert result.stderr == ""


# Case 14: one implementation each, not a second copy.
def test_one_digest_and_one_loader() -> None:
    """Lint calls the seal's digest and the validator's loader, not copies of them."""
    assert lint.digest.__code__ is approval_hash.digest.__code__
    assert lint.load_deck.__code__ is validate.load_deck.__code__
