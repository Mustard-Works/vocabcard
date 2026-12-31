"""Build the VocabCard lexical index from a kaikki.org Wiktextract JSONL dump.

Usage::

    python3 index_kaikki.py --input <dump.jsonl[.gz|.bz2]> --edition <simple|full>
        --dump-date <YYYY-MM-DD> --out <index.sqlite> [--words <wordlist.txt>]
        [--min-example-words 4] [--max-example-words 15] [--batch 5000]
        [--skip-bad-lines] [--progress-every 1000000]

One streamed pass over the input yields one ``senses`` row per gloss-bearing
sense and one ``words`` row per single-token lookup key. The index is built in
a unique partial file beside ``--out``, committed in batches, and published
with ``os.replace`` while an exclusive lock is held. Compression is sniffed
from the first bytes, never from the suffix. Exit codes: 0 built, 1 an input,
parse, lock or database failure, 2 a usage error.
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
import tempfile
import time
from collections.abc import Iterator, Sequence
from pathlib import Path
from typing import Any, BinaryIO

# The person's answer (queue row qitem-20261231070722-e98b036d505d83f7,
# ``kaikki-licence: "a"``): the extract is machine-read Wiktionary text, so it
# carries Wiktionary's licence by provenance. This is the one asserted licence
# constant; nothing here infers a licence from a name, a path or a suffix.
KAIKKI_LICENSE = "CC-BY-SA-4.0"
KAIKKI_ATTRIBUTION = "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org"

EDITION_LABELS = {"simple": "simple-enwiktionary", "full": "enwiktionary"}
INDEX_USER_VERSION = 1
MIB = 1024 * 1024
MIN_DUMP_DATE = datetime.date(2000, 1, 1)
DATE_PATTERN = re.compile(r"\d{4}-\d{2}-\d{2}")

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
    parser.add_argument("--input", required=True, help="dump path; compression is sniffed")
    parser.add_argument(
        "--edition",
        required=True,
        choices=sorted(EDITION_LABELS),
        help="simple (simple-enwiktionary) or full (enwiktionary)",
    )
    parser.add_argument("--dump-date", required=True, help="the dump's date, YYYY-MM-DD")
    parser.add_argument("--out", required=True, help="index database to publish")
    parser.add_argument("--words", help="word list; keep only senses whose key is listed")
    parser.add_argument("--min-example-words", type=int, default=4, help="example lower bound")
    parser.add_argument("--max-example-words", type=int, default=15, help="example upper bound")
    parser.add_argument("--batch", type=positive_int, default=5000, help="rows per transaction")
    parser.add_argument(
        "--skip-bad-lines", action="store_true", help="count unparsable lines instead of failing"
    )
    parser.add_argument(
        "--progress-every", type=int, default=1_000_000, help="progress line every N lines"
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
    skipped_lines: int,
) -> str:
    """Return the canonical JSON of the resolved build parameters."""
    params = {
        "batch": args.batch,
        "edition": edition_label,
        "filter_sha256": filter_digest,
        "max_example_words": args.max_example_words,
        "min_example_words": args.min_example_words,
        "skip_bad_lines": bool(args.skip_bad_lines),
        "skipped_lines": skipped_lines,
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
            params_json = build_params(args, edition_label, filter_digest, counts["skipped_lines"])
            connection.execute(
                "INSERT INTO sources (source, edition, version, license, attribution,"
                " origin, sha256, bytes, filter, params_json)"
                " VALUES ('kaikki', ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    edition_label,
                    args.dump_date,
                    KAIKKI_LICENSE,
                    KAIKKI_ATTRIBUTION,
                    input_label,
                    input_digest,
                    input_bytes,
                    args.words,
                    params_json,
                ),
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


def main(argv: Sequence[str] | None = None) -> int:
    """Build one index and return the process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)
    args.dump_date = resolve_dump_date(args.dump_date, parser)
    try:
        run_build(args)
    except BuildError as exc:
        emit(str(exc))
        return 1
    except OSError as exc:
        emit(f"{args.out}: {exc.strerror or exc}")
        return 1
    except sqlite3.Error as exc:
        emit(f"{args.out}: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
