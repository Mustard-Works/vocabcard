"""Contract tests for the kaikki index builder and the index it publishes.

Every case writes its own dump in ``tmp_path`` and runs the builder as a
process, asserting exit codes, stream contents and the published SQLite rows.
Case numbers are mission SPEC 5.8's. The fetch-side halves of cases 6, 9 and 15
need ``fetch_word.py`` and arrive with slice ``OPR.0.2.0.5``. Cases 11, 12 and
14 and the supplement identity rows arrive with slice ``OPR.0.2.0.3``; their
fixtures are synthetic because no real Tatoeba or OEWN archive is on this
machine, so the real archives' key layout is owed to the proof.
"""

from __future__ import annotations

import ast
import bz2
import datetime
import fcntl
import gzip
import hashlib
import importlib.util
import io
import json
import os
import sqlite3
import subprocess
import sys
import tarfile
from pathlib import Path
from types import ModuleType
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
BUILDER = ROOT / "plugins" / "vocabcard" / "skills" / "vocab-core" / "scripts" / "index_kaikki.py"
FETCH_WORD = ROOT / "plugins" / "vocabcard" / "skills" / "vocab-core" / "scripts" / "fetch_word.py"
NETWORK_MODULES = ("socket", "http", "requests", "urllib", "ssl", "asyncio", "ftplib", "smtplib")
DUMP_DATE = "2026-12-01"
SUMMARY_FIELDS = (
    "senses=",
    "skipped_no_gloss=",
    "examples[tatoeba]=",
    "examples[oewn]=",
    "skipped_lines=",
    "elapsed=",
    "peak_rss=",
    "index_bytes=",
    "sha256=",
)


def entry(word: str, pos: str, senses: list[dict[str, Any]], **extra: Any) -> str:
    """Return one dump entry as JSON text."""
    document: dict[str, Any] = {"word": word, "pos": pos, "senses": senses}
    document.update(extra)
    return json.dumps(document)


def sense(gloss: str, **extra: Any) -> dict[str, Any]:
    """Return one sense carrying a single gloss."""
    document: dict[str, Any] = {"glosses": [gloss]}
    document.update(extra)
    return document


def write_dump(path: Path, lines: list[str]) -> Path:
    """Write one JSONL dump whose lines are already serialised."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def run_builder(
    source: Path,
    out: Path,
    *extra: str,
    dump_date: str | None = DUMP_DATE,
    edition: str | None = "simple",
) -> subprocess.CompletedProcess[str]:
    """Run the builder as a process and return the completed process."""
    command = [sys.executable, str(BUILDER), "--input", str(source), "--out", str(out)]
    if dump_date is not None:
        command += ["--dump-date", dump_date]
    if edition is not None:
        command += ["--edition", edition]
    command += list(extra)
    return subprocess.run(command, capture_output=True, text=True, check=False)


def query(db: Path, sql: str, params: tuple[Any, ...] = ()) -> list[tuple[Any, ...]]:
    """Run one read-only query against a built index."""
    connection = sqlite3.connect(db)
    try:
        return connection.execute(sql, params).fetchall()
    finally:
        connection.close()


def table_rows(db: Path, table: str, order: str) -> list[dict[str, Any]]:
    """Return every row of one table as dicts in a fixed order."""
    connection = sqlite3.connect(db)
    try:
        cursor = connection.execute(f"SELECT * FROM {table} ORDER BY {order}")
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()


def partial_files(directory: Path) -> list[str]:
    """Return the names of any partial database left in a directory."""
    return sorted(item.name for item in directory.iterdir() if item.name.endswith(".partial"))


def write_tatoeba(path: Path, lines: list[tuple[str, str, str]]) -> Path:
    """Write one tab-separated Tatoeba sentence file."""
    path.write_text(
        "".join(f"{sentence_id}\t{language}\t{text}\n" for sentence_id, language, text in lines),
        encoding="utf-8",
    )
    return path


def write_tatoeba_archive(path: Path, lines: list[tuple[str, str, str]]) -> Path:
    """Write a bzip2 tar holding one ``sentences.csv`` member, as Tatoeba ships it."""
    payload = "".join(
        f"{sentence_id}\t{language}\t{text}\n" for sentence_id, language, text in lines
    ).encode("utf-8")
    with tarfile.open(path, "w:bz2") as archive:
        info = tarfile.TarInfo("sentences_CC0/sentences.csv")
        info.size = len(payload)
        archive.addfile(info, io.BytesIO(payload))
    return path


def write_oewn_jsonl(path: Path, records: list[dict[str, Any]]) -> Path:
    """Write one synset record per line, as the OEWN JSONL export does."""
    path.write_text("".join(json.dumps(record) + "\n" for record in records), encoding="utf-8")
    return path


def oewn_example_rows(db: Path) -> list[tuple[Any, ...]]:
    """Return every OEWN example row in insertion order."""
    return query(
        db,
        "SELECT word, external_id, text FROM examples WHERE source = 'oewn' ORDER BY id",
    )


def test_build_case_01_three_entries_index_casefolded_keys_in_order(tmp_path: Path) -> None:
    """Case 1: rows, casefolded keys, display spelling and arrays preserved in order."""
    source = write_dump(
        tmp_path / "dump.jsonl",
        [
            entry(
                "Plant",
                "noun",
                [
                    sense(
                        "A living organism.",
                        tags=["count"],
                        examples=[{"text": "The plant needs water."}],
                    ),
                    sense("A factory."),
                ],
            ),
            entry("Water", "noun", [sense("A clear liquid.")]),
            entry("Run", "verb", [sense("To move quickly.")]),
        ],
    )
    out = tmp_path / "index.sqlite"

    result = run_builder(source, out)

    assert result.returncode == 0, result.stderr
    rows = query(
        out,
        "SELECT word, word_display, pos, sense_index, glosses_json, tags_json,"
        " examples_json, dump_date FROM senses ORDER BY word, sense_index",
    )
    assert rows[0] == (
        "plant",
        "Plant",
        "noun",
        0,
        '["A living organism."]',
        '["count"]',
        '[{"text": "The plant needs water."}]',
        DUMP_DATE,
    )
    assert rows[1] == ("plant", "Plant", "noun", 1, '["A factory."]', "[]", "[]", DUMP_DATE)
    assert [row[0] for row in rows] == ["plant", "plant", "run", "water"]
    assert query(out, "SELECT key FROM words ORDER BY key") == [("plant",), ("run",), ("water",)]

    sources = query(
        out,
        "SELECT source, edition, version, license, attribution, origin, sha256, bytes, filter"
        " FROM sources",
    )
    assert sources == [
        (
            "kaikki",
            "simple-enwiktionary",
            DUMP_DATE,
            "CC-BY-SA-4.0",
            "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org",
            str(source),
            hashlib.sha256(source.read_bytes()).hexdigest(),
            source.stat().st_size,
            None,
        )
    ]


def test_build_case_02_sniffed_compression_ignores_the_suffix(tmp_path: Path) -> None:
    """Case 2: gzip and bzip2 payloads under a ``.jsonl`` suffix build the same index."""
    payload = (
        entry("Plant", "noun", [sense("A living organism.")])
        + "\n"
        + entry("Water", "noun", [sense("A clear liquid.")])
        + "\n"
    ).encode("utf-8")
    plain = tmp_path / "plain.jsonl"
    plain.write_bytes(payload)
    zipped = tmp_path / "zipped.jsonl"
    zipped.write_bytes(gzip.compress(payload))
    bzipped = tmp_path / "bzipped.jsonl"
    bzipped.write_bytes(bz2.compress(payload))

    outputs = []
    for name, source in (("plain", plain), ("gzip", zipped), ("bzip2", bzipped)):
        out = tmp_path / f"{name}.sqlite"
        result = run_builder(source, out)
        assert result.returncode == 0, result.stderr
        outputs.append(out)

    built = [table_rows(out, "senses", "id") for out in outputs]
    assert built[0] == built[1] == built[2]
    assert len(built[0]) == 2


def test_build_case_03_malformed_line_fails_and_publishes_nothing(tmp_path: Path) -> None:
    """Case 3: a malformed line 2 of 3 exits 1, names file and line, and writes no index."""
    source = write_dump(
        tmp_path / "dump.jsonl",
        [
            entry("Plant", "noun", [sense("A living organism.")]),
            "{not json",
            entry("Water", "noun", [sense("A clear liquid.")]),
        ],
    )
    out = tmp_path / "index.sqlite"

    result = run_builder(source, out)

    assert result.returncode == 1
    assert f"index_kaikki.py: {source}:2: not JSON" in result.stderr
    assert not out.exists()
    assert partial_files(tmp_path) == []


def test_build_case_04_failed_build_leaves_the_previous_index_byte_identical(
    tmp_path: Path,
) -> None:
    """Case 4: a failed rebuild leaves the published index and no partial behind."""
    source = write_dump(
        tmp_path / "dump.jsonl",
        [entry("Plant", "noun", [sense("A living organism.")])],
    )
    out = tmp_path / "index.sqlite"
    assert run_builder(source, out).returncode == 0
    before = hashlib.sha256(out.read_bytes()).hexdigest()

    write_dump(
        tmp_path / "dump.jsonl",
        [
            entry("Water", "noun", [sense("A clear liquid.")]),
            '{"word": "broken"',
        ],
    )
    result = run_builder(source, out)

    assert result.returncode == 1
    assert hashlib.sha256(out.read_bytes()).hexdigest() == before
    assert partial_files(tmp_path) == []


def test_build_case_05_two_builds_agree_except_origin(tmp_path: Path) -> None:
    """Case 5: the same bytes at two path spellings produce equal tables apart from origin."""
    lines = [
        entry("Plant", "noun", [sense("A living organism."), sense("A factory.")]),
        entry("Water", "noun", [sense("A clear liquid.")]),
        entry("kick the bucket", "phrase", [sense("To die.")]),
    ]
    first_source = write_dump(tmp_path / "first" / "dump.jsonl", lines)
    second_source = write_dump(tmp_path / "second" / "dump.jsonl", lines)
    first = tmp_path / "first.sqlite"
    second = tmp_path / "second.sqlite"
    assert run_builder(first_source, first).returncode == 0
    assert run_builder(second_source, second).returncode == 0

    assert table_rows(first, "senses", "id") == table_rows(second, "senses", "id")
    assert table_rows(first, "words", "key") == table_rows(second, "words", "key")
    assert table_rows(first, "examples", "id") == table_rows(second, "examples", "id")

    first_sources = table_rows(first, "sources", "source")
    second_sources = table_rows(second, "sources", "source")
    assert first_sources[0]["origin"] == str(first_source)
    assert second_sources[0]["origin"] == str(second_source)
    for row in (*first_sources, *second_sources):
        row.pop("origin")
    assert first_sources == second_sources


def test_build_case_06_no_etymology_numbers_get_minus_one_and_unique_ordinals(
    tmp_path: Path,
) -> None:
    """Case 6: two entries sharing word and pos keep both senses under distinct keys."""
    source = write_dump(
        tmp_path / "dump.jsonl",
        [
            entry("bank", "noun", [sense("A river bank.")]),
            entry("bank", "noun", [sense("A financial bank."), sense("A tilt.")]),
        ],
    )
    out = tmp_path / "index.sqlite"

    result = run_builder(source, out)

    assert result.returncode == 0, result.stderr
    rows = query(
        out,
        "SELECT etymology_number, sense_index FROM senses ORDER BY sense_index",
    )
    assert rows == [(-1, 0), (-1, 1), (-1, 2)]


def test_build_case_07_word_filter_keeps_listed_keys_only(tmp_path: Path) -> None:
    """Case 7: ``--words`` filters senses, sets ``sources.filter`` and records the digest."""
    source = write_dump(
        tmp_path / "dump.jsonl",
        [
            entry("Plant", "noun", [sense("A living organism.")]),
            entry("Water", "noun", [sense("A clear liquid.")]),
            entry("Run", "verb", [sense("To move quickly.")]),
        ],
    )
    words = tmp_path / "words.txt"
    words.write_text("Plant\nrun\n", encoding="utf-8")
    out = tmp_path / "index.sqlite"

    result = run_builder(source, out, "--words", str(words))

    assert result.returncode == 0, result.stderr
    assert query(out, "SELECT DISTINCT word FROM senses ORDER BY word") == [
        ("plant",),
        ("run",),
    ]
    assert query(out, "SELECT key FROM words ORDER BY key") == [("plant",), ("run",)]
    stored_filter = query(out, "SELECT filter FROM sources")[0][0]
    assert stored_filter == str(words)
    params = json.loads(query(out, "SELECT params_json FROM sources")[0][0])
    assert params["filter_sha256"] == hashlib.sha256(words.read_bytes()).hexdigest()


def test_build_case_08_dump_date_must_be_a_real_recent_date(tmp_path: Path) -> None:
    """Case 8: a missing, malformed, impossible or out-of-range date exits 2."""
    source = write_dump(
        tmp_path / "dump.jsonl",
        [entry("Plant", "noun", [sense("A living organism.")])],
    )
    tomorrow = (
        datetime.datetime.now(datetime.timezone.utc).date() + datetime.timedelta(days=1)
    ).isoformat()

    out = tmp_path / "missing.sqlite"
    assert run_builder(source, out, dump_date=None).returncode == 2
    assert not out.exists()
    for bad_date in ("01-12-2026", "2026-02-30", "1999-12-31", tomorrow):
        out = tmp_path / f"{bad_date}.sqlite"
        result = run_builder(source, out, dump_date=bad_date)
        assert result.returncode == 2, bad_date
        assert "error:" in result.stderr
        assert not out.exists()

    out = tmp_path / "valid.sqlite"
    assert run_builder(source, out, dump_date="2020-06-15").returncode == 0
    assert query(out, "SELECT version FROM sources") == [("2020-06-15",)]


def test_build_case_09_glossless_senses_are_counted_and_not_indexed(tmp_path: Path) -> None:
    """Case 9: a sense without a gloss is not indexed and is counted in the summary."""
    source = write_dump(
        tmp_path / "dump.jsonl",
        [
            entry(
                "empty",
                "noun",
                [{"glosses": []}, {"glosses": [""]}],
            ),
            entry("Plant", "noun", [sense("A living organism.")]),
        ],
    )
    out = tmp_path / "index.sqlite"

    result = run_builder(source, out)

    assert result.returncode == 0, result.stderr
    assert "skipped_no_gloss=2" in result.stderr
    assert "senses=1" in result.stderr
    assert query(out, "SELECT DISTINCT word FROM senses") == [("plant",)]
    assert query(out, "SELECT key FROM words") == [("plant",)]


def test_build_case_10_second_builder_while_the_lock_is_held(tmp_path: Path) -> None:
    """Case 10: a held lock makes the second builder exit 1, naming lock and pid."""
    source = write_dump(
        tmp_path / "dump.jsonl",
        [entry("Plant", "noun", [sense("A living organism.")])],
    )
    out = tmp_path / "index.sqlite"
    assert run_builder(source, out).returncode == 0
    before = hashlib.sha256(out.read_bytes()).hexdigest()

    write_dump(
        tmp_path / "dump.jsonl",
        [entry("Water", "noun", [sense("A clear liquid.")])],
    )
    lock = tmp_path / "index.sqlite.lock"
    lock.write_text(f"{os.getpid()}\n", encoding="utf-8")
    descriptor = os.open(lock, os.O_RDWR)
    fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
    try:
        result = run_builder(source, out)
    finally:
        os.close(descriptor)

    assert result.returncode == 1
    assert str(lock) in result.stderr
    assert f"held by pid {os.getpid()}" in result.stderr
    assert hashlib.sha256(out.read_bytes()).hexdigest() == before
    assert partial_files(tmp_path) == []


def test_build_case_13_skip_bad_lines_counts_and_records_the_line(tmp_path: Path) -> None:
    """Case 13: ``--skip-bad-lines`` succeeds, counts and records the malformed line."""
    source = write_dump(
        tmp_path / "dump.jsonl",
        [
            entry("Plant", "noun", [sense("A living organism.")]),
            '{"word": "broken"',
            entry("Water", "noun", [sense("A clear liquid.")]),
        ],
    )
    strict = tmp_path / "strict.sqlite"
    assert run_builder(source, strict).returncode == 1
    assert not strict.exists()

    out = tmp_path / "index.sqlite"
    result = run_builder(source, out, "--skip-bad-lines")

    assert result.returncode == 0, result.stderr
    assert "skipped_lines=1" in result.stderr
    assert "senses=2" in result.stderr
    params = json.loads(query(out, "SELECT params_json FROM sources")[0][0])
    assert params["skipped_lines"] == 1
    assert params["skip_bad_lines"] is True


def test_build_case_15_bounds_are_recorded_in_canonical_params(tmp_path: Path) -> None:
    """Case 15: builds differing only in ``--min-example-words`` carry different params."""
    source = write_dump(
        tmp_path / "dump.jsonl",
        [entry("Plant", "noun", [sense("A living organism.")])],
    )
    first = tmp_path / "default.sqlite"
    second = tmp_path / "narrow.sqlite"
    assert run_builder(source, first).returncode == 0
    assert run_builder(source, second, "--min-example-words", "7").returncode == 0

    first_params = json.loads(query(first, "SELECT params_json FROM sources")[0][0])
    second_params = json.loads(query(second, "SELECT params_json FROM sources")[0][0])
    assert first_params != second_params
    assert first_params["min_example_words"] == 4
    assert second_params["min_example_words"] == 7
    # The example rows this bound selects need the supplement readers of slice
    # OPR.0.2.0.3; until then both tables are legitimately empty.
    assert table_rows(first, "examples", "id") == table_rows(second, "examples", "id") == []


def test_build_publishes_user_version_one_and_a_delete_journal(tmp_path: Path) -> None:
    """The published index declares schema version 1 and the DELETE journal."""
    source = write_dump(
        tmp_path / "dump.jsonl",
        [entry("Plant", "noun", [sense("A living organism.")])],
    )
    out = tmp_path / "index.sqlite"
    assert run_builder(source, out).returncode == 0

    assert query(out, "PRAGMA user_version") == [(1,)]
    assert query(out, "PRAGMA journal_mode")[0][0].lower() == "delete"


def test_build_summary_line_names_every_field(tmp_path: Path) -> None:
    """The one summary line carries every field the contract lists."""
    source = write_dump(
        tmp_path / "dump.jsonl",
        [entry("Plant", "noun", [sense("A living organism.")])],
    )
    out = tmp_path / "index.sqlite"

    result = run_builder(source, out)

    assert result.returncode == 0, result.stderr
    summary = [
        line for line in result.stderr.splitlines() if line.startswith("index_kaikki.py: senses=")
    ]
    assert len(summary) == 1
    for field in SUMMARY_FIELDS:
        assert f"{field}" in summary[0], field
    assert summary[0].rstrip().endswith(hashlib.sha256(out.read_bytes()).hexdigest())


def test_build_skips_hard_redirect_markers_but_fails_on_other_wordless_lines(
    tmp_path: Path,
) -> None:
    """A Wiktextract hard-redirect marker is not an entry; other word-less lines fail."""
    marker = json.dumps({"title": "Main page", "redirect": "Main Page", "pos": "hard-redirect"})
    source = write_dump(
        tmp_path / "dump.jsonl",
        [entry("Plant", "noun", [sense("A living organism.")]), marker],
    )
    out = tmp_path / "index.sqlite"

    result = run_builder(source, out)

    assert result.returncode == 0, result.stderr
    assert query(out, "SELECT DISTINCT word FROM senses") == [("plant",)]
    assert "skipped_lines=0" in result.stderr

    damaged = write_dump(
        tmp_path / "damaged.jsonl",
        [entry("Plant", "noun", [sense("A living organism.")]), json.dumps({"senses": []})],
    )
    damaged_out = tmp_path / "damaged.sqlite"
    failed = run_builder(damaged, damaged_out)

    assert failed.returncode == 1
    assert f"{damaged}:2: no word" in failed.stderr
    assert not damaged_out.exists()


def test_supplement_case_11_exact_token_association(tmp_path: Path) -> None:
    """Case 11: only the exact casefolded token associates, never a stem or a phrase key."""
    source = write_dump(
        tmp_path / "dump.jsonl",
        [
            entry("plant", "noun", [sense("A living organism.")]),
            entry("kick the bucket", "phrase", [sense("To die.")]),
        ],
    )
    tatoeba = write_tatoeba(
        tmp_path / "sentences.tsv",
        [
            ("1", "eng", "Plant trees in the garden."),
            ("2", "eng", "They planted trees yesterday."),
            ("3", "eng", "Plants need light and water."),
        ],
    )
    out = tmp_path / "index.sqlite"

    result = run_builder(
        source, out, "--tatoeba", str(tatoeba), "--tatoeba-version", "tatoeba-2026-01"
    )

    assert result.returncode == 0, result.stderr
    assert query(out, "SELECT word, source, external_id, text FROM examples ORDER BY id") == [
        ("plant", "tatoeba", "1", "Plant trees in the garden.")
    ]
    # ``planted`` and the plural ``plants`` are different tokens; no stemming is
    # allowed, so neither associates with ``plant`` (mission 5.7).
    assert query(out, "SELECT COUNT(*) FROM examples WHERE text LIKE '%planted%'") == [(0,)]
    assert query(out, "SELECT COUNT(*) FROM examples WHERE text LIKE 'Plants%'") == [(0,)]
    # A multi-token phrase is not in ``words``, so it can never receive a sentence.
    assert query(out, "SELECT COUNT(*) FROM words WHERE key = 'kick the bucket'") == [(0,)]
    assert query(out, "SELECT COUNT(*) FROM examples WHERE word = 'kick the bucket'") == [(0,)]
    assert "examples[tatoeba]=1" in result.stderr


def test_supplement_tatoeba_tar_bz2_streams_like_tsv(tmp_path: Path) -> None:
    """The bzip2 tar export is read from its ``sentences.csv`` member."""
    lines = [
        ("1", "eng", "Plant trees in the garden."),
        ("2", "fra", "Plante des arbres."),
    ]
    tsv = write_tatoeba(tmp_path / "sentences.tsv", lines)
    archive = write_tatoeba_archive(tmp_path / "sentences_CC0.tar.bz2", lines)

    tsv_out = tmp_path / "tsv.sqlite"
    archive_out = tmp_path / "archive.sqlite"
    dump = write_dump(
        tmp_path / "dump.jsonl", [entry("plant", "noun", [sense("A living organism.")])]
    )
    for source, out in ((tsv, tsv_out), (archive, archive_out)):
        result = run_builder(
            dump, out, "--tatoeba", str(source), "--tatoeba-version", "tatoeba-2026-01"
        )
        assert result.returncode == 0, result.stderr

    assert table_rows(tsv_out, "examples", "id") == table_rows(archive_out, "examples", "id")
    assert len(table_rows(archive_out, "examples", "id")) == 1


def test_supplement_case_12_exclude_words_denylist(tmp_path: Path) -> None:
    """Case 12: a denylisted or too-short sentence is not indexed, and the denylist is recorded."""
    source = write_dump(
        tmp_path / "dump.jsonl", [entry("plant", "noun", [sense("A living organism.")])]
    )
    denylist = tmp_path / "deny.txt"
    denylist.write_text("damn\n", encoding="utf-8")
    tatoeba = write_tatoeba(
        tmp_path / "sentences.tsv",
        [
            ("1", "eng", "Plant that damn tree today."),
            ("2", "eng", "Plant a tree."),
            ("3", "eng", "Plant the tree in spring."),
        ],
    )
    out = tmp_path / "index.sqlite"

    result = run_builder(
        source,
        out,
        "--tatoeba",
        str(tatoeba),
        "--tatoeba-version",
        "tatoeba-2026-01",
        "--exclude-words",
        str(denylist),
    )

    assert result.returncode == 0, result.stderr
    assert query(out, "SELECT external_id FROM examples ORDER BY id") == [("3",)]
    params = json.loads(
        query(out, "SELECT params_json FROM sources WHERE source = 'tatoeba'")[0][0]
    )
    assert params["exclude_words"] == str(denylist)
    assert params["exclude_words_sha256"] == hashlib.sha256(denylist.read_bytes()).hexdigest()


def test_supplement_case_14_version_labels_are_required(tmp_path: Path) -> None:
    """Case 14: either supplement without its version label exits 2 naming the flag."""
    source = write_dump(
        tmp_path / "dump.jsonl", [entry("plant", "noun", [sense("A living organism.")])]
    )
    tatoeba = write_tatoeba(tmp_path / "sentences.tsv", [("1", "eng", "Plant a tree today.")])
    oewn = write_oewn_jsonl(
        tmp_path / "oewn.jsonl", [{"id": "oewn-1-n", "examples": [{"text": "A plant grows."}]}]
    )

    out = tmp_path / "tatoeba.sqlite"
    result = run_builder(source, out, "--tatoeba", str(tatoeba))
    assert result.returncode == 2
    assert "--tatoeba-version" in result.stderr
    assert not out.exists()

    out = tmp_path / "oewn.sqlite"
    result = run_builder(source, out, "--oewn", str(oewn))
    assert result.returncode == 2
    assert "--oewn-version" in result.stderr
    assert not out.exists()


def test_oewn_jsonl_streams_and_numbers_each_example(tmp_path: Path) -> None:
    """OEWN's ``<synset>:<ordinal>`` id keeps several examples of one synset apart."""
    source = write_dump(
        tmp_path / "dump.jsonl", [entry("plant", "noun", [sense("A living organism.")])]
    )
    oewn = write_oewn_jsonl(
        tmp_path / "oewn.jsonl",
        [
            {
                "id": "oewn-0001-n",
                "examples": [
                    {"text": "The plant grows in soil."},
                    {"text": "Plant cells divide quickly."},
                ],
            },
            {"id": "oewn-0002-n", "examples": []},
        ],
    )
    out = tmp_path / "index.sqlite"

    result = run_builder(source, out, "--oewn", str(oewn), "--oewn-version", "2026")

    assert result.returncode == 0, result.stderr
    assert oewn_example_rows(out) == [
        ("plant", "oewn-0001-n:0", "The plant grows in soil."),
        ("plant", "oewn-0001-n:1", "Plant cells divide quickly."),
    ]
    source_row = query(
        out, "SELECT version, license, attribution FROM sources WHERE source = 'oewn'"
    )[0]
    assert source_row[0] == "2026"
    assert source_row[1] == "CC-BY-4.0"
    assert "Open English WordNet" in source_row[2]
    assert "Princeton WordNet" in source_row[2]
    assert "examples[oewn]=2" in result.stderr


def test_oewn_json_document_is_read_after_the_size_check(tmp_path: Path) -> None:
    """A whole ``.json`` array is accepted, and ``--allow-large-oewn`` is recorded."""
    source = write_dump(
        tmp_path / "dump.jsonl", [entry("plant", "noun", [sense("A living organism.")])]
    )
    document = json.dumps(
        [{"id": "oewn-0001-n", "examples": [{"text": "The plant grows quickly."}]}]
    )
    oewn = tmp_path / "oewn.json"
    oewn.write_text(document, encoding="utf-8")
    out = tmp_path / "index.sqlite"

    result = run_builder(
        source,
        out,
        "--oewn",
        str(oewn),
        "--oewn-version",
        "2026",
        "--allow-large-oewn",
    )

    assert result.returncode == 0, result.stderr
    assert oewn_example_rows(out) == [("plant", "oewn-0001-n:0", "The plant grows quickly.")]
    params = json.loads(query(out, "SELECT params_json FROM sources WHERE source = 'oewn'")[0][0])
    assert params["allow_large_oewn"] is True


def test_supplement_skip_bad_lines_counts_a_non_numeric_tatoeba_id(tmp_path: Path) -> None:
    """A non-numeric Tatoeba id is a bad line: default exit 1, skipped with the flag."""
    source = write_dump(
        tmp_path / "dump.jsonl", [entry("plant", "noun", [sense("A living organism.")])]
    )
    tatoeba = write_tatoeba(
        tmp_path / "sentences.tsv",
        [("abc", "eng", "Plant trees in the garden.")],
    )
    strict = tmp_path / "strict.sqlite"
    result = run_builder(
        source, strict, "--tatoeba", str(tatoeba), "--tatoeba-version", "tatoeba-2026-01"
    )
    assert result.returncode == 1
    assert "non-numeric sentence id" in result.stderr
    assert not strict.exists()

    out = tmp_path / "index.sqlite"
    result = run_builder(
        source,
        out,
        "--tatoeba",
        str(tatoeba),
        "--tatoeba-version",
        "tatoeba-2026-01",
        "--skip-bad-lines",
    )
    assert result.returncode == 0, result.stderr
    assert "skipped_lines=1" in result.stderr
    assert query(out, "SELECT COUNT(*) FROM examples") == [(0,)]
    params = json.loads(
        query(out, "SELECT params_json FROM sources WHERE source = 'tatoeba'")[0][0]
    )
    assert params["skipped_lines"] == 1


def test_supplement_both_sources_write_identity_rows(tmp_path: Path) -> None:
    """A build with both supplements writes one identity row each and keeps their examples."""
    source = write_dump(
        tmp_path / "dump.jsonl",
        [
            entry("plant", "noun", [sense("A living organism.")]),
            entry("water", "noun", [sense("A clear liquid.")]),
        ],
    )
    tatoeba = write_tatoeba(tmp_path / "sentences.tsv", [("1", "eng", "Plant the seeds today.")])
    oewn = write_oewn_jsonl(
        tmp_path / "oewn.jsonl",
        [{"id": "oewn-0009-n", "examples": [{"text": "Water flows downhill quickly."}]}],
    )
    out = tmp_path / "index.sqlite"

    result = run_builder(
        source,
        out,
        "--tatoeba",
        str(tatoeba),
        "--tatoeba-version",
        "tatoeba-2026-01",
        "--oewn",
        str(oewn),
        "--oewn-version",
        "2026",
    )

    assert result.returncode == 0, result.stderr
    sources = {
        row[0]: row
        for row in query(
            out, "SELECT source, version, license, attribution, origin, sha256, bytes FROM sources"
        )
    }
    assert set(sources) == {"kaikki", "tatoeba", "oewn"}
    for source_name, version, license, path in (
        ("tatoeba", "tatoeba-2026-01", "CC0-1.0", tatoeba),
        ("oewn", "2026", "CC-BY-4.0", oewn),
    ):
        _, stored_version, stored_license, attribution, origin, digest, size = sources[source_name]
        assert (stored_version, stored_license) == (version, license)
        assert (origin, digest, size) == (
            str(path),
            hashlib.sha256(path.read_bytes()).hexdigest(),
            path.stat().st_size,
        )
        assert attribution != ""
    assert "Open English WordNet" in sources["oewn"][3]
    assert "Princeton WordNet" in sources["oewn"][3]
    assert query(out, "SELECT word, source FROM examples ORDER BY word") == [
        ("plant", "tatoeba"),
        ("water", "oewn"),
    ]
    assert "examples[tatoeba]=1" in result.stderr
    assert "examples[oewn]=1" in result.stderr


def test_supplement_absent_leaves_the_examples_table_empty(tmp_path: Path) -> None:
    """A dump-only build exits 0, writes one source row and indexes no example."""
    source = write_dump(
        tmp_path / "dump.jsonl", [entry("plant", "noun", [sense("A living organism.")])]
    )
    out = tmp_path / "index.sqlite"

    result = run_builder(source, out)

    assert result.returncode == 0, result.stderr
    assert "examples[tatoeba]=0" in result.stderr
    assert "examples[oewn]=0" in result.stderr
    assert query(out, "SELECT COUNT(*) FROM examples") == [(0,)]
    assert query(out, "SELECT source FROM sources") == [("kaikki",)]


def load_indexer() -> ModuleType:
    """Import index_kaikki.py by path, since it is not an installed package."""
    spec = importlib.util.spec_from_file_location("vocabcard_index_kaikki", BUILDER)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def imported_top_modules(tree: ast.Module) -> set[str]:
    """Return the top-level names of every module the tree imports."""
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module is not None:
            names.add(node.module.split(".")[0])
    return names


def enclosing_functions(tree: ast.Module) -> dict[ast.AST, tuple[str, ...]]:
    """Map each node to the names of the functions lexically around it, innermost first."""
    parents: dict[ast.AST, ast.AST] = {}
    for parent in ast.walk(tree):
        for child in ast.iter_child_nodes(parent):
            parents[child] = parent
    enclosing: dict[ast.AST, tuple[str, ...]] = {}
    for node in ast.walk(tree):
        names: list[str] = []
        current: ast.AST = node
        while current in parents:
            current = parents[current]
            if isinstance(current, (ast.FunctionDef, ast.AsyncFunctionDef)):
                names.append(current.name)
        enclosing[node] = tuple(names)
    return enclosing


def run_downloader(*arguments: str) -> subprocess.CompletedProcess[str]:
    """Run the builder's download mode as a process and return the process."""
    return subprocess.run(
        [sys.executable, str(BUILDER), *arguments], capture_output=True, text=True, check=False
    )


def test_network_case_21_only_download_opens_a_socket() -> None:
    """Case 21 (R-16): `ast` proves the download function is the only network path.

    The fetch-side half of R-16 (``fetch_word.py`` imports no network module)
    becomes a real assertion when slice ``OPR.0.2.0.5`` lands the file; until
    then the builder's own surface is the one that exists to check.
    """
    builder_tree = ast.parse(BUILDER.read_text(encoding="utf-8"))
    assert not (imported_top_modules(builder_tree) & {"socket", "http", "requests"})

    enclosing = enclosing_functions(builder_tree)
    urllib_uses: list[ast.AST] = []
    for node in ast.walk(builder_tree):
        if isinstance(node, ast.Name) and node.id == "urllib":
            urllib_uses.append(node)
        elif isinstance(node, ast.Import):
            urllib_uses.extend(
                alias for alias in node.names if alias.name.split(".")[0] == "urllib"
            )
        elif (
            isinstance(node, ast.ImportFrom)
            and node.module is not None
            and node.module.split(".")[0] == "urllib"
        ):
            urllib_uses.append(node)

    assert urllib_uses, "the structural check found no urllib reference at all"
    assert all("download" in enclosing[node] for node in urllib_uses)

    if FETCH_WORD.exists():
        fetch_tree = ast.parse(FETCH_WORD.read_text(encoding="utf-8"))
        assert not (imported_top_modules(fetch_tree) & set(NETWORK_MODULES))


def test_network_case_21_urls_live_only_in_the_download_table() -> None:
    """Every URL literal in the builder sits in the DOWNLOAD_SOURCES table."""
    tree = ast.parse(BUILDER.read_text(encoding="utf-8"))
    table = next(
        node.value
        for node in tree.body
        if isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.target.id == "DOWNLOAD_SOURCES"
    )
    allowed = {
        node.value
        for node in ast.walk(table)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    }
    offenders = [
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and "://" in node.value
        and node.value not in allowed
    ]
    assert offenders == []


def test_download_case_21_table_records_three_https_sources_with_dates() -> None:
    """Case 21: each of the three entries carries its URL, read page, date and licence."""
    indexer = load_indexer()
    table = indexer.DOWNLOAD_SOURCES

    assert sorted(table) == ["kaikki", "oewn", "tatoeba"]
    for source, entry in table.items():
        assert sorted(entry) == [
            "filename",
            "license",
            "max_bytes",
            "read_date",
            "read_from",
            "url",
        ], source
        assert entry["url"].startswith("https://"), source
        assert entry["read_from"].startswith("https://"), source
        assert datetime.date.fromisoformat(entry["read_date"]), source
        assert entry["license"] in {"CC-BY-SA-4.0", "CC0-1.0", "CC-BY-4.0"}, source
        assert entry["filename"], source
        assert entry["max_bytes"] > 0, source


def test_download_case_21_unknown_source_is_a_usage_error(tmp_path: Path) -> None:
    """Case 21: an unknown source exits 2 and creates nothing."""
    downloads = tmp_path / "downloads"

    result = run_downloader("--download", "nope", "--download-to", str(downloads))

    assert result.returncode == 2
    assert result.stdout == ""
    assert not downloads.exists()


def test_download_case_21_null_licence_is_refused_and_writes_nothing(
    tmp_path: Path, capsys: Any
) -> None:
    """Case 21: a patched-in `license: null` exits 1 with one line and no network."""
    indexer = load_indexer()
    indexer.DOWNLOAD_SOURCES["tatoeba"]["license"] = None

    code = indexer.main(["--download", "tatoeba", "--download-to", str(tmp_path / "downloads")])
    captured = capsys.readouterr()

    assert code == 1
    assert captured.out == ""
    lines = captured.err.strip().splitlines()
    assert len(lines) == 1
    assert "tatoeba" in lines[0] and "license: null" in lines[0]
    assert not (tmp_path / "downloads").exists()


def test_download_case_21_existing_destination_is_kept_without_force(tmp_path: Path) -> None:
    """Case 21: an existing archive exits 1, prints its digest and stays byte-identical."""
    downloads = tmp_path / "downloads"
    downloads.mkdir()
    kept = downloads / "simple-extract.jsonl.gz"
    kept.write_bytes(b"recorded archive")

    result = run_downloader("--download", "kaikki", "--download-to", str(downloads))

    assert result.returncode == 1
    assert result.stdout == ""
    assert kept.read_bytes() == b"recorded archive"
    assert hashlib.sha256(b"recorded archive").hexdigest() in result.stderr
    assert len(result.stderr.strip().splitlines()) == 1
    assert sorted(item.name for item in downloads.iterdir()) == ["simple-extract.jsonl.gz"]


def test_download_case_21_build_flags_are_rejected(tmp_path: Path) -> None:
    """Case 21: --download with --input or --edition is a usage error."""
    for flags in (("--input", str(tmp_path / "dump.jsonl")), ("--edition", "simple")):
        result = run_downloader(
            "--download", "tatoeba", "--download-to", str(tmp_path / "downloads"), *flags
        )
        assert result.returncode == 2, result.stderr
        assert result.stdout == ""
    assert not (tmp_path / "downloads").exists()
