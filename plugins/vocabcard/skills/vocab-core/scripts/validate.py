"""Validate a VocabCard deck against the deck schema and its semantic invariants.

Usage:
    python3 validate.py <deck.yaml> [--schema <deck.schema.json>]

The schema is read from ``--schema`` or from the sibling
``schemas/deck.schema.json``. Every error goes to stderr as one sorted
``<json-path>: <message>`` line; a valid deck prints nothing and exits 0, a deck
with errors exits 1, and argparse usage errors exit 2.

The loader is pinned for determinism: ``YAML(typ="safe", pure=True)`` with YAML
1.2 semantics and ``allow_duplicate_keys=False``, reading a raw file no larger
than 1 MiB and a document carrying no more than 1000 alias tokens. Merge keys
(``<<``) are resolved by the safe loader before validation.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError
from ruamel.yaml import YAML
from ruamel.yaml.constructor import DuplicateKeyError
from ruamel.yaml.error import YAMLError
from ruamel.yaml.tokens import AliasToken

SCHEMA_PATH = Path(__file__).resolve().parent.parent / "schemas" / "deck.schema.json"
ROOT_LABEL = "(root)"
SCHEMA_LABEL = "(schema)"
DOCUMENT_LABEL = "(document)"
MAX_DECK_BYTES = 1024 * 1024
MAX_ALIAS_TOKENS = 1000
GRID_CAPACITY = {"2x2": 4, "2x3": 6, "2x4": 8, "2x5": 10, "2x6": 12}
DATE_PATTERN = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")


def escape_message(text: str) -> str:
    """Escape control characters and line breaks so output stays one terminal line."""
    pieces: list[str] = []
    for character in text:
        code = ord(character)
        if character == "\n":
            pieces.append("\\n")
        elif character == "\r":
            pieces.append("\\r")
        elif character == "\t":
            pieces.append("\\t")
        elif code < 0x20 or 0x7F <= code <= 0x9F:
            pieces.append(f"\\x{code:02x}")
        else:
            pieces.append(character)
    return "".join(pieces)


def format_path(path: Iterable[Any]) -> str:
    """Format a jsonschema error path as dotted keys with bracketed indexes."""
    text = ""
    for part in path:
        if isinstance(part, int):
            text += f"[{part}]"
        else:
            text = f"{text}.{part}" if text else str(part)
    return text or ROOT_LABEL


def _new_yaml() -> YAML:
    """Return the pinned, deterministic deck loader."""
    yaml = YAML(typ="safe", pure=True)
    yaml.version = (1, 2)
    yaml.allow_duplicate_keys = False
    return yaml


def _parser_message(exc: YAMLError) -> str:
    """Return a parser error as text; the formatter later flattens it to one line."""
    return str(exc).strip() or type(exc).__name__


def _duplicate_key_message(exc: DuplicateKeyError) -> str:
    """Return ruamel's duplicate-key problem text without its suppression note."""
    problem = exc.args[2] if len(exc.args) > 2 else None
    return problem if isinstance(problem, str) else _parser_message(exc)


def load_schema(path: Path) -> tuple[Any | None, str | None]:
    """Read and check a JSON Schema document, naming the schema path on failure."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        reason = getattr(exc, "strerror", None) or exc
        return None, f"cannot read schema {path}: {reason}"
    try:
        schema = json.loads(text)
    except json.JSONDecodeError as exc:
        return None, f"schema {path} is not valid JSON: {exc}"
    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as exc:
        return None, f"schema {path} is not a valid JSON Schema: {exc.message}"
    return schema, None


def load_deck(path: Path) -> tuple[Any | None, str | None]:
    """Read and parse a deck, returning the document or one error message."""
    try:
        raw = path.read_bytes()
    except OSError as exc:
        reason = getattr(exc, "strerror", None) or exc
        return None, f"cannot read deck {path}: {reason}"
    if len(raw) > MAX_DECK_BYTES:
        return None, f"deck {path} is {len(raw)} bytes, over the {MAX_DECK_BYTES}-byte limit"
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return None, f"deck {path} is not valid UTF-8: {exc}"
    yaml = _new_yaml()
    try:
        alias_count = sum(1 for token in yaml.scan(text) if isinstance(token, AliasToken))
    except YAMLError as exc:
        return None, _parser_message(exc)
    if alias_count > MAX_ALIAS_TOKENS:
        return None, (
            f"deck {path} uses {alias_count} alias tokens, over the {MAX_ALIAS_TOKENS}-token limit"
        )
    try:
        return yaml.load(text), None
    except DuplicateKeyError as exc:
        return None, _duplicate_key_message(exc)
    except YAMLError as exc:
        return None, _parser_message(exc)


def _is_real_date(text: str) -> bool:
    """Return whether YYYY-MM-DD text is a real calendar date."""
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        return False
    return True


def semantic_errors(document: Any) -> list[tuple[str, str]]:
    """Return the named cross-field errors JSON Schema cannot express."""
    errors: list[tuple[str, str]] = []
    if not isinstance(document, dict):
        return errors
    print_block = document.get("print")
    if isinstance(print_block, dict):
        grid = print_block.get("grid")
        cards_per_page = print_block.get("cards_per_page")
        if (
            isinstance(grid, str)
            and grid in GRID_CAPACITY
            and isinstance(cards_per_page, int)
            and not isinstance(cards_per_page, bool)
            and cards_per_page > GRID_CAPACITY[grid]
        ):
            errors.append(
                (
                    "print.cards_per_page",
                    f"{cards_per_page} exceeds the {grid} grid capacity of "
                    f"{GRID_CAPACITY[grid]} (cards_per_page_within_grid_capacity)",
                )
            )
    policy = document.get("source_policy")
    agent_draft_allowed = (
        policy.get("allow_agent_draft_examples") if isinstance(policy, dict) else None
    )
    cards = document.get("cards")
    if not isinstance(cards, list):
        return errors
    first_seen: dict[int, int] = {}
    for index, card in enumerate(cards):
        if not isinstance(card, dict):
            continue
        number = card.get("n")
        if isinstance(number, int) and not isinstance(number, bool):
            if number in first_seen:
                errors.append(
                    (
                        f"cards[{index}].n",
                        f"duplicate n {number}, first used by cards[{first_seen[number]}] "
                        "(n_unique_across_deck)",
                    )
                )
            else:
                first_seen[number] = index
        provenance = card.get("provenance")
        if not isinstance(provenance, dict):
            continue
        if provenance.get("example_source") == "agent_draft" and agent_draft_allowed is not True:
            errors.append(
                (
                    f"cards[{index}].provenance.example_source",
                    "agent_draft requires source_policy.allow_agent_draft_examples: true "
                    "(agent_draft_examples_allowed)",
                )
            )
        dump_date = provenance.get("definition_dump_date")
        if isinstance(dump_date, str) and DATE_PATTERN.fullmatch(dump_date):
            if not _is_real_date(dump_date):
                errors.append(
                    (
                        f"cards[{index}].provenance.definition_dump_date",
                        f"{dump_date} is not a real calendar date "
                        "(definition_dump_date_is_real_date)",
                    )
                )
    return errors


def emit_errors(errors: Iterable[tuple[str, str]]) -> None:
    """Write each error as one escaped ``<path>: <message>`` line to stderr."""
    for path, message in sorted(errors, key=lambda item: (item[0], item[1])):
        print(f"{escape_message(path)}: {escape_message(message)}", file=sys.stderr)


def main(argv: Sequence[str] | None = None) -> int:
    """Validate one deck file and return the process exit code."""
    parser = argparse.ArgumentParser(
        prog="validate.py",
        description="Validate a VocabCard deck against its JSON Schema and semantic checks.",
    )
    parser.add_argument("deck", type=Path, help="path to the deck YAML file")
    parser.add_argument(
        "--schema",
        type=Path,
        default=None,
        help="path to deck.schema.json (default: the sibling schema)",
    )
    args = parser.parse_args(argv)

    schema_path = args.schema if args.schema is not None else SCHEMA_PATH
    schema, schema_error = load_schema(schema_path)
    if schema_error is not None:
        emit_errors([(SCHEMA_LABEL, schema_error)])
        return 1

    document, document_error = load_deck(args.deck)
    if document_error is not None:
        emit_errors([(DOCUMENT_LABEL, document_error)])
        return 1

    errors = [
        (format_path(error.path), error.message)
        for error in Draft202012Validator(schema).iter_errors(document)
    ]
    errors.extend(semantic_errors(document))
    if not errors:
        return 0
    emit_errors(errors)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
