"""Build the VocabCard lexical index from a kaikki.org Wiktextract JSONL dump.

Usage::

    python3 index_kaikki.py --input <dump.jsonl[.gz|.bz2]> --edition <simple|full>
        --dump-date <YYYY-MM-DD> --out <index.sqlite> [--words <wordlist.txt>]
        [--tatoeba <sentences.tar.bz2|.tsv> --tatoeba-version <label>]
        [--oewn <export.zip|.jsonl[.gz]|.json> --oewn-version <label>]
        [--min-example-words 4] [--max-example-words 15] [--batch 5000]
        [--exclude-words <denylist.txt>] [--allow-large-oewn]
        [--skip-bad-lines] [--progress-every 1000000]

    python3 index_kaikki.py --download <kaikki|tatoeba|oewn>
        [--download-to .cache/downloads] [--force]

One streamed pass over the input yields one ``senses`` row per gloss-bearing
sense and one ``words`` row per single-token lookup key. Each optional
supplement is then streamed after ``words`` is populated, so association is
tested against the database rather than a Python set of every word. The index
is built in a unique partial file beside ``--out``, committed in batches, and
published with ``os.replace`` while an exclusive lock is held. Compression is
sniffed from the first bytes, never from the suffix. Exit codes: 0 built, 1 an
input, parse, lock or database failure, 2 a usage error.

``--download`` is the only network path and never builds. It fetches one
archive named by the recorded table into ``--download-to``, atomically and
without overwriting an existing file unless ``--force``. Exit codes there:
0 downloaded, 1 an I/O failure, an existing destination without ``--force``,
or a source whose table entry has ``license: null``; 2 a usage error.
"""

from __future__ import annotations

import argparse
import bz2
import datetime
import fcntl
import gzip
import hashlib
import json
import os
import re
import resource
import shutil
import sqlite3
import sys
import tarfile
import tempfile
import time
import zipfile
from collections.abc import Iterator, Sequence
from pathlib import Path
from typing import Any, BinaryIO

# The person's answer (queue row qitem-20261231070722-e98b036d505d83f7,
# ``kaikki-licence: "a"``): the extract is machine-read Wiktionary text, so it
# carries Wiktionary's licence by provenance. This is the one asserted licence
# constant; nothing here infers a licence from a name, a path or a suffix.
KAIKKI_LICENSE = "CC-BY-SA-4.0"
KAIKKI_ATTRIBUTION = "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org"

# The two supplement licences are recorded in DATA_ATTRIBUTION.md and were part
# of the mission's licence answers; the OEWN string names both parties the
# file's obligation requires (R-06), and nothing here infers either from a path.
TATOEBA_LICENSE = "CC0-1.0"
TATOEBA_ATTRIBUTION = "Tatoeba contributors (CC0 1.0, courtesy credit)"
OEWN_LICENSE = "CC-BY-4.0"
OEWN_ATTRIBUTION = (
    "Open English WordNet team and Princeton WordNet"
    " (CC BY 4.0; Princeton WordNet data under the WordNet License)"
)

EDITION_LABELS = {"simple": "simple-enwiktionary", "full": "enwiktionary"}
INDEX_USER_VERSION = 1
MIB = 1024 * 1024
MIN_DUMP_DATE = datetime.date(2000, 1, 1)
DATE_PATTERN = re.compile(r"\d{4}-\d{2}-\d{2}")
DECIMAL_PATTERN = re.compile(r"[0-9]+")
SYNSET_ID_PATTERN = re.compile(r"[0-9]{8}-[a-z]")
OEWN_ENTRY_POS_PATTERN = re.compile(r"(?:n|v|a|s|r)(?:-[0-9]+)?")
OEWN_JSON_LIMIT = 256 * MIB
OEWN_ALLOWED_LIMIT = 1024 * MIB
OEWN_ZIP_MEMBER_SUFFIX = ".json"
# The container forms the OEWN reader accepts, named here once so the download
# table and the reader cannot drift apart. The reader never picks a container by
# suffix: it sniffs a zip by content, a gzip by its magic, and a document by its
# first byte. This tuple is the vocabulary the download test asserts against.
OEWN_ACCEPTED_CONTAINERS = (".zip", ".jsonl.gz", ".json.gz", ".jsonl", ".json")
TATOEBA_MEMBER_SUFFIXES = (".csv", ".tsv")
TATOEBA_LANGUAGE = "eng"

# The one explicit download table: exactly three entries, one per source. Each
# URL was read from the source's own page on ``read_date`` — kaikki.org's raw
# data page names the Simple English extract, Tatoeba's downloads page carries
# the CC0 sentence export on its own download host, and en-word.net's downloads
# page lists the 2026 JSON export. Nothing here is guessed; a wrong URL is a
# dated record, not a coincidence. ``license`` copies DATA_ATTRIBUTION.md; a
# ``None`` entry is refused rather than filled in. ``max_bytes`` bounds the
# stream, and pinning an upstream digest is a named v1.0.0 gap.
DOWNLOAD_SOURCES: dict[str, dict[str, Any]] = {
    "kaikki": {
        "url": "https://kaikki.org/dictionary/downloads/simple/simple-extract.jsonl.gz",
        "read_from": "https://kaikki.org/dictionary/rawdata.html",
        "read_date": "2026-12-31",
        "license": KAIKKI_LICENSE,
        "filename": "simple-extract.jsonl.gz",
        "max_bytes": 64 * MIB,
    },
    "tatoeba": {
        "url": "https://downloads.tatoeba.org/exports/sentences_CC0.tar.bz2",
        "read_from": "https://tatoeba.org/en/downloads",
        "read_date": "2026-12-31",
        "license": TATOEBA_LICENSE,
        "filename": "sentences_CC0.tar.bz2",
        "max_bytes": 64 * MIB,
    },
    "oewn": {
        "url": "https://en-word.net/downloads/english-wordnet-2026-json.zip",
        "read_from": "https://en-word.net/downloads",
        "read_date": "2026-12-31",
        "license": OEWN_LICENSE,
        "filename": "english-wordnet-2026-json.zip",
        "max_bytes": 64 * MIB,
    },
}
DOWNLOAD_TIMEOUT_SECONDS = 300
DOWNLOAD_CHUNK_BYTES = 256 * 1024
DOWNLOAD_USER_AGENT = "vocabcard-indexer/0.2.0 (offline lexical index builder)"

SCHEMA_SQL = """
CREATE TABLE sources (
  source       TEXT PRIMARY KEY,
  edition      TEXT,
  version      TEXT NOT NULL,
  license      TEXT NOT NULL,
  attribution  TEXT NOT NULL,
  origin       TEXT NOT NULL,
  sha256       TEXT NOT NULL,
  bytes        INTEGER NOT NULL,
  filter       TEXT,
  params_json  TEXT NOT NULL
);

CREATE TABLE words (
  key TEXT PRIMARY KEY
);

CREATE TABLE senses (
  id                INTEGER PRIMARY KEY,
  word              TEXT NOT NULL,
  word_display      TEXT NOT NULL,
  source_edition    TEXT NOT NULL,
  pos               TEXT NOT NULL,
  etymology_number  INTEGER NOT NULL,
  sense_index       INTEGER NOT NULL,
  dump_sense_index  INTEGER,
  glosses_json      TEXT NOT NULL,
  tags_json         TEXT NOT NULL,
  examples_json     TEXT NOT NULL,
  dump_date         TEXT NOT NULL,
  UNIQUE (word, source_edition, pos, etymology_number, sense_index)
);
CREATE INDEX senses_by_word ON senses (word, source_edition);

CREATE TABLE examples (
  id           INTEGER PRIMARY KEY,
  word         TEXT NOT NULL,
  source       TEXT NOT NULL,
  external_id  TEXT NOT NULL,
  text         TEXT NOT NULL,
  license      TEXT NOT NULL,
  UNIQUE (source, external_id, word)
);
CREATE INDEX examples_by_word ON examples (word, source);
"""

INSERT_SENSE_SQL = """
INSERT INTO senses (
  word, word_display, source_edition, pos, etymology_number, sense_index,
  dump_sense_index, glosses_json, tags_json, examples_json, dump_date
) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
"""


class BuildError(Exception):
    """A failure that ends the build with exit code 1 and one stderr line."""


class UsageError(Exception):
    """A failure that ends the run with exit code 2 and one stderr line."""


def emit(message: str) -> None:
    """Write one diagnostic line to stderr under the script's name."""
    sys.stderr.write(f"index_kaikki.py: {message}\n")


def positive_int(text: str) -> int:
    """Return a strictly positive integer argument."""
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return value


def build_parser() -> argparse.ArgumentParser:
    """Return the argument parser for the build mode."""
    parser = argparse.ArgumentParser(
        prog="index_kaikki.py",
        description="Build the VocabCard lexical index from a Wiktextract JSONL dump.",
    )
    parser.add_argument("--input", help="dump path; compression is sniffed")
    parser.add_argument(
        "--edition",
        choices=sorted(EDITION_LABELS),
        help="simple (simple-enwiktionary) or full (enwiktionary)",
    )
    parser.add_argument("--dump-date", help="the dump's date, YYYY-MM-DD")
    parser.add_argument("--out", help="index database to publish")
    parser.add_argument("--words", help="word list; keep only senses whose key is listed")
    parser.add_argument("--tatoeba", help="Tatoeba CC0 sentences: a .tar.bz2 export or a .tsv file")
    parser.add_argument("--tatoeba-version", help="the required version label for --tatoeba (R-17)")
    parser.add_argument(
        "--oewn", help="Open English WordNet export: .jsonl[.gz] or a whole .json document"
    )
    parser.add_argument("--oewn-version", help="the required version label for --oewn (R-17)")
    parser.add_argument(
        "--exclude-words",
        help="denylist file; a supplement sentence carrying one of its tokens is not indexed",
    )
    parser.add_argument(
        "--allow-large-oewn",
        action="store_true",
        help="accept an OEWN .json document over 256 MiB, up to 1 GiB (R-14)",
    )
    parser.add_argument("--min-example-words", type=int, default=4, help="example lower bound")
    parser.add_argument("--max-example-words", type=int, default=15, help="example upper bound")
    parser.add_argument("--batch", type=positive_int, default=5000, help="rows per transaction")
    parser.add_argument(
        "--skip-bad-lines", action="store_true", help="count unparsable lines instead of failing"
    )
    parser.add_argument(
        "--progress-every", type=int, default=1_000_000, help="progress line every N lines"
    )
    parser.add_argument(
        "--download",
        choices=sorted(DOWNLOAD_SOURCES),
        help="fetch one recorded source archive into --download-to and build nothing",
    )
    parser.add_argument(
        "--download-to",
        default=None,
        help="directory for a --download archive (default .cache/downloads)",
    )
    parser.add_argument(
        "--force", action="store_true", help="replace an existing --download destination"
    )
    return parser


def resolve_dump_date(text: str, parser: argparse.ArgumentParser) -> str:
    """Return the canonical dump date, or end the run as a usage error."""
    if not DATE_PATTERN.fullmatch(text):
        parser.error(f"--dump-date must be YYYY-MM-DD, not {text!r}")
    try:
        value = datetime.date.fromisoformat(text)
    except ValueError:
        parser.error(f"--dump-date {text!r} is not a real calendar date")
    today = datetime.datetime.now(datetime.timezone.utc).date()
    if value < MIN_DUMP_DATE or value > today:
        parser.error(
            f"--dump-date {text} is outside {MIN_DUMP_DATE.isoformat()}..{today.isoformat()}"
        )
    return value.isoformat()


def validate_build_arguments(args: argparse.Namespace, parser: argparse.ArgumentParser) -> None:
    """End the run as a usage error when the build is missing a required flag."""
    missing = [
        flag
        for flag, value in (
            ("--input", args.input),
            ("--edition", args.edition),
            ("--dump-date", args.dump_date),
            ("--out", args.out),
        )
        if value is None
    ]
    if missing:
        parser.error(f"the build requires {', '.join(missing)}")
    if args.download_to is not None or args.force:
        parser.error("--download-to and --force are only valid with --download")


def validate_supplement_labels(args: argparse.Namespace, parser: argparse.ArgumentParser) -> None:
    """End the run as a usage error when a supplement arrives without its label."""
    if args.tatoeba is not None and args.tatoeba_version is None:
        parser.error("--tatoeba requires --tatoeba-version")
    if args.oewn is not None and args.oewn_version is None:
        parser.error("--oewn requires --oewn-version")


def sha256_file(path: Path) -> str:
    """Return the hex SHA-256 of a file's bytes, streamed in chunks."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(MIB), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sniff_compression(path: Path) -> str:
    """Return ``gzip``, ``bzip2`` or ``plain`` from the input's first bytes."""
    with path.open("rb") as handle:
        head = handle.read(3)
    if head[:2] == b"\x1f\x8b":
        return "gzip"
    if head[:3] == b"BZh":
        return "bzip2"
    return "plain"


def open_input_stream(path: Path) -> BinaryIO:
    """Open the input for binary line iteration, decompressing by content."""
    compression = sniff_compression(path)
    if compression == "gzip":
        return gzip.open(path, "rb")
    if compression == "bzip2":
        return bz2.open(path, "rb")
    return path.open("rb")


def load_word_filter(words: str | None) -> tuple[set[str] | None, str | None]:
    """Return the casefolded word filter and the digest of the file that holds it."""
    if words is None:
        return None, None
    path = Path(words)
    try:
        digest = sha256_file(path)
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"{words}: {exc.strerror or exc}") from exc
    keys = {line.strip().casefold() for line in text.splitlines()}
    keys.discard("")
    return keys, digest


def tokenize(text: str) -> list[str]:
    """Return the casefolded maximal ``str.isalnum()`` runs of one text.

    Mission section 5.7 defines a token as a maximal run of ``str.isalnum()``
    characters compared after ``str.casefold()``. This is the one tokeniser:
    sentence association, the denylist and both supplement readers use it.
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


def sentence_tokens(
    text: str, denylist: frozenset[str], min_words: int, max_words: int
) -> list[str] | None:
    """Return a sentence's tokens when it is indexable, else ``None``.

    A supplement sentence is indexable only when its whitespace-token count is
    within the example bounds and it contains no denylisted token (R-02, R-13).
    """
    if not min_words <= len(text.split()) <= max_words:
        return None
    tokens = tokenize(text)
    if denylist.intersection(tokens):
        return None
    return tokens


def load_denylist(denylist: str | None) -> tuple[frozenset[str], str | None]:
    """Return the casefolded denylist tokens and the file's SHA-256."""
    if denylist is None:
        return frozenset(), None
    path = Path(denylist)
    try:
        digest = sha256_file(path)
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"{denylist}: {exc.strerror or exc}") from exc
    tokens = {line.strip().casefold() for line in text.splitlines()}
    tokens.discard("")
    return frozenset(tokens), digest


class WordIndex:
    """Membership test against the ``words`` table, without holding every key."""

    def __init__(self, connection: sqlite3.Connection) -> None:
        """Hold the connection and a cursor for the membership query."""
        self._cursor = connection.cursor()

    def __contains__(self, key: str) -> bool:
        """Return whether the build's ``words`` table carries one key."""
        row = self._cursor.execute("SELECT 1 FROM words WHERE key = ?", (key,)).fetchone()
        return row is not None

    def close(self) -> None:
        """Close the membership cursor."""
        self._cursor.close()


def integer_or_none(value: Any) -> int | None:
    """Return an integer the dump supplied, else ``None``."""
    if isinstance(value, bool) or not isinstance(value, int):
        return None
    return value


def json_array(values: Any, keep: type) -> str:
    """Serialise one dump list to JSON, keeping only entries of the given type."""
    if not isinstance(values, list):
        values = []
    return json.dumps(
        [value for value in values if isinstance(value, keep)],
        ensure_ascii=False,
    )


def glosses_are_usable(glosses: Any) -> bool:
    """Return whether a sense carries a non-empty first gloss."""
    return (
        isinstance(glosses, list)
        and bool(glosses)
        and isinstance(glosses[0], str)
        and glosses[0] != ""
    )


def iter_entries(
    path: Path, label: str, skip_bad_lines: bool
) -> Iterator[tuple[int, dict[str, Any] | None]]:
    """Yield ``(line number, entry)`` for each usable line of the input.

    A line that is not UTF-8, not JSON, or not a JSON object carrying a
    non-empty ``word`` and ``pos`` is malformed: it ends the build unless
    ``skip_bad_lines`` is set, in which case ``None`` is yielded so the caller
    can count it. A hard-redirect marker (``redirect`` with no ``word``) is not
    an entry and is skipped without a line being yielded.
    """
    try:
        stream = open_input_stream(path)
    except OSError as exc:
        raise BuildError(f"{label}: {exc.strerror or exc}") from exc
    try:
        for lineno, raw in enumerate(stream, 1):
            entry: dict[str, Any] | None = None
            reason: str | None = None
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError as exc:
                reason = f"not UTF-8 ({exc.reason})"
            else:
                try:
                    value = json.loads(text)
                except json.JSONDecodeError as exc:
                    reason = f"not JSON ({exc.msg})"
                else:
                    if not isinstance(value, dict):
                        reason = "not a JSON object"
                    elif "word" not in value and isinstance(value.get("redirect"), str):
                        # Wiktextract emits a hard-redirect marker for a page that
                        # only points elsewhere. It carries no lexical content, so
                        # it is not an entry and yields nothing; it is neither a
                        # malformed line nor a gloss-less sense.
                        continue
                    elif not (isinstance(value.get("word"), str) and value["word"]):
                        reason = "no word"
                    elif not (isinstance(value.get("pos"), str) and value["pos"]):
                        reason = "no part of speech"
                    else:
                        entry = value
            if reason is not None:
                if not skip_bad_lines:
                    raise BuildError(f"{label}:{lineno}: {reason}")
                yield lineno, None
                continue
            yield lineno, entry
    finally:
        stream.close()


def sense_rows(
    entry: dict[str, Any],
    edition_label: str,
    dump_date: str,
    offsets: dict[tuple[str, str, str, int], int],
    word_filter: set[str] | None,
) -> tuple[list[tuple[tuple[Any, ...], str | None]], int]:
    """Return the index rows and the no-gloss count for one dump entry.

    ``offsets`` carries the running ordinal per ``(word, edition, pos,
    etymology)`` so ``sense_index`` stays unique across entries that share a
    key. It advances for every entry read, filtered or not, so a ``--words``
    build assigns the same ordinals as the full build.
    """
    word_display = entry["word"]
    word_key = word_display.strip().casefold()
    pos = entry["pos"]
    etymology = integer_or_none(entry.get("etymology_number"))
    if etymology is None:
        etymology = -1
    senses = entry.get("senses")
    if not isinstance(senses, list):
        senses = []
    identity = (word_key, edition_label, pos, etymology)
    offset = offsets.get(identity, 0)
    offsets[identity] = offset + len(senses)
    if word_filter is not None and word_key not in word_filter:
        return [], 0
    single_token = bool(word_key) and not any(character.isspace() for character in word_key)
    rows: list[tuple[tuple[Any, ...], str | None]] = []
    skipped = 0
    for position, sense in enumerate(senses):
        if not isinstance(sense, dict):
            skipped += 1
            continue
        glosses = sense.get("glosses")
        if not glosses_are_usable(glosses):
            skipped += 1
            continue
        row = (
            word_key,
            word_display,
            edition_label,
            pos,
            etymology,
            offset + position,
            integer_or_none(sense.get("sense_index")),
            json_array(glosses, str),
            json_array(sense.get("tags"), str),
            json_array(sense.get("examples"), dict),
            dump_date,
        )
        rows.append((row, word_key if single_token else None))
    return rows, skipped


class IndexWriter:
    """Buffered row writer that commits at most ``--batch`` rows per transaction."""

    def __init__(self, connection: sqlite3.Connection, batch: int) -> None:
        """Hold the connection and the transaction size."""
        self._connection = connection
        self._batch = batch
        self._pending: list[tuple[str, tuple[Any, ...]]] = []

    def add(self, row: tuple[Any, ...], word_key: str | None) -> None:
        """Queue one sense row and, when it has a key, its ``words`` row."""
        if len(self._pending) >= self._batch:
            self.flush()
        self._pending.append(("sense", row))
        if word_key is not None:
            if len(self._pending) >= self._batch:
                self.flush()
            self._pending.append(("word", (word_key,)))

    def flush(self) -> None:
        """Commit every pending row in one transaction."""
        if not self._pending:
            return
        senses = [row for kind, row in self._pending if kind == "sense"]
        words = [row for kind, row in self._pending if kind == "word"]
        self._connection.execute("BEGIN IMMEDIATE")
        try:
            if words:
                self._connection.executemany("INSERT OR IGNORE INTO words (key) VALUES (?)", words)
            if senses:
                self._connection.executemany(INSERT_SENSE_SQL, senses)
        except sqlite3.Error:
            self._connection.execute("ROLLBACK")
            raise
        self._connection.execute("COMMIT")
        self._pending.clear()


class ExampleWriter:
    """Insert supplement example rows in ``--batch``-sized transactions."""

    def __init__(self, connection: sqlite3.Connection, batch: int) -> None:
        """Hold the connection and the transaction size."""
        self._connection = connection
        self._batch = batch
        self._pending: list[tuple[str, str, str, str, str]] = []

    def add(self, word: str, source: str, external_id: str, text: str, license: str) -> None:
        """Queue one example row and commit when the batch is full."""
        self._pending.append((word, source, external_id, text, license))
        if len(self._pending) >= self._batch:
            self.flush()

    def flush(self) -> None:
        """Commit every pending example row in one transaction."""
        if not self._pending:
            return
        self._connection.execute("BEGIN IMMEDIATE")
        try:
            self._connection.executemany(
                "INSERT OR IGNORE INTO examples (word, source, external_id, text, license)"
                " VALUES (?, ?, ?, ?, ?)",
                self._pending,
            )
        except sqlite3.Error:
            self._connection.execute("ROLLBACK")
            raise
        self._connection.execute("COMMIT")
        self._pending.clear()


def create_schema(connection: sqlite3.Connection) -> None:
    """Create the v1 tables and pin the pragmas the index contract names."""
    connection.execute(f"PRAGMA user_version = {INDEX_USER_VERSION}")
    connection.execute("PRAGMA journal_mode = DELETE")
    connection.execute("PRAGMA synchronous = FULL")
    connection.executescript(SCHEMA_SQL)


def build_params(
    args: argparse.Namespace,
    edition_label: str,
    filter_digest: str | None,
    denylist_digest: str | None,
    skipped_lines: int,
) -> str:
    """Return the canonical JSON of the resolved build parameters."""
    params = {
        "allow_large_oewn": bool(args.allow_large_oewn),
        "batch": args.batch,
        "edition": edition_label,
        "exclude_words": args.exclude_words,
        "exclude_words_sha256": denylist_digest,
        "filter_sha256": filter_digest,
        "max_example_words": args.max_example_words,
        "min_example_words": args.min_example_words,
        "oewn_version": args.oewn_version,
        "skip_bad_lines": bool(args.skip_bad_lines),
        "skipped_lines": skipped_lines,
        "tatoeba_version": args.tatoeba_version,
        "user_version": INDEX_USER_VERSION,
    }
    return json.dumps(params, sort_keys=True)


def stream_pass(
    connection: sqlite3.Connection,
    args: argparse.Namespace,
    input_path: Path,
    input_label: str,
    edition_label: str,
    word_filter: set[str] | None,
) -> dict[str, int]:
    """Stream the input once, indexing every gloss-bearing sense."""
    writer = IndexWriter(connection, args.batch)
    offsets: dict[tuple[str, str, str, int], int] = {}
    counts = {"senses": 0, "skipped_no_gloss": 0, "skipped_lines": 0}
    for lineno, entry in iter_entries(input_path, input_label, args.skip_bad_lines):
        if entry is None:
            counts["skipped_lines"] += 1
            continue
        rows, skipped = sense_rows(entry, edition_label, args.dump_date, offsets, word_filter)
        counts["skipped_no_gloss"] += skipped
        counts["senses"] += len(rows)
        for row, word_key in rows:
            writer.add(row, word_key)
        if args.progress_every > 0 and lineno % args.progress_every == 0:
            emit(f"progress lines={lineno} senses={counts['senses']}")
    writer.flush()
    return counts


def open_gzip_or_plain(path: Path) -> BinaryIO:
    """Open a file for binary reading, decompressing gzip by content."""
    if sniff_compression(path) == "gzip":
        return gzip.open(path, "rb")
    return path.open("rb")


def _iter_tatoeba_lines(
    handle: BinaryIO, label: str, skip_bad_lines: bool
) -> Iterator[tuple[int, str, str] | None]:
    """Yield the English sentences of one tab-separated Tatoeba stream.

    A line is ``id<TAB>lang<TAB>text``; the CC0 export appends a fourth
    ``date-added`` column, which is discarded and never reaches the text. Any
    other field count is a bad line under R-11.
    """
    for lineno, raw in enumerate(handle, 1):
        fields: list[str] = []
        reason: str | None = None
        try:
            line = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            reason = f"not UTF-8 ({exc.reason})"
        else:
            fields = line.rstrip("\r\n").split("\t")
            if len(fields) not in (3, 4):
                reason = "not id<TAB>lang<TAB>text[<TAB>date-added]"
            elif not DECIMAL_PATTERN.fullmatch(fields[0]):
                reason = "non-numeric sentence id"
        if reason is not None:
            if not skip_bad_lines:
                raise BuildError(f"{label}:{lineno}: {reason}")
            yield None
            continue
        sentence_id, language, text = fields[:3]
        if language != TATOEBA_LANGUAGE:
            continue
        yield lineno, sentence_id, text


def iter_tatoeba_sentences(
    path: Path, label: str, skip_bad_lines: bool
) -> Iterator[tuple[int, str, str] | None]:
    """Yield English sentences from a Tatoeba ``.tar.bz2`` export or ``.tsv`` file.

    The CC0 export is a bzip2 tar holding ``sentences.csv``; each line is
    ``id<TAB>lang<TAB>text``, and the export's fourth ``date-added`` column is
    discarded. A plain ``.tsv`` file with the same layout is read directly, and
    compression is sniffed from the first bytes. A line that is not three or
    four tab-separated fields, or whose id is not decimal, is a bad line under
    R-11. A sentence in another language is skipped, because the index holds
    English word keys.
    """
    try:
        with path.open("rb") as probe:
            head = probe.read(3)
    except OSError as exc:
        raise BuildError(f"{label}: {exc.strerror or exc}") from exc
    if head == b"BZh":
        try:
            archive = tarfile.open(path, mode="r|bz2")
        except (tarfile.TarError, OSError) as exc:
            raise BuildError(f"{label}: {exc}") from exc
        found = False
        try:
            with archive:
                for member in archive:
                    if not member.isfile() or not member.name.endswith(TATOEBA_MEMBER_SUFFIXES):
                        continue
                    found = True
                    handle = archive.extractfile(member)
                    if handle is None:
                        continue
                    with handle:
                        yield from _iter_tatoeba_lines(
                            handle, f"{label}:{member.name}", skip_bad_lines
                        )
        except tarfile.TarError as exc:
            raise BuildError(f"{label}: {exc}") from exc
        if not found:
            raise BuildError(f"{label}: no sentences.csv or .tsv member")
        return
    try:
        handle = path.open("rb")
    except OSError as exc:
        raise BuildError(f"{label}: {exc.strerror or exc}") from exc
    with handle:
        yield from _iter_tatoeba_lines(handle, label, skip_bad_lines)


def _first_content_byte(path: Path) -> bytes:
    """Return the first non-whitespace byte of a file, decompressing gzip."""
    with open_gzip_or_plain(path) as handle:
        while True:
            chunk = handle.read(1)
            if not chunk:
                return b""
            if not chunk.isspace():
                return chunk


def _oewn_synset_rows(synset: str, record: dict[str, Any]) -> list[tuple[str, int, str]] | None:
    """Return the ``(synset, ordinal, text)`` triples of one synset object."""
    examples = record.get("examples")
    if examples is None:
        examples = record.get("example")
    if examples is None:
        return []
    if not isinstance(examples, list):
        return None
    rows: list[tuple[str, int, str]] = []
    for ordinal, example in enumerate(examples):
        if isinstance(example, str):
            text = example
        elif isinstance(example, dict) and isinstance(example.get("text"), str):
            text = example["text"]
        else:
            continue
        rows.append((synset, ordinal, text))
    return rows


def oewn_example_rows(record: Any) -> list[tuple[str, int, str]] | None:
    """Return ``(synset, ordinal, text)`` triples of one OEWN record, or ``None``.

    A record is either the documented synset object carrying a string ``id`` and
    an optional ``examples`` list, or the form the 2026 export publishes: one
    JSON object keyed by synset id, whose values are those synset objects and
    whose example list is named ``example`` (``examples`` is also accepted). A
    keyed object expands to one record per key, so the same document parses
    identically from a zip member, a whole ``.json`` document and a JSONL line.
    Each example is the WN example object with a ``text`` string; a bare string
    is accepted as the same value. The ordinal is the example's position in the
    record's own list, so several examples of one synset coexist (R-19).
    """
    if not isinstance(record, dict) or not record:
        return None
    synset = record.get("id")
    if isinstance(synset, str) and synset:
        return _oewn_synset_rows(synset, record)
    rows: list[tuple[str, int, str]] = []
    for key, value in record.items():
        if not isinstance(key, str) or not key or not isinstance(value, dict):
            return None
        keyed = _oewn_synset_rows(key, value)
        if keyed is None:
            return None
        rows.extend(keyed)
    return rows


def _is_entry_map_value(value: Any) -> bool:
    """Return whether one entry-map value is a non-empty POS-keyed sense object."""
    if not isinstance(value, dict) or not value:
        return False
    for pos, senses in value.items():
        if not isinstance(pos, str) or not OEWN_ENTRY_POS_PATTERN.fullmatch(pos):
            return False
        if not isinstance(senses, dict) or not isinstance(senses.get("sense"), list):
            return False
    return True


def oewn_document_kind(document: Any) -> str | None:
    """Return the content kind of one parsed OEWN ``.json`` document, or ``None``.

    The kind is decided from the parsed document alone, never from its name or
    path. A ``synset`` document is a non-empty object whose every top-level key
    is a synset id and whose every value is an object. An ``entries`` map is a
    non-empty object whose every value is a non-empty object keyed only by
    part-of-speech tags and carrying a ``sense`` list. A ``frames`` table is a
    non-empty object whose every value is a string. Anything else — including a
    non-object and an empty object — has no recognised kind.
    """
    if not isinstance(document, dict) or not document:
        return None
    if all(
        isinstance(key, str) and SYNSET_ID_PATTERN.fullmatch(key) and isinstance(value, dict)
        for key, value in document.items()
    ):
        return "synset"
    if all(_is_entry_map_value(value) for value in document.values()):
        return "entries"
    if all(isinstance(value, str) for value in document.values()):
        return "frames"
    return None


def oewn_container(filename: str) -> str | None:
    """Return the accepted OEWN container suffix a name names, or ``None``.

    Only the download table's agreement test uses this; the reader itself picks a
    container by content, never by its name.
    """
    for suffix in OEWN_ACCEPTED_CONTAINERS:
        if filename.endswith(suffix):
            return suffix
    return None


def _iter_oewn_zip_members(
    path: Path, label: str, limit: int, document_counts: dict[str, int]
) -> Iterator[tuple[str, int, str] | None]:
    """Yield the examples of each ``.json`` member of a zipped OEWN export.

    Members are read one at a time, sorted by name, so peak memory is one member
    plus its parsed document rather than the whole archive. The bound is applied
    to the member's uncompressed size. Each member is classified by content: a
    synset document is read, a recognised entry map or frame table is counted in
    ``document_counts`` and not read, and a member of no recognised kind — or
    one that does not parse — fails the build naming the member.
    """
    try:
        archive = zipfile.ZipFile(path)
    except (zipfile.BadZipFile, OSError) as exc:
        raise BuildError(f"{label}: {exc}") from exc
    found = False
    try:
        with archive:
            members = sorted(
                (
                    info
                    for info in archive.infolist()
                    if not info.is_dir() and info.filename.endswith(OEWN_ZIP_MEMBER_SUFFIX)
                ),
                key=lambda info: info.filename,
            )
            for info in members:
                found = True
                if info.file_size > limit:
                    raise UsageError(
                        f"{label}:{info.filename}: {info.file_size} bytes exceeds the"
                        f" {limit}-byte limit; pass --allow-large-oewn to accept it"
                    )
                try:
                    with archive.open(info) as handle:
                        document = json.load(handle)
                except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
                    raise BuildError(f"{label}:{info.filename}: {exc}") from exc
                kind = oewn_document_kind(document)
                if kind is None:
                    raise BuildError(f"{label}:{info.filename}: not a recognised OEWN document")
                document_counts[kind] += 1
                if kind != "synset":
                    continue
                rows = oewn_example_rows(document)
                if rows is None:
                    raise BuildError(f"{label}:{info.filename}: malformed synset example list")
                yield from rows
    except zipfile.BadZipFile as exc:
        raise BuildError(f"{label}: {exc}") from exc
    if not found:
        raise BuildError(f"{label}: no .json member")


def _opens_as_a_whole_document(path: Path, first: bytes) -> bool:
    """Return whether the whole input is one JSON value, not a record stream.

    The input is inspected as a document before it is treated as a record stream.
    A first line that is not one complete JSON value (a pretty-printed document,
    which spans lines; or a broken line, which fails later) belongs to a whole
    document. A first line that is exactly one complete JSON value belongs to a
    whole document only when nothing but whitespace follows it; anything after it
    makes the input a stream of one record per line. Reading stops at the first
    further content, so a large stream is never loaded whole.
    """
    if first != b"{":
        return False
    try:
        with open_gzip_or_plain(path) as handle:
            first_line = handle.readline()
            try:
                json.loads(first_line.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                return True
            for rest in handle:
                if rest.strip():
                    return False
            return True
    except OSError as exc:
        raise BuildError(f"{path}: {exc.strerror or exc}") from exc


def iter_oewn_examples(
    path: Path,
    label: str,
    allow_large: bool,
    skip_bad_lines: bool,
    document_counts: dict[str, int],
) -> Iterator[tuple[str, int, str] | None]:
    """Yield the examples of one Open English WordNet export.

    A zip is detected by content and read one ``.json`` member at a time under
    the per-member bound. A ``.jsonl[.gz]`` stream carries one synset record per
    line. A whole ``.json`` document (a JSON array, or an object that is the
    input's entire JSON value, compact or pretty-printed) is loaded only after a
    size check: over 256 MiB it is
    refused as a usage error unless ``allow_large`` raises the bound to 1 GiB
    (R-14). The checked size is the file's bytes as delivered, the same measure
    ``sources.bytes`` records; a zip is bounded per member instead.

    A keyed document is classified by content (``oewn_document_kind``): a synset
    document is read, a recognised entry map or frame table is counted in
    ``document_counts`` and not read, and a document of no recognised kind fails
    the build. A JSONL line stays a record; a malformed one is a bad line under
    R-11.
    """
    try:
        size = path.stat().st_size
    except OSError as exc:
        raise BuildError(f"{label}: {exc.strerror or exc}") from exc
    limit = OEWN_ALLOWED_LIMIT if allow_large else OEWN_JSON_LIMIT
    if zipfile.is_zipfile(path):
        yield from _iter_oewn_zip_members(path, label, limit, document_counts)
        return
    if size > limit:
        raise UsageError(
            f"{label}: {size} bytes exceeds the {limit}-byte limit;"
            " pass --allow-large-oewn to accept it"
        )
    first = _first_content_byte(path)
    if first == b"[" or _opens_as_a_whole_document(path, first):
        try:
            with open_gzip_or_plain(path) as handle:
                document = json.load(handle)
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise BuildError(f"{label}: {exc}") from exc
        if isinstance(document, list):
            for position, record in enumerate(document, 1):
                rows = oewn_example_rows(record)
                if rows is None:
                    raise BuildError(f"{label}: record {position} is not a synset object")
                yield from rows
            return
        kind = oewn_document_kind(document)
        if kind is None:
            # The documented record shape (``{"id": …, "examples": […]}``) is a
            # record, not a document class: a file holding exactly one such
            # record parses as one JSON value, so it reaches this branch and is
            # read as a record. Any other object has no recognised kind.
            if (
                isinstance(document, dict)
                and isinstance(document.get("id"), str)
                and document["id"]
            ):
                rows = oewn_example_rows(document)
                if rows is None:
                    raise BuildError(f"{label}: malformed synset example list")
                yield from rows
                return
            raise BuildError(f"{label}: not a recognised OEWN document")
        document_counts[kind] += 1
        if kind != "synset":
            return
        rows = oewn_example_rows(document)
        if rows is None:
            raise BuildError(f"{label}: malformed synset example list")
        yield from rows
        return
    try:
        handle = open_gzip_or_plain(path)
    except OSError as exc:
        raise BuildError(f"{label}: {exc.strerror or exc}") from exc
    with handle:
        for lineno, raw in enumerate(handle, 1):
            reason: str | None = None
            rows: list[tuple[str, int, str]] | None = None
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError as exc:
                reason = f"not UTF-8 ({exc.reason})"
            else:
                try:
                    record = json.loads(text)
                except json.JSONDecodeError as exc:
                    reason = f"not JSON ({exc.msg})"
                else:
                    rows = oewn_example_rows(record)
                    if rows is None:
                        reason = "not a synset object"
            if reason is not None:
                if not skip_bad_lines:
                    raise BuildError(f"{label}:{lineno}: {reason}")
                yield None
                continue
            yield from rows or []


def supplement_identity(path_text: str) -> tuple[str, int]:
    """Return the SHA-256 and byte length of one supplied supplement file."""
    path = Path(path_text)
    if not path.is_file():
        raise BuildError(f"{path_text}: not a regular file")
    try:
        return sha256_file(path), path.stat().st_size
    except OSError as exc:
        raise BuildError(f"{path_text}: {exc.strerror or exc}") from exc


def ingest_tatoeba(
    connection: sqlite3.Connection,
    words: WordIndex,
    args: argparse.Namespace,
    denylist: frozenset[str],
) -> int:
    """Stream one Tatoeba export into ``examples`` and return skipped lines."""
    writer = ExampleWriter(connection, args.batch)
    skipped = 0
    for item in iter_tatoeba_sentences(Path(args.tatoeba), args.tatoeba, args.skip_bad_lines):
        if item is None:
            skipped += 1
            continue
        _, sentence_id, text = item
        tokens = sentence_tokens(text, denylist, args.min_example_words, args.max_example_words)
        if tokens is None:
            continue
        for token in tokens:
            if token in words:
                writer.add(token, "tatoeba", sentence_id, text, TATOEBA_LICENSE)
    writer.flush()
    return skipped


def ingest_oewn(
    connection: sqlite3.Connection,
    words: WordIndex,
    args: argparse.Namespace,
    denylist: frozenset[str],
    document_counts: dict[str, int],
) -> int:
    """Stream one OEWN export into ``examples`` and return skipped lines."""
    writer = ExampleWriter(connection, args.batch)
    skipped = 0
    for item in iter_oewn_examples(
        Path(args.oewn),
        args.oewn,
        args.allow_large_oewn,
        args.skip_bad_lines,
        document_counts,
    ):
        if item is None:
            skipped += 1
            continue
        synset, ordinal, text = item
        tokens = sentence_tokens(text, denylist, args.min_example_words, args.max_example_words)
        if tokens is None:
            continue
        external_id = f"{synset}:{ordinal}"
        for token in tokens:
            if token in words:
                writer.add(token, "oewn", external_id, text, OEWN_LICENSE)
    writer.flush()
    return skipped


def read_lock_pid(path: Path) -> str:
    """Return the pid the lock file names, or ``unknown`` when it names none."""
    try:
        text = path.read_text(encoding="utf-8").strip()
    except OSError:
        return "unknown"
    return text or "unknown"


def acquire_lock(path: Path) -> int:
    """Take an exclusive non-blocking lock and record this pid in the file."""
    descriptor = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError as exc:
        holder = read_lock_pid(path)
        os.close(descriptor)
        raise BuildError(f"{path} is held by pid {holder}") from exc
    os.ftruncate(descriptor, 0)
    os.write(descriptor, f"{os.getpid()}\n".encode("ascii"))
    return descriptor


def preflight(directory: Path, input_bytes: int) -> None:
    """Check free space before the partial exists and report both numbers."""
    required = 2 * input_bytes + 256 * MIB
    free = shutil.disk_usage(directory).free
    emit(f"preflight free_bytes={free} required_bytes={required}")
    if free < required:
        raise BuildError(f"{directory}: {free} bytes free, {required} required")


def create_partial(out: Path) -> Path:
    """Create this build's own partial database path beside ``--out``."""
    descriptor, name = tempfile.mkstemp(dir=out.parent, prefix=f".{out.name}.", suffix=".partial")
    os.close(descriptor)
    return Path(name)


def discard_partial(partial: Path) -> None:
    """Delete this build's own partial database and its journal, and nothing else."""
    for suffix in ("", "-journal", "-wal", "-shm"):
        try:
            partial.with_name(partial.name + suffix).unlink()
        except OSError:
            continue


def peak_rss_mib() -> int:
    """Return the process's peak resident set size in MiB."""
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return peak // (MIB if sys.platform == "darwin" else 1024)


def run_build(args: argparse.Namespace) -> None:
    """Build the index described by the parsed arguments and print its summary."""
    input_label = args.input
    input_path = Path(input_label)
    out_label = args.out
    out = Path(out_label)
    started = time.monotonic()

    if not input_path.is_file():
        raise BuildError(f"{input_label}: not a regular file")
    try:
        input_bytes = input_path.stat().st_size
        input_digest = sha256_file(input_path)
    except OSError as exc:
        raise BuildError(f"{input_label}: {exc.strerror or exc}") from exc

    word_filter, filter_digest = load_word_filter(args.words)
    denylist, denylist_digest = load_denylist(args.exclude_words)
    tatoeba_identity = supplement_identity(args.tatoeba) if args.tatoeba is not None else None
    oewn_identity = supplement_identity(args.oewn) if args.oewn is not None else None
    edition_label = EDITION_LABELS[args.edition]
    if not out.parent.is_dir():
        raise BuildError(f"{out_label}: directory does not exist")

    lock_path = out.with_name(out.name + ".lock")
    lock_descriptor = acquire_lock(lock_path)
    partial: Path | None = None
    connection: sqlite3.Connection | None = None
    try:
        preflight(out.parent, input_bytes)
        partial = create_partial(out)
        try:
            connection = sqlite3.connect(partial, isolation_level=None)
            create_schema(connection)
            counts = stream_pass(
                connection, args, input_path, input_label, edition_label, word_filter
            )
            word_index = WordIndex(connection)
            document_counts = {"synset": 0, "entries": 0, "frames": 0}
            try:
                if args.tatoeba is not None:
                    counts["skipped_lines"] += ingest_tatoeba(
                        connection, word_index, args, denylist
                    )
                if args.oewn is not None:
                    counts["skipped_lines"] += ingest_oewn(
                        connection, word_index, args, denylist, document_counts
                    )
            finally:
                word_index.close()
            params_json = build_params(
                args, edition_label, filter_digest, denylist_digest, counts["skipped_lines"]
            )
            source_rows = [
                (
                    "kaikki",
                    edition_label,
                    args.dump_date,
                    KAIKKI_LICENSE,
                    KAIKKI_ATTRIBUTION,
                    input_label,
                    input_digest,
                    input_bytes,
                    args.words,
                    params_json,
                )
            ]
            if tatoeba_identity is not None:
                source_rows.append(
                    (
                        "tatoeba",
                        None,
                        args.tatoeba_version,
                        TATOEBA_LICENSE,
                        TATOEBA_ATTRIBUTION,
                        args.tatoeba,
                        tatoeba_identity[0],
                        tatoeba_identity[1],
                        None,
                        params_json,
                    )
                )
            if oewn_identity is not None:
                source_rows.append(
                    (
                        "oewn",
                        None,
                        args.oewn_version,
                        OEWN_LICENSE,
                        OEWN_ATTRIBUTION,
                        args.oewn,
                        oewn_identity[0],
                        oewn_identity[1],
                        None,
                        params_json,
                    )
                )
            connection.executemany(
                "INSERT INTO sources (source, edition, version, license, attribution,"
                " origin, sha256, bytes, filter, params_json)"
                " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                source_rows,
            )
            examples = {
                source: connection.execute(
                    "SELECT COUNT(*) FROM examples WHERE source = ?", (source,)
                ).fetchone()[0]
                for source in ("tatoeba", "oewn")
            }
            connection.close()
            connection = None
        except sqlite3.Error as exc:
            raise BuildError(f"{out_label}: {exc}") from exc
        os.replace(partial, out)
        partial = None
        emit(
            f"senses={counts['senses']} skipped_no_gloss={counts['skipped_no_gloss']}"
            f" examples[tatoeba]={examples['tatoeba']} examples[oewn]={examples['oewn']}"
            f" oewn_documents[synset]={document_counts['synset']}"
            f" oewn_documents[entries]={document_counts['entries']}"
            f" oewn_documents[frames]={document_counts['frames']}"
            f" skipped_lines={counts['skipped_lines']}"
            f" elapsed={time.monotonic() - started:.1f}s peak_rss={peak_rss_mib()}MiB"
            f" index_bytes={out.stat().st_size} sha256={sha256_file(out)}"
        )
    finally:
        if connection is not None:
            connection.close()
        if partial is not None:
            discard_partial(partial)
        os.close(lock_descriptor)


def download(source: str, destination: Path, force: bool) -> dict[str, Any]:
    """Fetch one recorded source archive and return its identity record.

    The table entry's licence is checked first, then the destination, so a
    refusal reaches no network and writes nothing. The body streams into a
    temporary file beside the destination and is published with
    ``os.replace``; a failure leaves the destination untouched and removes the
    partial. Identity is recorded, not verified: no upstream digest is
    published for these archives in v0.2.0.
    """
    import urllib.error
    import urllib.parse
    import urllib.request

    entry = DOWNLOAD_SOURCES[source]
    url = str(entry["url"])
    if entry["license"] is None:
        raise BuildError(
            f"download {source}: licence is unrecorded (license: null); refusing to fetch {url}"
        )
    target = destination / str(entry["filename"])
    if target.exists() and not force:
        digest = sha256_file(target)
        raise BuildError(
            f"download {source}: {target} already exists (sha256 {digest});"
            " pass --force to replace it"
        )
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme != "https" or not parsed.netloc:
        raise BuildError(f"download {source}: recorded URL is not https: {url}")
    host = parsed.netloc

    class HostPinnedRedirect(urllib.request.HTTPRedirectHandler):
        """Follow a redirect only within the recorded host and scheme."""

        def redirect_request(self, request, file_pointer, code, message, headers, new_url):
            redirect = urllib.parse.urlsplit(new_url)
            if redirect.scheme != "https" or redirect.netloc != host:
                raise BuildError(f"download {source}: refusing a redirect off {host} to {new_url}")
            return super().redirect_request(request, file_pointer, code, message, headers, new_url)

    try:
        destination.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise BuildError(f"download {source}: {destination}: {exc.strerror or exc}") from exc
    request = urllib.request.Request(url, headers={"User-Agent": DOWNLOAD_USER_AGENT})
    opener = urllib.request.build_opener(HostPinnedRedirect)
    ceiling = int(entry["max_bytes"])
    digest = hashlib.sha256()
    total = 0
    deadline = time.monotonic() + DOWNLOAD_TIMEOUT_SECONDS
    descriptor, partial_name = tempfile.mkstemp(
        dir=destination, prefix=f"{target.name}.", suffix=".partial"
    )
    partial = Path(partial_name)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            try:
                with opener.open(request, timeout=DOWNLOAD_TIMEOUT_SECONDS) as response:
                    final = urllib.parse.urlsplit(response.geturl())
                    if final.scheme != "https" or final.netloc != host:
                        raise BuildError(
                            f"download {source}: response came from {final.netloc}, not {host}"
                        )
                    declared = response.headers.get("Content-Length")
                    if declared is not None and declared.isdigit() and int(declared) > ceiling:
                        raise BuildError(
                            f"download {source}: {declared} bytes exceeds the"
                            f" {ceiling}-byte ceiling"
                        )
                    while True:
                        if time.monotonic() > deadline:
                            raise BuildError(
                                f"download {source}: exceeded the"
                                f" {DOWNLOAD_TIMEOUT_SECONDS}s transfer deadline"
                            )
                        chunk = response.read(DOWNLOAD_CHUNK_BYTES)
                        if not chunk:
                            break
                        total += len(chunk)
                        if total > ceiling:
                            raise BuildError(
                                f"download {source}: body exceeds the {ceiling}-byte ceiling"
                            )
                        digest.update(chunk)
                        handle.write(chunk)
            except urllib.error.HTTPError as exc:
                raise BuildError(f"download {source}: HTTP {exc.code} from {url}") from exc
            except urllib.error.URLError as exc:
                raise BuildError(f"download {source}: {exc.reason}") from exc
            except TimeoutError as exc:
                raise BuildError(
                    f"download {source}: timed out after {DOWNLOAD_TIMEOUT_SECONDS}s"
                ) from exc
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(partial, target)
    except BuildError:
        partial.unlink(missing_ok=True)
        raise
    except OSError as exc:
        partial.unlink(missing_ok=True)
        raise BuildError(f"download {source}: {exc.strerror or exc}") from exc
    return {
        "source": source,
        "url": url,
        "path": str(target),
        "bytes": total,
        "sha256": digest.hexdigest(),
    }


def run_download(args: argparse.Namespace, parser: argparse.ArgumentParser) -> int:
    """Fetch the one named source and print its identity as one JSON line."""
    build_only = (
        args.input,
        args.edition,
        args.out,
        args.dump_date,
        args.words,
        args.tatoeba,
        args.oewn,
        args.exclude_words,
    )
    if (
        any(value is not None for value in build_only)
        or args.allow_large_oewn
        or args.skip_bad_lines
    ):
        parser.error("--download cannot be combined with build flags")
    destination = Path(args.download_to or ".cache/downloads")
    try:
        document = download(args.download, destination, args.force)
    except BuildError as exc:
        emit(str(exc))
        return 1
    sys.stdout.write(json.dumps(document, sort_keys=True) + "\n")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    """Build one index, or fetch one archive, and return the exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.download is not None:
        return run_download(args, parser)
    validate_build_arguments(args, parser)
    args.dump_date = resolve_dump_date(args.dump_date, parser)
    validate_supplement_labels(args, parser)
    try:
        run_build(args)
    except BuildError as exc:
        emit(str(exc))
        return 1
    except UsageError as exc:
        emit(str(exc))
        return 2
    except OSError as exc:
        emit(f"{args.out}: {exc.strerror or exc}")
        return 1
    except sqlite3.Error as exc:
        emit(f"{args.out}: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
