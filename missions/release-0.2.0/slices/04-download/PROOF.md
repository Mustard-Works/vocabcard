# PROOF - OPR.0.2.0.4 Explicit download mode — the only network path

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

Range: `115fa9d` (Start) to the build commit on `feature/v0.2.0`. `index_kaikki.py` gains an
explicit `--download <kaikki|tatoeba|oewn>` mode driven by a three-entry table whose URLs were
read from each source's own page on 2026-12-31, and `tests/test_fetch_word.py` gains case 21: the
`ast` structural guarantee that the fetch function is the only network surface, plus the four
guard behaviours the mode promises.

**The table as recorded** (this is the record the SPEC's item 6 asks to paste; `license` copies
`DATA_ATTRIBUTION.md`, `read_date` is the day each page was read):

| source | url | read_from | read_date | license | filename | max_bytes |
|---|---|---|---|---|---|---|
| kaikki | `https://kaikki.org/dictionary/downloads/simple/simple-extract.jsonl.gz` | `https://kaikki.org/dictionary/rawdata.html` | 2026-12-31 | `CC-BY-SA-4.0` | `simple-extract.jsonl.gz` | 67,108,864 |
| tatoeba | `https://downloads.tatoeba.org/exports/sentences_CC0.tar.bz2` | `https://tatoeba.org/en/downloads` | 2026-12-31 | `CC0-1.0` | `sentences_CC0.tar.bz2` | 67,108,864 |
| oewn | `https://en-word.net/downloads/english-wordnet-2026-json.zip` | `https://en-word.net/downloads` | 2026-12-31 | `CC-BY-4.0` | `english-wordnet-2026-json.zip` | 67,108,864 |

The kaikki page states the Simple English extract's uncompressed size as 36.2 MB and its gzip as
4.5 MB; Tatoeba's page carries `sentences_CC0.tar.bz2` in its CC0 sentence section; en-word.net's
downloads page lists `english-wordnet-2026-json.zip` (9.0 MB) under the 2026 edition. Each URL
was also queried with `HEAD` before implementation and answered `200` with the same host (no
redirect), so a stale record would have been visible before the code was written.

**Proof contract, item by item** (all boxes ticked in SPEC.md):

1. Oracle `uv run pytest tests/test_fetch_word.py -k "download or network" -q` →
   `7 passed, 24 deselected in 0.25s`, `run=manual rc=0` (no host lease is installed on this
   machine; every command in this file is a manual run and is labelled as such).
2. `--download nope` with `--download-to` under a fresh directory → `run=manual rc=2`, stdout
   empty, the directory never created; stderr ends
   `index_kaikki.py: error: argument --download: invalid choice: 'nope' (choose from 'kaikki', 'oewn', 'tatoeba')`.
   `--download tatoeba --input …` and `--download tatoeba --edition simple` → `run=manual rc=2`
   each, stderr `index_kaikki.py: error: --download cannot be combined with build flags`.
3. A source patched to `license: null` in-process (`test_download_case_21_null_licence_is_refused_and_writes_nothing`)
   → `main` returns **1**, stdout empty, exactly one stderr line containing `tatoeba` and
   `license: null`, and the `--download-to` directory is never created.
4. An existing destination without `--force` (`test_download_case_21_existing_destination_is_kept_without_force`,
   and a manual run against the real kaikki archive) → exit **1**, stdout empty, one stderr line
   ```
   index_kaikki.py: download kaikki: /tmp/vocabcard-exec-04/downloads/simple-extract.jsonl.gz already exists (sha256 79afd871e342db3b87c3f2044ed21efa312e4c4ee006814b57c4cf4536ef70a1); pass --force to replace it
   ```
   and the file stays byte-identical. `--force` re-fetches and prints the same digest, exit 0.
5. The structural test (`test_network_case_21_only_download_opens_a_socket`) parses
   `index_kaikki.py` with `ast`: no `socket`, `http` or `requests` import appears anywhere; every
   `urllib` name, import and `from` sits inside `download()` (17 references, all accounted for),
   and the module docstring's claim is thereby machine-checked. `fetch_word.py` does not exist
   until slice `OPR.0.2.0.5`; the test asserts its half of R-16 as a live condition (with the file
   absent, nothing in it can import a network module) and the assertion becomes non-vacuous the
   moment slice 05 lands the file. A second test
   (`test_network_case_21_urls_live_only_in_the_download_table`) asserts every `://` string
   literal in the module lies inside the `DOWNLOAD_SOURCES` assignment.
6. The table above is the module's table, pasted; all three entries carry `read_from` and
   `read_date`, and the table test asserts exactly those six keys per entry, an `https` URL and
   read page, a real calendar date, one of the three recorded licences, and a positive ceiling.
7. No test invokes `--download`; the four guard cases reach their outcome before any connection
   is attempted (unknown source and flag conflicts fail in `argparse`; the null-licence and
   existing-destination refusals precede `urlopen` in `download()`), so the suite opens no socket.
   The suite's own network surface is proven only by the import-level `ast` test; a run under a
   socket-blocking sandbox was not made.

**Real downloads, the mode used as an operator would** (`run=manual rc=0` each; files under
`/tmp/vocabcard-exec-04/downloads/`, nothing in the repository):

```text
{"bytes": 4726754, "path": "/tmp/vocabcard-exec-04/downloads/simple-extract.jsonl.gz", "sha256": "79afd871e342db3b87c3f2044ed21efa312e4c4ee006814b57c4cf4536ef70a1", "source": "kaikki", "url": "https://kaikki.org/dictionary/downloads/simple/simple-extract.jsonl.gz"}
{"bytes": 7964014, "path": "/tmp/vocabcard-exec-04/downloads/sentences_CC0.tar.bz2", "sha256": "e3d9c1a27edafe352f4692ec3c58802b09723aaf7585b952f5e3582c6b15e2a9", "source": "tatoeba", "url": "https://downloads.tatoeba.org/exports/sentences_CC0.tar.bz2"}
{"bytes": 9392609, "path": "/tmp/vocabcard-exec-04/downloads/english-wordnet-2026-json.zip", "sha256": "126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597", "source": "oewn", "url": "https://en-word.net/downloads/english-wordnet-2026-json.zip"}
```

Each line is one JSON document with sorted keys and a trailing newline, and nothing else went to
stdout. The kaikki digest is the same `79afd871…ef70a1` slice 03's build consumed, so the
download mode serves the archive the index was proven on. Nothing asserted these digests against
an upstream constant: v0.2.0 publishes none, and pinning them is the named v1.0.0 gap.

**Slice gates** (`run=manual` each): `uv run pytest -q` → exit **0**, `94 passed in 2.39s`;
`uv run ruff check .` → exit **0**, `All checks passed!`; `uv run ruff format --check .` → exit
**0**, `102 files already formatted`.

## Artifacts

No C1 artifact yet. This round's evidence is the runs recorded above; the slice's `qa` artifact
is the audit's, written with `hyper_spec.py proof` when the slice is judged.
- proof/04-qa.md - qa PASS: All nine mini-requirements and seven proof items independently re-run: 94 suite and 7 oracle tests rc 0 through the host runner, a socket-blocked suite 94 rc 0, six of six structural-test mutation probes caught, every download refusal and success path driven in-process, and the real Tatoeba/OEWN layouts confirmed against both readers and ruled to the lead.

## Residue / caveats

- **The downloaded real archives expose two mismatches in the supplement readers, both outside
  this slice's scope and routed to the lead.** Slice 03's proof recorded that "the real archives'
  observed keys are owed". This slice paid that observation, because it fetched the same files:
  - **Tatoeba.** `sentences_CC0.tar.bz2` holds one member, `sentences_CC0.csv`, with **four**
    tab-separated columns (`id`, `lang`, `text`, `date-added`). `_iter_tatoeba_lines` splits with
    `split("\t", 2)`, so the example text keeps the date as a suffix. A real-archive build
    (`run=manual rc=0`, `senses=1 … examples[tatoeba]=82`) stored rows such as
    `330998|Children who spend more time outdoors have a lower risk of myopia.<TAB>2019-01-12 19:39:42`.
    The reader's documented three-column layout is not the published layout.
  - **OEWN.** `english-wordnet-2026-json.zip` contains `src/yaml/*.json` (83 files), each a single
    JSON **object keyed by synset id** whose records carry `example` (a list of strings) and no
    `id` or `examples` fields. `iter_oewn_examples` treats a `{`-leading file as JSONL and rejects
    it at line 1: a real run exits **1** with
    `index_kaikki.py: /tmp/vocabcard-exec-04/real/oewn/src/yaml/adj.all.json:1: not a synset object`.
    Even a converted JSONL line would not match `oewn_example_rows`'s record shape.
  Neither reader is changed here: this slice's contract is the download mode and its structural
  test, and an extra product change in the supplement readers belongs to a replan or a follow-up
  slice. Slice 06's real-data run will need this decided.
- The Tatoeba and OEWN archives were downloaded and inspected, not read into a supplement build
  beyond the two diagnostic runs above; the index is unchanged by them, and the archives stay
  outside git.
- `fetch_word.py` does not exist yet, so R-16's fetch-side structural assertion is deferred to
  slice `OPR.0.2.0.5` by construction; the test is written to assert it as soon as the file is
  present.
- The download mode records identity but does not verify it: no upstream digest is published for
  these archives in v0.2.0 (named v1.0.0 gap), and `sources.sha256` will record whatever a build
  consumes.
