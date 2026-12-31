"""Seal an approved VocabCard card with a canonical SHA-256 over ten fields.

Usage::

    python3 approval_hash.py <deck.yaml> [--write] [--re-approve]

The canonical form is a JSON object with exactly ten keys, read from one card:

========================  ==========================================
key                       read from
========================  ==========================================
``definition``            the card
``example_sentence``      the card
``part_of_speech``        the card
``word``                  the card
``definition_dump_date``  ``card["provenance"]``
``definition_license``    ``card["provenance"]``
``definition_url``        ``card["provenance"]``
``example_id``            ``card["provenance"]`` (a string or ``null``)
``example_license``       ``card["provenance"]``
``example_source``        ``card["provenance"]``
========================  ==========================================

The four text fields and the six provenance values are sealed together because
the printed footer and credits derive from the provenance: a swapped example id
or a rewritten definition URL changes what the deck credits without changing a
word of the definition. Normalisation is Unicode NFC and nothing else — no
strip, no whitespace collapse — so an NFC-equivalent respelling of an approved
value seals identically and any edit that survives NFC does not. The parsed YAML
value is hashed, never the file bytes, so line folding is already resolved by
the loader.

The object is serialised with
``json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)``,
encoded UTF-8, hashed with ``hashlib.sha256`` and rendered as 64 lowercase hex
characters.

Both modes print one line per card, in deck order, to stdout, describing the
state found before anything is written::

    card 3: <64-hex> null|match|MISMATCH

``card N`` is the card's 1-based position in ``cards`` — its ``cards[i]``
index plus one — because a malformed card is named the same way and the schema
does not require ``n`` to be unique or ordered. ``--write`` additionally
announces each change on stderr, ``card N: stamped <hex>`` or
``card N: re-approved <old> -> <new>``.

Exit codes: 0 when nothing needs re-approval in the mode asked for; 1 for a
mismatch without ``--re-approve``, a malformed card, or a failed write-side
verification; 2 for usage (``--re-approve`` without ``--write``).

This module does not validate a deck: no JSON Schema pass and no semantic
invariant. ``validate.py`` and ``lint.py`` own those. It loads the deck through
``validate.py``'s own ``load_deck`` — imported from this script's directory with
``importlib.util.spec_from_file_location`` — so the byte cap, alias cap and
duplicate-key refusal are one implementation. ``--write`` may edit through
ruamel's round-trip loader to keep comments and key order, but it re-reads the
written bytes with that canonical loader and confirms every stamp before the
file is replaced, failing closed.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import stat
import sys
import tempfile
import unicodedata
from pathlib import Path
from types import ModuleType
from typing import Any

from ruamel.yaml import YAML

SCRIPT_DIR = Path(__file__).resolve().parent
VALIDATOR_PATH = SCRIPT_DIR / "validate.py"

#: The ten sealed keys, in the order a malformed card is diagnosed.
CANONICAL_FIELDS = (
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
)
#: Values read from the card itself; every other canonical key comes from provenance.
CARD_FIELDS = frozenset({"definition", "example_sentence", "part_of_speech", "word"})
#: The four values the deck schema accepts for ``example_source``, in code-point order.
EXAMPLE_SOURCES = ("agent_draft", "oewn-2026", "tatoeba-cc0", "wiktionary")
#: The only canonical key that may hold JSON ``null``.
NULLABLE_FIELDS = frozenset({"example_id"})


class CardError(Exception):
    """A malformed card, named by its deck position and the offending field."""

    def __init__(self, position: int, field: str, reason: str) -> None:
        """Name the card by its deck position and the field that failed."""
        super().__init__(f"card {position}: {field}: {reason}")
        self.position = position
        self.field = field
        self.reason = reason


class DeckError(Exception):
    """A document this tool cannot read as a deck of cards."""


class WriteError(Exception):
    """A write-side failure; the deck is left untouched and no temp file remains."""


def _load_module(name: str, path: Path) -> ModuleType:
    """Import a sibling script by path, once per module name, under that name.

    The plugin is not an installed package, so the module is loaded from its
    file. Registering it in ``sys.modules`` before it runs means every caller
    that asks for the same name — ``lint.py`` in v0.3.0, a test — receives this
    one module object rather than a second copy of its functions.
    """
    existing = sys.modules.get(name)
    if existing is not None:
        return existing
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise WriteError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    try:
        spec.loader.exec_module(module)
    except BaseException:
        sys.modules.pop(name, None)
        raise
    return module


validate = _load_module("vocabcard_validate", VALIDATOR_PATH)
#: The canonical loader: one function object shared with validate.py, never a copy.
load_deck = validate.load_deck


def type_name(value: Any) -> str:
    """Return a YAML-flavoured name for a parsed value, for a diagnostic."""
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "float"
    if isinstance(value, str):
        return "string"
    if isinstance(value, dict):
        return "mapping"
    if isinstance(value, (list, tuple)):
        return "sequence"
    return type(value).__name__


def check_string(position: int, label: str, value: Any) -> None:
    """Refuse a non-string or an unencodable string, naming the field."""
    if not isinstance(value, str):
        raise CardError(position, label, f"expected a string, found {type_name(value)}")
    try:
        value.encode("utf-8")
    except UnicodeEncodeError:
        raise CardError(position, label, "not encodable as UTF-8 (lone surrogate)") from None


def canonical_object(card: Any, position: int) -> dict[str, str | None]:
    """Return the ten sealed values of one card, NFC-normalised, or raise CardError."""
    if not isinstance(card, dict):
        raise CardError(position, "(card)", f"expected a mapping, found {type_name(card)}")
    provenance = card.get("provenance")
    values: dict[str, str | None] = {}
    for field in CANONICAL_FIELDS:
        if field in CARD_FIELDS:
            label = field
            if field not in card:
                raise CardError(position, label, "missing")
            value = card[field]
        else:
            label = f"provenance.{field}"
            if not isinstance(provenance, dict):
                raise CardError(position, label, "missing (no provenance object)")
            if field not in provenance:
                raise CardError(position, label, "missing")
            value = provenance[field]
        if value is None and field in NULLABLE_FIELDS:
            values[field] = None
            continue
        check_string(position, label, value)
        values[field] = unicodedata.normalize("NFC", value)
    if values["example_source"] not in EXAMPLE_SOURCES:
        raise CardError(
            position,
            "provenance.example_source",
            f"expected one of {', '.join(EXAMPLE_SOURCES)}, found {values['example_source']}",
        )
    return values


def canonical_form(values: dict[str, str | None]) -> str:
    """Serialise a canonical object exactly as the seal hashes it."""
    return json.dumps(values, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def digest(card: Any, position: int = 1) -> str:
    """Return the canonical SHA-256 of one card as 64 lowercase hex characters."""
    text = canonical_form(canonical_object(card, position))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def deck_cards(document: Any) -> list[Any]:
    """Return the document's card list, or raise DeckError."""
    if not isinstance(document, dict) or not isinstance(document.get("cards"), list):
        raise DeckError("not a deck approval_hash can read")
    return document["cards"]


def card_status(card: Any, position: int) -> tuple[str, str | None]:
    """Return ``(digest, status)`` for one card: ``null``, ``match`` or ``MISMATCH``."""
    hexdigest = digest(card, position)
    stored = card.get("approval_hash")
    if stored is None:
        return hexdigest, "null"
    if stored == hexdigest:
        return hexdigest, "match"
    return hexdigest, "MISMATCH"


def read_deck(path: Path) -> Any:
    """Load a deck through the canonical loader, ending with one line on failure."""
    document, error = load_deck(path)
    if error is not None:
        raise WriteError(error)
    return document


def round_trip_document(path: Path) -> Any:
    """Load a deck through ruamel's round-trip loader so comments survive."""
    yaml = YAML(typ="rt")
    try:
        with path.open("r", encoding="utf-8") as handle:
            return yaml.load(handle)
    except (OSError, UnicodeDecodeError) as exc:
        reason = getattr(exc, "strerror", None) or exc
        raise WriteError(f"cannot read deck {path}: {reason}") from None


def verify_written(path: Path) -> None:
    """Re-read written bytes with the canonical loader and confirm every stamp."""
    document, error = load_deck(path)
    if error is not None:
        raise WriteError(f"the written deck does not load: {error}")
    for position, card in enumerate(deck_cards(document), start=1):
        expected = digest(card, position)
        if card.get("approval_hash") != expected:
            raise WriteError(f"card {position}: the written approval_hash does not verify")


def fsync_directory(directory: Path) -> None:
    """Flush a directory entry so the replace itself is durable."""
    descriptor = os.open(directory, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def stamp_deck(path: Path, changes: list[tuple[int, str, str | None]]) -> None:
    """Stamp the named cards through the round-trip loader and publish atomically.

    ``changes`` holds ``(position, new_digest, stored_value)`` for each card to
    change. The new document goes to a sibling temporary file that is flushed,
    fsynced, given the deck's mode and verified through the canonical loader;
    only then is it published with ``os.replace`` and a directory fsync.
    """
    document = round_trip_document(path)
    cards = deck_cards(document)
    for position, hexdigest, _stored in changes:
        cards[position - 1]["approval_hash"] = hexdigest
    mode = stat.S_IMODE(path.stat().st_mode)
    temporary: Path | None = None
    try:
        descriptor, name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
        temporary = Path(name)
        yaml = YAML(typ="rt")
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
            yaml.dump(document, handle)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temporary, mode)
        verify_written(temporary)
        os.replace(temporary, path)
        temporary = None
        fsync_directory(path.parent)
    except OSError as exc:
        reason = getattr(exc, "strerror", None) or exc
        raise WriteError(f"cannot write deck {path}: {reason}") from None
    finally:
        if temporary is not None:
            try:
                temporary.unlink()
            except OSError:
                pass


def announce(position: int, hexdigest: str, stored: Any) -> None:
    """Report one applied change on stderr."""
    if stored is None:
        print(f"card {position}: stamped {hexdigest}", file=sys.stderr)
    else:
        print(f"card {position}: re-approved {stored} -> {hexdigest}", file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    """Run the seal: print, stamp, or refuse."""
    parser = argparse.ArgumentParser(
        description="Seal a VocabCard deck with a canonical SHA-256 over ten card fields."
    )
    parser.add_argument("deck", type=Path, help="path to the deck YAML file")
    parser.add_argument("--write", action="store_true", help="stamp null approval_hash values")
    parser.add_argument(
        "--re-approve",
        action="store_true",
        help="re-stamp a non-null approval_hash that mismatches (requires --write)",
    )
    arguments = parser.parse_args(argv)
    if arguments.re_approve and not arguments.write:
        print("approval_hash: --re-approve requires --write", file=sys.stderr)
        return 2
    try:
        document = read_deck(arguments.deck)
        results = []
        for position, card in enumerate(deck_cards(document), start=1):
            hexdigest, status = card_status(card, position)
            stored = card.get("approval_hash") if isinstance(card, dict) else None
            results.append((position, hexdigest, status, stored))
    except DeckError as exc:
        print(f"(document): {exc}", file=sys.stderr)
        return 1
    except CardError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    except WriteError as exc:
        print(f"approval_hash: {exc}", file=sys.stderr)
        return 1
    for position, hexdigest, status, _stored in results:
        print(f"card {position}: {hexdigest} {status}")
    mismatched = [row for row in results if row[2] == "MISMATCH"]
    if mismatched and not arguments.re_approve:
        return 1
    if not arguments.write:
        return 0
    changes = [row for row in results if row[2] == "null" or row[2] == "MISMATCH"]
    if not changes:
        return 0
    try:
        stamp_deck(arguments.deck, [(row[0], row[1], row[3]) for row in changes])
    except WriteError as exc:
        print(f"approval_hash: {exc}", file=sys.stderr)
        return 1
    for position, hexdigest, _status, stored in changes:
        announce(position, hexdigest, stored)
    return 0


if __name__ == "__main__":
    sys.exit(main())
