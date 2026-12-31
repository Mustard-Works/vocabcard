---
id: OPR.0.2.0.4
slice: 04-download
mission: release-0.2.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Add the explicit download mode to index_kaikki.py: a source-keyed, HTTPS-only, atomic, non-destructive archive fetch driven by a recorded URL table, with the structural test that proves nothing else opens a socket."
depends_on: [OPR.0.2.0.2]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: lexical_index
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py, tests/test_fetch_word.py]
hacf_oracle: [[uv, run, pytest, tests/test_fetch_word.py, "-k", "download or network"]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: Explicit download mode — the only network path

## Intent

Add `--download` to `index_kaikki.py`: a source-keyed, HTTPS-only, atomic, non-destructive archive fetch driven by a recorded URL table, with the structural test that proves nothing else in either script opens a socket.

## Covers

US9

## 1. The Confidence Mandate

**Score: 9/10.** The mode is small: one source argument, three table entries, one atomic write, one JSON line. The one thing execute must do that this slice cannot pre-write is **read each URL from its source page and record the page and date**, exactly as `DATA_ATTRIBUTION.md` records its licence checks; a wrong URL is then a visible, dated error rather than an invented constant. The structural test makes the "only network path" claim machine-checkable rather than asserted.

## Mini-requirements

1. `index_kaikki.py --download <kaikki|tatoeba|oewn> [--download-to .cache/downloads] [--force]` fetches exactly that source's archive; `--download` combined with `--input` or `--edition` exits 2, and an unknown source exits 2.
2. The module holds exactly three table entries, one per source, each `{url, read_from, read_date, license, filename, max_bytes}`. Every URL is `https` and every entry records the page it was read from and the date it was read. No other source and no arbitrary-URL flag exists.
3. A source whose table entry has `license: null` is refused with exit 1 and one stderr line naming the block; nothing is written. (After the person's answers all three entries are non-null: `CC-BY-SA-4.0`, `CC0-1.0`, `CC-BY-4.0`.)
4. The body is streamed to a `mkstemp` partial in `--download-to` (created if absent) and published with `os.replace`; an existing destination file is kept unless `--force`, and its digest is printed either way.
5. The request carries a total timeout, a size ceiling from the entry, a plain identifying `User-Agent`, and no redirect off the recorded host; a failure exits 1 with one stderr line and leaves no partial.
6. Success prints exactly one JSON line to stdout — `{"source","url","path","bytes","sha256"}` — with sorted keys, and nothing else on stdout.
7. The digest is recorded, never verified against an upstream constant: v0.2.0 has none, and pinning one is a named v1.0.0 gap.
8. A structural test parses both scripts with `ast` and asserts: `fetch_word.py` imports none of `socket`, `urllib`, `http` or `requests`; in `index_kaikki.py` every `urllib` reference sits inside `download()`; no module-level socket import exists in either file.
9. The build path imports nothing that opens a socket at module import time.

## 3. Implementation Plan (Task List)

- [x] Add the `--download` argument group (`--download`, `--download-to`, `--force`) and the mutual-exclusion guard with the build flags.
- [x] Read the three source pages, record each URL, the page it was read from and the date, and fill the table's licence fields from `DATA_ATTRIBUTION.md`.
- [x] Write `download()`: table lookup, null-licence refusal, streamed copy to mkstemp, atomic replace, `--force` guard, timeout, size ceiling, UA header.
- [x] Write the one-line JSON output with `source`, `url`, `path`, `bytes` and `sha256`.
- [x] Write case 21 (unknown source, null-licence source, existing destination, mutual exclusion, structural no-network) in `tests/test_fetch_word.py`.
- [x] Confirm no URL exists in the module outside the table, and none outside the table's documented read dates.

## 4. The Negative Space (Constraints)

- **DO NOT** add a fourth source, an arbitrary-URL flag, or a "download if missing" behaviour.
- **DO NOT** invent or guess a URL; every entry names the page it was read from and the date.
- **DO NOT** fill in a null-licence entry to make a download work.
- **DO NOT** follow a redirect off the recorded host, or to a non-https scheme.
- **DO NOT** overwrite an existing file without `--force`, and do not leave a partial on failure.
- **DO NOT** call `read()` on the response body; stream in bounded chunks.
- **DO NOT** import a network module at module top level in `fetch_word.py` under any circumstance.
- **DO NOT** assert that the downloaded digest matches an upstream value; nothing verifies it in v0.2.0 and the record must say so.
- **DO NOT** run `--download` in a test: no test may open a socket.

## Proof contract

- [x] `uv run pytest tests/test_fetch_word.py -k "download or network"` exits 0 (case 21).
- [x] `--download nope` exits 2 and writes nothing; `--download` with `--input` exits 2.
- [x] A source whose table entry is patched to `license: null` in-process exits 1, names the block, and writes nothing.
- [x] `--download` over an existing destination without `--force` exits 1 and leaves the file byte-identical.
- [x] The structural test reports that `fetch_word.py` imports no network module and that `urllib` occurs in `index_kaikki.py` only inside `download()`.
- [x] The three table entries each carry a `read_from` page and a `read_date`; the proof pastes the table's contents with the dates.
- [x] No test in the suite opens a socket (the structural test covers the import surface; the proof states that `--download` is never invoked by a test).

## Source material

- `missions/release-0.2.0/SPEC.md` §5.9, §5.13 (R-16), §6, §8
- Person row `qitem-20261231070919-2a75362c8b16581c`, `input-delivery: "b"`
- `DATA_ATTRIBUTION.md` (the three licence entries the table's `license` fields copy)

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- OPR.0.2.0.2
