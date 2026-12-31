"""Look up one word in a built VocabCard index and print its candidate senses as JSON.

Usage:
    python3 fetch_word.py --word <word> --db <cache.sqlite>
        [--edition <simple|full|any>] [--limit <n>] [--index-digest]

The index is opened read-only with a ``mode=ro`` URI, so a mistyped ``--db``
creates no file. One JSON document (``vocabcard.fetch/v1``) is written to
stdout: ``sort_keys=True``, UTF-8, one trailing newline, nothing else. Every
candidate carries schema-ready definition provenance and either an example
with its own source, id, licence and attribution, or ``needs_agent_draft``
when the fallback chain is empty. Candidates appear in document order
(``source_edition, pos, etymology_number, sense_index``); this script never
ranks them and never claims a sense is appropriate for a grade band.

This module imports no network module — not ``socket``, ``urllib``, ``http`` or
``requests`` — at module level or inside a function: fetching an archive is
``index_kaikki.py --download``'s single purpose. Its two encoded paths (the
read-only open URI and the entry URL) are built by ``percent_encode`` below,
which is why no ``urllib.parse`` import is needed either.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any

SCHEMA = "vocabcard.fetch/v1"
INDEX_USER_VERSION = 1
EDITION_LABELS = {"simple": "simple-enwiktionary", "full": "enwiktionary"}
DEFINITION_URL = "https://en.wiktionary.org/wiki/"
#: The document names each chain outcome by the string the deck schema accepts.
EXAMPLE_SOURCES = {"tatoeba": "tatoeba-cc0", "oewn": "oewn-2026"}
#: ``length(text)`` first; Tatoeba's numeric id needs the CAST, OEWN's is a string (R-18, R-19).
SUPPLEMENT_ORDER = {
    "tatoeba": "length(text) ASC, CAST(external_id AS INTEGER) ASC, external_id ASC",
    "oewn": "length(text) ASC, external_id ASC",
}
SOURCE_FIELDS = ("source", "edition", "version", "license", "attribution", "sha256", "bytes")
#: RFC 3986's unreserved characters; every other character is percent-encoded.
UNRESERVED = frozenset("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~")
CANDIDATE_SQL = """
SELECT word, word_display, source_edition, pos, etymology_number, sense_index,
       dump_sense_index, glosses_json, tags_json, examples_json, dump_date
FROM senses
WHERE word = ?
"""


class FetchError(Exception):
    """A failure that ends the fetch with exit code 1 and one stderr line."""


def emit(message: str) -> None:
    """Write one diagnostic line to stderr under the script's name."""
    sys.stderr.write(f"fetch_word.py: {message}\n")


def percent_encode(text: str, safe: str = "") -> str:
    """Percent-encode ``text`` as UTF-8 bytes, keeping RFC 3986 unreserved characters.

    Equivalent to ``urllib.parse.quote(text, safe=safe)`` for this module's two
    uses — the read-only open URI (``safe="/"``) and the entry URL (``safe=""``,
    so spaces already turned into underscores survive and a slash does not).
    """
    allowed = UNRESERVED.union(safe)
    return "".join(
        character
        if character in allowed
        else "".join(f"%{byte:02X}" for byte in character.encode("utf-8"))
        for character in text
    )


def non_negative_int(text: str) -> int:
    """Return zero or a positive integer, as ``--limit`` accepts."""
    try:
        value = int(text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"invalid integer: {text!r}") from exc
    if value < 0:
        raise argparse.ArgumentTypeError(f"must be zero or positive: {text!r}")
    return value


def open_index(path_text: str) -> sqlite3.Connection:
    """Open the index read-only and return it, or raise one of the four failure classes."""
    path = Path(path_text)
    if not path.is_file():
        raise FetchError(f"{path_text}: no such index file")
    uri = f"file:{percent_encode(str(path.resolve()), safe='/')}?mode=ro"
    try:
        connection = sqlite3.connect(uri, uri=True)
        connection.row_factory = sqlite3.Row
        version = connection.execute("PRAGMA user_version").fetchone()[0]
    except sqlite3.DatabaseError as exc:
        raise FetchError(f"{path_text}: not a SQLite database ({exc})") from exc
    if version != INDEX_USER_VERSION:
        connection.close()
        raise FetchError(
            f"{path_text}: unsupported index user_version {version} (expected {INDEX_USER_VERSION})"
        )
    tables = {
        row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type = 'table'")
    }
    if "senses" not in tables:
        connection.close()
        raise FetchError(f"{path_text}: index has no senses table")
    return connection


def read_sources(connection: sqlite3.Connection) -> dict[str, dict[str, Any]]:
    """Return the index's ``sources`` rows keyed by source name, in source order."""
    columns = ", ".join(SOURCE_FIELDS)
    rows = connection.execute(f"SELECT {columns} FROM sources ORDER BY source").fetchall()
    return {row["source"]: dict(row) for row in rows}


def load_json_list(text: str) -> list[Any]:
    """Return one stored JSON array, or an empty list when the column holds none."""
    try:
        value = json.loads(text)
    except (TypeError, ValueError):
        return []
    return value if isinstance(value, list) else []


def first_dump_example(examples_json: str) -> str | None:
    """Return the dump's first example text that is a non-empty string."""
    for item in load_json_list(examples_json):
        if isinstance(item, dict):
            text = item.get("text")
            if isinstance(text, str) and text:
                return text
    return None


def example_record(
    *,
    text: str,
    source: str,
    identifier: str | None,
    license_text: str,
    attribution: str,
) -> dict[str, Any]:
    """Return one example with the provenance the deck copies without translation."""
    return {
        "text": text,
        "source": source,
        "id": identifier,
        "license": license_text,
        "attribution": attribution,
        # Nothing in v0.2.0 rewrites sentence text (mission 5.6).
        "modified": False,
        "modifications": "",
    }


def supplement_example(
    connection: sqlite3.Connection,
    sources: dict[str, dict[str, Any]],
    word_key: str,
    used: set[tuple[str, str]],
) -> tuple[str, dict[str, Any]] | None:
    """Return the next unused supplement sentence and the source it came from.

    A supplement with no ``sources`` row is skipped rather than credited with an
    attribution the index does not carry, and a sentence already selected in this
    fetch is skipped so one sentence never illustrates two senses (R-19).
    """
    for source, label in EXAMPLE_SOURCES.items():
        identity = sources.get(source)
        if identity is None:
            continue
        cursor = connection.execute(
            "SELECT external_id, text, license FROM examples"
            f" WHERE word = ? AND source = ? ORDER BY {SUPPLEMENT_ORDER[source]}",
            (word_key, source),
        )
        for external_id, text, license_text in cursor:
            key = (source, external_id)
            if key in used:
                continue
            used.add(key)
            return source, example_record(
                text=text,
                source=label,
                identifier=external_id,
                license_text=license_text,
                attribution=identity["attribution"],
            )
    return None


def select_example(
    connection: sqlite3.Connection,
    sources: dict[str, dict[str, Any]],
    row: sqlite3.Row,
    used: set[tuple[str, str]],
) -> dict[str, Any] | None:
    """Return the example the chain selects for one sense, or ``None`` when it is empty."""
    dump_text = first_dump_example(row["examples_json"])
    if dump_text is not None:
        kaikki = sources["kaikki"]
        return example_record(
            text=dump_text,
            source="wiktionary",
            identifier=None,
            license_text=kaikki["license"],
            attribution=kaikki["attribution"],
        )
    selected = supplement_example(connection, sources, row["word"], used)
    return None if selected is None else selected[1]


def definition_url(word_display: str) -> str:
    """Return the entry-level Wiktionary URL, spaces as underscores and fully encoded (R-20)."""
    return DEFINITION_URL + percent_encode(word_display.replace(" ", "_"))


def build_candidate(
    connection: sqlite3.Connection,
    sources: dict[str, dict[str, Any]],
    row: sqlite3.Row,
    used: set[tuple[str, str]],
) -> dict[str, Any]:
    """Return one candidate document for one indexed sense."""
    glosses = [gloss for gloss in load_json_list(row["glosses_json"]) if isinstance(gloss, str)]
    if not glosses:
        # The builder never indexes a gloss-less sense (R-07), so this is a corrupt
        # index: emitting an empty definition.text would break the deck contract.
        raise FetchError(
            f"{row['word']}: sense {row['sense_index']} carries no gloss in this index"
        )
    tags = [tag for tag in load_json_list(row["tags_json"]) if isinstance(tag, str)]
    kaikki = sources["kaikki"]
    example = select_example(connection, sources, row, used)
    etymology_number = None if row["etymology_number"] == -1 else row["etymology_number"]
    return {
        "word": row["word"],
        "word_key": row["word"],
        "word_display": row["word_display"],
        "pos": row["pos"],
        "etymology_number": etymology_number,
        "sense_index": row["sense_index"],
        "dump_sense_index": row["dump_sense_index"],
        "edition": row["source_edition"],
        "glosses": glosses,
        "tags": tags,
        "definition": {
            "text": glosses[0],
            "source": f"kaikki.org Wiktextract ({row['source_edition']})",
            "dump_date": row["dump_date"],
            "url": definition_url(row["word_display"]),
            "license": kaikki["license"],
            "attribution": kaikki["attribution"],
        },
        "example": example,
        "needs_agent_draft": example is None,
    }


def candidate_rows(
    connection: sqlite3.Connection, word_key: str, edition: str, limit: int
) -> list[sqlite3.Row]:
    """Return the word's senses in document order, filtered and limited as asked."""
    sql = CANDIDATE_SQL
    parameters: list[Any] = [word_key]
    label = EDITION_LABELS.get(edition)
    if label is not None:
        sql += " AND source_edition = ?"
        parameters.append(label)
    sql += " ORDER BY source_edition, pos, etymology_number, sense_index"
    if limit:
        sql += " LIMIT ?"
        parameters.append(limit)
    return connection.execute(sql, parameters).fetchall()


def index_sha256(path: Path) -> str:
    """Return the SHA-256 of the index file's bytes, streamed."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_document(connection: sqlite3.Connection, args: argparse.Namespace) -> dict[str, Any]:
    """Return the one fetch document for this word, or raise a fetch failure."""
    sources = read_sources(connection)
    if "kaikki" not in sources:
        raise FetchError(f"{args.db}: index has no kaikki source row")
    kaikki = sources["kaikki"]
    word = args.word.strip()
    word_key = word.casefold()
    used: set[tuple[str, str]] = set()
    candidates = [
        build_candidate(connection, sources, row, used)
        for row in candidate_rows(connection, word_key, args.edition, args.limit)
    ]
    index: dict[str, Any] = {
        "path": args.db,
        "edition": kaikki["edition"],
        "dump_date": kaikki["version"],
    }
    if args.index_digest:
        index["sha256"] = index_sha256(Path(args.db))
    return {
        "schema": SCHEMA,
        "word": word,
        "word_key": word_key,
        "found": bool(candidates),
        "index": index,
        "sources": [sources[name] for name in sorted(sources)],
        "candidates": candidates,
    }


def main(argv: Sequence[str] | None = None) -> int:
    """Print one fetch document and return the process exit code."""
    parser = argparse.ArgumentParser(
        prog="fetch_word.py",
        description="Look up one word in a VocabCard index and print its candidates as JSON.",
    )
    parser.add_argument("--word", required=True, help="the word to look up")
    parser.add_argument("--db", required=True, help="path to a built index (opened read-only)")
    parser.add_argument(
        "--edition",
        choices=("any", "simple", "full"),
        default="any",
        help="restrict to one kaikki edition (default: any)",
    )
    parser.add_argument(
        "--limit",
        type=non_negative_int,
        default=0,
        help="maximum candidates; 0 returns every candidate (default: 0)",
    )
    parser.add_argument(
        "--index-digest",
        action="store_true",
        help="add index.sha256 to the document (used by the real-data proof)",
    )
    args = parser.parse_args(argv)

    connection: sqlite3.Connection | None = None
    try:
        connection = open_index(args.db)
        document = build_document(connection, args)
    except FetchError as exc:
        emit(str(exc))
        return 1
    except sqlite3.Error as exc:
        emit(f"{args.db}: {exc}")
        return 1
    except OSError as exc:
        emit(f"{args.db}: {exc.strerror or exc}")
        return 1
    finally:
        if connection is not None:
            connection.close()

    text = json.dumps(document, sort_keys=True, ensure_ascii=False)
    sys.stdout.buffer.write((text + "\n").encode("utf-8"))
    sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
