"""Contract tests for the VocabCard deck schema and its validator.

Every deck is hand-built YAML text in this module; the suite writes no fixture
files and reads none. Both the positives and the negatives come from mission
SPEC 5.5. The validator is imported by path because it ships inside the plugin
rather than as an installed package.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from types import ModuleType

import pytest

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "vocabcard" / "skills" / "vocab-core"
VALIDATOR_PATH = PLUGIN / "scripts" / "validate.py"
SCHEMA_PATH = PLUGIN / "schemas" / "deck.schema.json"

HANDOFF_PROPERTIES = {
    "top": {"grade_band", "title", "description", "print", "source_policy", "cards"},
    "print": {"page_size", "grid", "cards_per_page", "type_scale", "theme"},
    "source_policy": {
        "primary_wordlist",
        "license",
        "dictionary_source",
        "allow_agent_draft_examples",
    },
    "card": {
        "n",
        "week",
        "word",
        "part_of_speech",
        "definition",
        "example_sentence",
        "approval_hash",
        "provenance",
    },
    "provenance": {
        "definition_source",
        "definition_dump_date",
        "definition_url",
        "definition_license",
        "example_source",
        "example_id",
        "example_license",
        "modified",
        "modifications",
    },
}

HANDOFF_ENUMS = {
    "grade_band": ["k-2", "3-5", "6-8", "9-12", "college", "gre", "custom"],
    "page_size": ["letter", "a4"],
    "grid": ["2x2", "2x3", "2x4", "2x5", "2x6"],
    "type_scale": ["extra-large", "large", "standard", "compact-medium", "compact"],
    "theme": ["color", "dark", "mono"],
    "example_source": ["wiktionary", "tatoeba-cc0", "oewn-2026", "agent_draft"],
}

ENUM_LOCATIONS = {
    "grade_band": ("top", "grade_band"),
    "page_size": ("print", "page_size"),
    "grid": ("print", "grid"),
    "type_scale": ("print", "type_scale"),
    "theme": ("print", "theme"),
    "example_source": ("provenance", "example_source"),
}

DEFAULT_PROVENANCE = {
    "definition_source": '"Open English WordNet"',
    "definition_dump_date": '"2026-02-01"',
    "definition_url": '"https://en.wiktionary.org/wiki/abacus"',
    "definition_license": '"CC-BY-SA-4.0"',
    "example_source": "wiktionary",
    "example_id": "null",
    "example_license": '"CC-BY-SA-4.0"',
    "modified": "false",
    "modifications": '""',
}

DEFAULT_CARD = {
    "n": "1",
    "week": "1",
    "word": '"abacus"',
    "part_of_speech": "noun",
    "definition": '"A frame of beads used for counting."',
    "example_sentence": '"She counted the beads on the abacus."',
    "approval_hash": "null",
    **DEFAULT_PROVENANCE,
}

DEFAULT_DECK = {
    "grade_band": '"3-5"',
    "title": '"Week 1 words"',
    "description": '""',
    "page_size": "letter",
    "grid": "2x2",
    "cards_per_page": "4",
    "type_scale": "standard",
    "theme": "color",
    "primary_wordlist": '"sublex-sample"',
    "license": '"CC-BY-SA-4.0"',
    "dictionary_source": '"Open English WordNet"',
    "allow_agent_draft_examples": "false",
}


def _load_validator() -> ModuleType:
    """Import validate.py by path, since it is not an installed package."""
    spec = importlib.util.spec_from_file_location("vocabcard_validate", VALIDATOR_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


validate = _load_validator()


def quote(value: str) -> str:
    """Return value as a double-quoted YAML scalar."""
    return f'"{value}"'


def provenance(**overrides: str) -> str:
    """Render the provenance block of one card, with optional field overrides."""
    fields = {**DEFAULT_PROVENANCE, **overrides}
    lines = ["    provenance:"]
    lines.extend(f"      {name}: {value}" for name, value in fields.items())
    return "\n".join(lines) + "\n"


def card(provenance_block: str | None = None, **overrides: str) -> str:
    """Render one card; an empty provenance block removes provenance entirely."""
    fields = {**DEFAULT_CARD, **overrides}
    block = provenance() if provenance_block is None else provenance_block
    head = "\n".join(
        [
            f"  - n: {fields['n']}",
            f"    week: {fields['week']}",
            f"    word: {fields['word']}",
            f"    part_of_speech: {fields['part_of_speech']}",
            f"    definition: {fields['definition']}",
            f"    example_sentence: {fields['example_sentence']}",
            f"    approval_hash: {fields['approval_hash']}",
        ]
    )
    return head + "\n" + block


def without_field(block: str, name: str) -> str:
    """Drop the line that defines name from a rendered card or provenance block."""
    kept = [
        line for line in block.splitlines(keepends=True) if line.strip().split(":", 1)[0] != name
    ]
    return "".join(kept)


def deck(cards: str | None = None, source_policy: str | None = None, **overrides: str) -> str:
    """Render a complete deck document as YAML text, with optional overrides."""
    fields = {**DEFAULT_DECK, **overrides}
    if source_policy is None:
        source_policy = (
            "source_policy:\n"
            f"  primary_wordlist: {fields['primary_wordlist']}\n"
            f"  license: {fields['license']}\n"
            f"  dictionary_source: {fields['dictionary_source']}\n"
            f"  allow_agent_draft_examples: {fields['allow_agent_draft_examples']}\n"
        )
    card_block = card() if cards is None else cards
    return (
        f"grade_band: {fields['grade_band']}\n"
        f"title: {fields['title']}\n"
        f"description: {fields['description']}\n"
        "print:\n"
        f"  page_size: {fields['page_size']}\n"
        f"  grid: {fields['grid']}\n"
        f"  cards_per_page: {fields['cards_per_page']}\n"
        f"  type_scale: {fields['type_scale']}\n"
        f"  theme: {fields['theme']}\n"
        f"{source_policy}"
        "cards:\n"
        f"{card_block}"
    )


def empty_cards_deck() -> str:
    """Render the valid deck with an empty cards list."""
    head, _, _ = deck().partition("\ncards:\n")
    return head + "\ncards: []\n"


def run_validation(
    capsys: pytest.CaptureFixture[str],
    tmp_path: Path,
    text: str,
    schema: Path | None = None,
) -> tuple[int, str]:
    """Write text to a deck file, run the validator, and return (exit code, stderr)."""
    deck_path = tmp_path / "deck.yaml"
    deck_path.write_text(text, encoding="utf-8")
    return run_validation_file(capsys, deck_path, schema)


def run_validation_file(
    capsys: pytest.CaptureFixture[str],
    deck_path: Path,
    schema: Path | None = None,
) -> tuple[int, str]:
    """Run the validator on an existing deck path and return (exit code, stderr)."""
    argv = [str(deck_path)]
    if schema is not None:
        argv += ["--schema", str(schema)]
    code = validate.main(argv)
    captured = capsys.readouterr()
    assert captured.out == ""
    return code, captured.err


def expect_failure(code: int, stderr: str, path: str) -> str:
    """Assert exit 1 and a line at path, returning that line."""
    assert code == 1, stderr
    for line in stderr.splitlines():
        if line.startswith(f"{path}:"):
            return line
    raise AssertionError(f"no error at {path} in:\n{stderr}")


def test_valid_deck_exits_zero(capsys: pytest.CaptureFixture[str], tmp_path: Path) -> None:
    """A complete valid deck validates and prints nothing."""
    code, stderr = run_validation(capsys, tmp_path, deck())
    assert code == 0, stderr
    assert stderr == ""


def test_default_sibling_schema_path_is_used(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """Running without --schema validates against the sibling schema."""
    deck_path = tmp_path / "deck.yaml"
    deck_path.write_text(deck(), encoding="utf-8")
    code = validate.main([str(deck_path)])
    captured = capsys.readouterr()
    assert code == 0, captured.err
    assert captured.out == ""


@pytest.mark.parametrize("value", ["k-2", "3-5", "6-8", "9-12", "college", "gre", "custom"])
def test_every_grade_band_is_accepted(
    capsys: pytest.CaptureFixture[str], tmp_path: Path, value: str
) -> None:
    """Every grade_band enum member is accepted."""
    code, stderr = run_validation(capsys, tmp_path, deck(grade_band=quote(value)))
    assert code == 0, stderr


@pytest.mark.parametrize("value", ["letter", "a4"])
def test_every_page_size_is_accepted(
    capsys: pytest.CaptureFixture[str], tmp_path: Path, value: str
) -> None:
    """Every page_size enum member is accepted."""
    code, stderr = run_validation(capsys, tmp_path, deck(page_size=value))
    assert code == 0, stderr


@pytest.mark.parametrize("value", ["2x2", "2x3", "2x4", "2x5", "2x6"])
def test_every_grid_is_accepted(
    capsys: pytest.CaptureFixture[str], tmp_path: Path, value: str
) -> None:
    """Every grid enum member is accepted with cards_per_page 4."""
    code, stderr = run_validation(capsys, tmp_path, deck(grid=value))
    assert code == 0, stderr


@pytest.mark.parametrize("value", ["extra-large", "large", "standard", "compact-medium", "compact"])
def test_every_type_scale_is_accepted(
    capsys: pytest.CaptureFixture[str], tmp_path: Path, value: str
) -> None:
    """Every type_scale enum member is accepted."""
    code, stderr = run_validation(capsys, tmp_path, deck(type_scale=value))
    assert code == 0, stderr


@pytest.mark.parametrize("value", ["color", "dark", "mono"])
def test_every_theme_is_accepted(
    capsys: pytest.CaptureFixture[str], tmp_path: Path, value: str
) -> None:
    """Every theme enum member is accepted."""
    code, stderr = run_validation(capsys, tmp_path, deck(theme=value))
    assert code == 0, stderr


@pytest.mark.parametrize("value", ["wiktionary", "tatoeba-cc0", "oewn-2026"])
def test_public_example_sources_are_accepted(
    capsys: pytest.CaptureFixture[str], tmp_path: Path, value: str
) -> None:
    """Every non-agent example_source is accepted under the default policy."""
    text = deck(cards=card(provenance_block=provenance(example_source=value)))
    code, stderr = run_validation(capsys, tmp_path, text)
    assert code == 0, stderr


def test_agent_draft_example_source_is_accepted_when_allowed(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """agent_draft is accepted when allow_agent_draft_examples is true."""
    text = deck(
        allow_agent_draft_examples="true",
        cards=card(provenance_block=provenance(example_source="agent_draft")),
    )
    code, stderr = run_validation(capsys, tmp_path, text)
    assert code == 0, stderr


@pytest.mark.parametrize("value", ["4", "12"])
def test_cards_per_page_bounds_are_accepted(
    capsys: pytest.CaptureFixture[str], tmp_path: Path, value: str
) -> None:
    """cards_per_page at 4 and at 12 is accepted."""
    grid = "2x2" if value == "4" else "2x6"
    code, stderr = run_validation(capsys, tmp_path, deck(grid=grid, cards_per_page=value))
    assert code == 0, stderr


def test_approval_hash_null_is_accepted(capsys: pytest.CaptureFixture[str], tmp_path: Path) -> None:
    """approval_hash null is accepted."""
    code, stderr = run_validation(capsys, tmp_path, deck(cards=card(approval_hash="null")))
    assert code == 0, stderr


def test_approval_hash_sixty_four_hex_is_accepted(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """A 64-character lowercase hex approval_hash is accepted."""
    text = deck(cards=card(approval_hash=quote("a" * 64)))
    code, stderr = run_validation(capsys, tmp_path, text)
    assert code == 0, stderr


def test_example_id_null_is_accepted(capsys: pytest.CaptureFixture[str], tmp_path: Path) -> None:
    """example_id null is accepted."""
    text = deck(cards=card(provenance_block=provenance(example_id="null")))
    code, stderr = run_validation(capsys, tmp_path, text)
    assert code == 0, stderr


def test_missing_card_provenance_is_reported(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """A card without provenance fails at the card path."""
    code, stderr = run_validation(capsys, tmp_path, deck(cards=card(provenance_block="")))
    line = expect_failure(code, stderr, "cards[0]")
    assert "provenance" in line


def test_provenance_missing_a_field_is_reported(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """A provenance block missing one of its nine fields fails at that block."""
    block = without_field(provenance(), "example_license")
    code, stderr = run_validation(capsys, tmp_path, deck(cards=card(provenance_block=block)))
    line = expect_failure(code, stderr, "cards[0].provenance")
    assert "example_license" in line


def test_invalid_grid_is_reported(capsys: pytest.CaptureFixture[str], tmp_path: Path) -> None:
    """A 2x7 grid fails the enum at print.grid."""
    code, stderr = run_validation(capsys, tmp_path, deck(grid='"2x7"'))
    expect_failure(code, stderr, "print.grid")


def test_invalid_example_source_is_reported(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """example_source owen-2026 fails the enum at its provenance field."""
    text = deck(cards=card(provenance_block=provenance(example_source="owen-2026")))
    code, stderr = run_validation(capsys, tmp_path, text)
    expect_failure(code, stderr, "cards[0].provenance.example_source")


def test_short_approval_hash_is_reported(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """An approval_hash that is not 64 hex characters fails at its field."""
    text = deck(cards=card(approval_hash='"abc123"'))
    code, stderr = run_validation(capsys, tmp_path, text)
    expect_failure(code, stderr, "cards[0].approval_hash")


def test_duplicate_card_n_in_a_second_week_is_reported(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """A second week reusing an n fails n_unique_across_deck at the later card."""
    text = deck(cards=card() + card(week="2"))
    code, stderr = run_validation(capsys, tmp_path, text)
    line = expect_failure(code, stderr, "cards[1].n")
    assert "n_unique_across_deck" in line


def test_empty_cards_is_reported(capsys: pytest.CaptureFixture[str], tmp_path: Path) -> None:
    """cards: [] fails minItems at cards."""
    code, stderr = run_validation(capsys, tmp_path, empty_cards_deck())
    expect_failure(code, stderr, "cards")


def test_unknown_card_property_is_reported_at_the_parent_path(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """An unknown card property is reported at cards[0], not the property path."""
    text = deck(cards=card() + '    sentence: "Extra."\n')
    code, stderr = run_validation(capsys, tmp_path, text)
    line = expect_failure(code, stderr, "cards[0]")
    assert "sentence" in line


def test_unknown_top_level_property_is_reported_at_root(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """An unknown top-level property is reported at (root)."""
    text = deck() + "deck_version: 1\n"
    code, stderr = run_validation(capsys, tmp_path, text)
    line = expect_failure(code, stderr, "(root)")
    assert "deck_version" in line


def test_card_n_of_zero_is_reported(capsys: pytest.CaptureFixture[str], tmp_path: Path) -> None:
    """Card n 0 fails the minimum at cards[0].n."""
    code, stderr = run_validation(capsys, tmp_path, deck(cards=card(n="0")))
    expect_failure(code, stderr, "cards[0].n")


def test_cards_per_page_of_thirteen_is_reported(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """cards_per_page 13 fails the maximum at print.cards_per_page."""
    code, stderr = run_validation(capsys, tmp_path, deck(grid="2x6", cards_per_page="13"))
    expect_failure(code, stderr, "print.cards_per_page")


def test_missing_source_policy_is_reported(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """A deck without source_policy fails at (root)."""
    code, stderr = run_validation(capsys, tmp_path, deck(source_policy=""))
    line = expect_failure(code, stderr, "(root)")
    assert "source_policy" in line


def test_unparseable_yaml_is_reported(capsys: pytest.CaptureFixture[str], tmp_path: Path) -> None:
    """A YAML syntax error is one (document) line."""
    code, stderr = run_validation(capsys, tmp_path, "title: [unclosed\n")
    line = expect_failure(code, stderr, "(document)")
    assert line.count("\n") == 0


def test_duplicate_yaml_key_is_reported(capsys: pytest.CaptureFixture[str], tmp_path: Path) -> None:
    """A duplicate YAML key is one (document) line."""
    code, stderr = run_validation(capsys, tmp_path, deck() + 'title: "Again"\n')
    expect_failure(code, stderr, "(document)")
    assert "duplicate key" in stderr
    assert stderr.count("\n") == 1


def test_non_https_definition_url_is_reported(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """A javascript: definition_url fails the https pattern."""
    text = deck(cards=card(provenance_block=provenance(definition_url='"javascript:alert(1)"')))
    code, stderr = run_validation(capsys, tmp_path, text)
    expect_failure(code, stderr, "cards[0].provenance.definition_url")


def test_empty_definition_license_is_reported(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """An empty definition_license fails minLength."""
    text = deck(cards=card(provenance_block=provenance(definition_license='""')))
    code, stderr = run_validation(capsys, tmp_path, text)
    expect_failure(code, stderr, "cards[0].provenance.definition_license")


@pytest.mark.parametrize("value", ['"2026-2-1"', '"2026-02-30"'])
def test_bad_definition_dump_date_is_reported(
    capsys: pytest.CaptureFixture[str], tmp_path: Path, value: str
) -> None:
    """A malformed or impossible dump date fails at its provenance field."""
    text = deck(cards=card(provenance_block=provenance(definition_dump_date=value)))
    code, stderr = run_validation(capsys, tmp_path, text)
    expect_failure(code, stderr, "cards[0].provenance.definition_dump_date")


def test_impossible_dump_date_names_its_invariant(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """An impossible calendar date is caught by the semantic invariant, not the pattern."""
    text = deck(cards=card(provenance_block=provenance(definition_dump_date='"2026-02-30"')))
    code, stderr = run_validation(capsys, tmp_path, text)
    line = expect_failure(code, stderr, "cards[0].provenance.definition_dump_date")
    assert "definition_dump_date_is_real_date" in line


def test_agent_draft_when_disallowed_is_reported(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """agent_draft under allow_agent_draft_examples: false is a structured error."""
    text = deck(cards=card(provenance_block=provenance(example_source="agent_draft")))
    code, stderr = run_validation(capsys, tmp_path, text)
    line = expect_failure(code, stderr, "cards[0].provenance.example_source")
    assert "agent_draft_examples_allowed" in line


def test_cards_per_page_over_grid_capacity_is_reported(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """cards_per_page over the grid capacity fails cards_per_page_within_grid_capacity."""
    code, stderr = run_validation(capsys, tmp_path, deck(grid='"2x2"', cards_per_page="5"))
    line = expect_failure(code, stderr, "print.cards_per_page")
    assert "cards_per_page_within_grid_capacity" in line


def test_cards_per_page_at_grid_capacity_is_accepted(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """cards_per_page equal to the grid capacity is accepted."""
    code, stderr = run_validation(capsys, tmp_path, deck(grid='"2x2"', cards_per_page="4"))
    assert code == 0, stderr


def test_unreadable_deck_is_reported(capsys: pytest.CaptureFixture[str], tmp_path: Path) -> None:
    """A deck path that cannot be read is one (document) line naming the path."""
    missing = tmp_path / "missing.yaml"
    code, stderr = run_validation_file(capsys, missing)
    line = expect_failure(code, stderr, "(document)")
    assert str(missing) in line


@pytest.mark.parametrize("content", ['{"type": "nonsense"}', "{ not json"])
def test_invalid_schema_is_reported(
    capsys: pytest.CaptureFixture[str], tmp_path: Path, content: str
) -> None:
    """An invalid or unreadable schema is one (schema) line naming the schema path."""
    schema_path = tmp_path / "broken.schema.json"
    schema_path.write_text(content, encoding="utf-8")
    code, stderr = run_validation(capsys, tmp_path, deck(), schema=schema_path)
    line = expect_failure(code, stderr, "(schema)")
    assert str(schema_path) in line
    assert stderr.count("\n") == 1


def test_escape_control_character_is_printed_escaped_on_one_line(
    capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    """An ESC character echoed from a deck value is escaped and stays on one line."""
    text = 'a: "x\\u001b"\na: "y"\n'
    code, stderr = run_validation(capsys, tmp_path, text)
    expect_failure(code, stderr, "(document)")
    assert stderr.count("\n") == 1
    assert "\x1b" not in stderr
    assert "\\x1b" in stderr


def test_oversized_deck_is_reported(capsys: pytest.CaptureFixture[str], tmp_path: Path) -> None:
    """A deck larger than 1 MiB is rejected before parsing."""
    huge = deck(description=quote("a" * (1024 * 1024)))
    code, stderr = run_validation(capsys, tmp_path, huge)
    line = expect_failure(code, stderr, "(document)")
    assert "1048576" in line


def test_alias_flood_is_reported(capsys: pytest.CaptureFixture[str], tmp_path: Path) -> None:
    """A document carrying more than 1000 alias tokens is rejected."""
    text = 'anchor: &a "value"\nrefs: [' + ", ".join(["*a"] * 1001) + "]\n"
    code, stderr = run_validation(capsys, tmp_path, text)
    line = expect_failure(code, stderr, "(document)")
    assert "1001 alias tokens" in line


def test_errors_are_sorted_by_path(capsys: pytest.CaptureFixture[str], tmp_path: Path) -> None:
    """Multiple errors are printed sorted by path then message."""
    text = deck(theme='"no"', grid='"2x7"')
    code, stderr = run_validation(capsys, tmp_path, text)
    expect_failure(code, stderr, "print.grid")
    paths = [line.split(":", 1)[0] for line in stderr.splitlines()]
    assert paths == sorted(paths)


def test_schema_matches_the_handoff_field_and_enum_lists() -> None:
    """The schema's property, required and enum sets equal the handoff's lists."""
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    nodes = {
        "top": schema,
        "print": schema["properties"]["print"],
        "source_policy": schema["properties"]["source_policy"],
        "card": schema["properties"]["cards"]["items"],
        "provenance": schema["properties"]["cards"]["items"]["properties"]["provenance"],
    }
    for name, node in nodes.items():
        assert set(node["properties"]) == HANDOFF_PROPERTIES[name], name
        assert set(node["required"]) == HANDOFF_PROPERTIES[name], name
    for enum_name, (node_name, property_name) in ENUM_LOCATIONS.items():
        actual = nodes[node_name]["properties"][property_name]["enum"]
        assert actual == HANDOFF_ENUMS[enum_name], enum_name


GRID_DIRECTION_CLAUSE = "a 2xN value means 2 columns by N rows"

# A letter standing for an axis is what produced two mutually contradictory strings in
# slice 04: "RxC" binds R to the first number, so it reads 2x6 as 6 columns by 2 rows.
ROWS_FIRST_FORMS = ("RxC", "R rows by C columns", "C columns by R rows", "rows by columns")


def test_grid_direction_prose_is_columns_first() -> None:
    """Both grid description strings state the numbers, columns first, and agree (R-19)."""
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    grid = schema["properties"]["print"]["properties"]["grid"]
    for text in (schema["description"], grid["description"]):
        assert GRID_DIRECTION_CLAUSE in text
        assert "N x 2" in text
        for wrong in ROWS_FIRST_FORMS:
            assert wrong not in text, wrong
    for value in grid["enum"]:
        assert value.split("x", 1)[0] == "2", f"{value} has a column count other than 2"
