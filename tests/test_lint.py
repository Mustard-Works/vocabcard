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
  type_scale: "extra-large"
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
#: The ranker's own token rule, which the floor deliberately does not use (R-04).
disambiguate = _load_module("vocabcard_disambiguate", PLUGIN / "scripts" / "disambiguate.py")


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


def deck_on(
    text: str,
    *,
    grid: str,
    type_scale: str,
    page_size: str = "letter",
    cards_per_page: int = 4,
) -> str:
    """Rewrite the fixture header's print block, so a case can name another layout."""
    for old, new in (
        ('  page_size: "letter"', f'  page_size: "{page_size}"'),
        ('  grid: "2x2"', f'  grid: "{grid}"'),
        ("  cards_per_page: 4", f"  cards_per_page: {cards_per_page}"),
        ('  type_scale: "extra-large"', f'  type_scale: "{type_scale}"'),
    ):
        assert old in text, old
        text = text.replace(old, new, 1)
    return text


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


# Case 15: the sentence rule counts terminators followed by whitespace or the end.
def test_three_sentences_fail_and_two_pass(tmp_path: Path) -> None:
    """A third sentence is one error; two sentences and a trailing stop are silent."""
    three = write_deck(
        tmp_path,
        render_deck(stamp(page_of_four(make_card(definition="A plant. It grows. It eats.")))),
        "three.yaml",
    )
    assert lint_deck_of(three) == [
        "cards[0].definition: 3 sentences, over the 2-sentence maximum (definition_sentences)"
    ]
    two = write_deck(
        tmp_path,
        render_deck(stamp(page_of_four(make_card(definition="A plant. It grows in soil.")))),
        "two.yaml",
    )
    assert run(two).returncode == 0
    trailing = write_deck(
        tmp_path,
        render_deck(stamp(page_of_four(make_card(definition="A plant that grows in soil.")))),
        "trailing.yaml",
    )
    assert run(trailing).returncode == 0
    assert lint_deck_of(trailing) == []


# Case 16: an abbreviation followed by whitespace splits — the first named limitation.
def test_an_abbreviation_followed_by_whitespace_splits(tmp_path: Path) -> None:
    """``e.g.`` is read as a sentence end, pushing two real sentences over the maximum."""
    card = make_card(definition="A tool, e.g. a hammer, is used. It is heavy.")
    path = write_deck(tmp_path, render_deck(stamp(page_of_four(card))))
    assert lint_deck_of(path) == [
        "cards[0].definition: 3 sentences, over the 2-sentence maximum (definition_sentences)"
    ]


# Case 17: a terminator before a closing quote does not split — the second named limitation.
def test_a_terminator_before_a_closing_quote_does_not_split(tmp_path: Path) -> None:
    """``He said "go." Then he left.`` is one sentence, and the text is accepted."""
    card = make_card(definition='He said "go." Then he left.')
    path = write_deck(tmp_path, render_deck(stamp(page_of_four(card))))
    result = run(path)
    assert result.returncode == 0, result.stderr
    assert lint_deck_of(path) == []


# Case 18: the definition floor and the definition minimum are two rules, not one (R-01).
def test_a_two_word_definition_passes_the_floor_and_fails_the_minimum(tmp_path: Path) -> None:
    """``A language.`` clears ``definition_floor`` and is refused by ``definition_min_words``.

    The two rules are the point of the slice: the floor asks for one non-space character, the
    owner's minimum for four whitespace words, and a rule that conflated them would pass this
    text. Both are asserted against the one function object the renderer imports.
    """
    card = make_card(definition="A language.")
    path = write_deck(tmp_path, render_deck(stamp(page_of_four(card))))
    assert lint_deck_of(path) == [
        "cards[0].definition: 2 words, under the 4-word minimum (definition_min_words)"
    ]
    assert lint.split_rule(dict(card), 369) == ["definition_min_words"]
    assert "definition_floor" not in lint.split_rule(dict(card), 369)


# Case 19: a whitespace-only definition fails the floor, which the schema's minLength admits.
def test_a_whitespace_only_definition_fails_the_floor(tmp_path: Path) -> None:
    """A definition of one space names ``definition_floor`` (and, being empty, the minimum)."""
    card = make_card(definition=" ")
    path = write_deck(tmp_path, render_deck(stamp(page_of_four(card))))
    assert lint_deck_of(path) == [
        "cards[0].definition: 0 words, under the 4-word minimum (definition_min_words)",
        "cards[0].definition: empty: no character other than whitespace (definition_floor)",
    ]


# Case 20: the owner's four-word definition minimum.
def test_three_word_definition_fails_and_four_pass(tmp_path: Path) -> None:
    """Three words is refused naming the minimum; four is accepted."""
    three = write_deck(
        tmp_path,
        render_deck(stamp(page_of_four(make_card(definition="A short meaning")))),
        "three.yaml",
    )
    assert lint_deck_of(three) == [
        "cards[0].definition: 3 words, under the 4-word minimum (definition_min_words)"
    ]
    four = write_deck(
        tmp_path,
        render_deck(stamp(page_of_four(make_card(definition="A short word meaning")))),
        "four.yaml",
    )
    assert run(four).returncode == 0
    assert lint_deck_of(four) == []


# Case 21: the example floor, in the same whitespace words.
def test_three_word_example_fails_and_four_pass(tmp_path: Path) -> None:
    """A three-word example is refused naming the floor; a four-word one is accepted."""
    three = write_deck(
        tmp_path,
        render_deck(stamp(page_of_four(make_card(example_sentence="The plant grew.")))),
        "three.yaml",
    )
    assert lint_deck_of(three) == [
        "cards[0].example_sentence: 3 words, under the 4-word minimum (example_floor)"
    ]
    four = write_deck(
        tmp_path,
        render_deck(stamp(page_of_four(make_card(example_sentence="The plant grew tall.")))),
        "four.yaml",
    )
    assert run(four).returncode == 0
    assert lint_deck_of(four) == []


# Case 22: the floor's count is the 4–18 window's, not the ranker's tokenizer (R-04).
def test_the_floor_counts_the_windows_words_not_the_tokenizers() -> None:
    """On hyphen, apostrophe and punctuation cases the floor equals ``len(text.split())``.

    The window at ``disambiguate.py:494`` counts whitespace runs; ``disambiguate.tokenize``
    counts alphanumeric runs and would split ``well-known`` and ``don't`` in two, which is why
    the floor is not written with it. Where the two differ, the tokenizer's number is asserted
    beside the floor's so the difference is pinned rather than assumed.
    """
    table = [
        # text, whitespace words (the window's and the floor's), tokenize runs (the ranker's)
        ("well-known words in a row", 5, 6),
        ("don't stop the music now", 5, 6),
        ("The plant's leaves", 3, 4),
        ("Wait—what did that mean?", 4, 5),
        ("Three, four; five.", 3, 3),
    ]
    for text, words, runs in table:
        assert len(text.split()) == words, text
        assert lint.whitespace_words(text) == words, text
        assert len(disambiguate.tokenize(text)) == runs, text
    assert lint.EXAMPLE_FLOOR_WORDS == 4
    assert lint.DEFINITION_MIN_WORDS == 4


# Case 23: the shared budget, at the boundary and one character over.
def test_a_pair_at_the_budget_passes_and_one_character_over_fails(tmp_path: Path) -> None:
    """A pair of exactly 369 characters is silent; 370 names the budget and its layout."""
    budget = lint.BUDGET_CHARS[("2x2", "extra-large")]
    assert budget == 369
    definition = "A living organism of the kingdom Plantae that grows."
    example = "The plant grew by the window."

    def pair(total: int) -> dict[str, Any]:
        filler = total - len(definition) - len(example)
        assert filler >= 0
        return make_card(definition=definition, example_sentence=example + "y" * filler)

    at = write_deck(tmp_path, render_deck(stamp(page_of_four(pair(budget)))), "at.yaml")
    assert run(at).returncode == 0
    assert lint_deck_of(at) == []
    over = write_deck(tmp_path, render_deck(stamp(page_of_four(pair(budget + 1)))), "over.yaml")
    assert lint_deck_of(over) == [
        "cards[0]: 370 characters, over the 369-character budget for 2x2/extra-large "
        "(shared_budget)"
    ]


# Case 24: the number is the layout's, not the deck's or the band's.
def test_the_same_pair_on_another_layout_gets_that_layouts_number(tmp_path: Path) -> None:
    """A pair that fits 2x2 / extra-large is refused on 2x3 / large, naming 281."""
    budget = 369
    definition = "A living organism of the kingdom Plantae that grows."
    example = "The plant grew by the window."
    filler = budget - len(definition) - len(example)
    cards = stamp(
        page_of_four(make_card(definition=definition, example_sentence=example + "y" * filler))
    )
    text = deck_on(render_deck(cards), grid="2x3", type_scale="large", cards_per_page=4)
    path = write_deck(tmp_path, text)
    assert lint_deck_of(path) == [
        "cards[0]: 369 characters, over the 281-character budget for 2x3/large (shared_budget)"
    ]


# Case 25: the key is the physical pair, not the grade band.
def test_a_custom_band_on_a_measured_pair_gets_the_number(tmp_path: Path) -> None:
    """A band the table never heard of, on 2x2 / extra-large, is judged by that pair."""
    text = render_deck(stamp(page_of_four(make_card()))).replace(
        'grade_band: "k-2"', 'grade_band: "adult"', 1
    )
    path = write_deck(tmp_path, text)
    result = run(path)
    assert result.returncode == 0, result.stderr
    assert lint_deck_of(path) == []


# Case 26: an unmeasured pair is one error, and no per-card budget line (R-06).
def test_an_unmeasured_layout_is_exactly_one_error(tmp_path: Path) -> None:
    """2x3 / standard was never measured, so the deck is ungated and refused as such."""
    cards = stamp([make_card(n=number) for number in range(1, 7)])
    text = deck_on(render_deck(cards), grid="2x3", type_scale="standard", cards_per_page=6)
    path = write_deck(tmp_path, text)
    measured = "2x2/extra-large, 2x3/large, 2x4/standard, 2x5/compact-medium, 2x6/compact"
    assert lint_deck_of(path) == [
        f"print: no text budget measured for 2x3/standard; the measured pairs are {measured} "
        "(budget_unmeasured)"
    ]


# Case 27: a page that is not the measured Letter warns, because the number still applies.
def test_a_page_that_is_not_letter_warns(tmp_path: Path) -> None:
    """An A4 deck exits 0 with one warning, and exits 3 only under --strict."""
    text = deck_on(
        render_deck(stamp(page_of_four(make_card()))),
        grid="2x2",
        type_scale="extra-large",
        page_size="a4",
    )
    path = write_deck(tmp_path, text)
    relaxed = run(path)
    assert relaxed.returncode == 0
    assert diagnostic_lines(relaxed) == [
        "warning: print.page_size: a4 is not the measured page; the budget is measured on "
        "letter (budget_page_unmeasured)"
    ]
    strict = run(path, "--strict")
    assert strict.returncode == 3
    assert diagnostic_lines(strict) == diagnostic_lines(relaxed)


# Case 28: the rule set is one exported object and one table, which the renderer shares.
def test_the_rule_set_is_one_function_object_and_one_table() -> None:
    """``split_rule`` answers every per-card rule, in ``SPLIT_RULES`` order, from one table."""
    card = {
        "definition": "A thing. It grows. It eats.",
        "example_sentence": "Too short.",
    }
    assert lint.split_rule(card, 369) == [
        "definition_sentences",
        "example_floor",
    ]
    clean = {"definition": "A short word meaning", "example_sentence": "The plant grew tall."}
    assert lint.split_rule(clean, 369) == []
    assert lint.split_rule(clean, 39) == ["shared_budget"]
    assert list(lint.BUDGET_CHARS) == [
        ("2x2", "extra-large"),
        ("2x3", "large"),
        ("2x4", "standard"),
        ("2x5", "compact-medium"),
        ("2x6", "compact"),
    ]
    assert sorted(lint.BUDGET_CHARS.values()) == [278, 281, 293, 309, 369]
    assert lint.SPLIT_RULE == "text_budget_v1"
    assert lint.SPLIT_RULES == (
        "definition_sentences",
        "definition_floor",
        "definition_min_words",
        "example_floor",
        "shared_budget",
    )
