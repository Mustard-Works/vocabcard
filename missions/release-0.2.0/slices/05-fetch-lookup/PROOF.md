# PROOF - OPR.0.2.0.5 Read-only lookup and the provenance-carrying fallback chain

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

Range: `7019e7e` (Start) to this slice's build commit on `feature/v0.2.0`.
`fetch_word.py` opens a built index through a `mode=ro` URI, answers the four failure
classes, emits candidates in document order with schema-ready definition provenance, and
applies the fallback chain dump example → Tatoeba CC0 → OEWN 2026 → `needs_agent_draft`,
never selecting one supplement sentence twice in a fetch. `tests/test_fetch_word.py` gains
cases 16–20, the four failure classes and the `found: false` read, and case 21's
fetch-side half becomes a real assertion now that the file exists.

**How the evidence was produced.** Every gate below ran through this machine's host runner
(`/Users/graypouponmustard/.openrig/specs/vocabcard-hacf/bin/hacf-host.py job run --job
v020-fetch-05 -- <command>`); the host runner records no exit code, so each `rc=` below is
the exit status observed at the call site. The synthetic index was built by the project's
own builder in a temporary directory outside the repository:

```
python3 index_kaikki.py --input dump.jsonl --edition simple --dump-date 2026-12-01 \
    --out index.sqlite --tatoeba sentences.tsv --tatoeba-version tatoeba-2026-01
index_kaikki.py: senses=3 skipped_no_gloss=0 examples[tatoeba]=1 examples[oewn]=0 \
    skipped_lines=0 elapsed=0.0s peak_rss=22MiB index_bytes=45056 sha256=df135d9c…
```

**Proof contract, item by item** (every box ticked in SPEC.md):

1. Oracle `uv run pytest tests/test_fetch_word.py -k "fetch or chain or failure" -q` →
   `39 passed in 2.38s`, `job=v020-fetch-05 rc=0`. The `-k` expression also matches the
   module name, so the whole module ran; the five new cases are
   `test_fetch_case_16_*`, `test_chain_case_17_*`, `test_chain_case_18_*`,
   `test_chain_oewn_outcome_*`, `test_failure_case_19_*`, `test_fetch_case_20_*` (two),
   `test_fetch_absent_word_*`.
2. A fetch against the synthetic index prints one document; it parses as JSON, ends with
   exactly one newline, and equals its own `json.dumps(..., sort_keys=True)` form. The
   document, pasted exactly (`fetch_word.py --word "  A/B C  " --db index.sqlite`,
   `rc=0`):

```json
{"candidates": [{"definition": {"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "dump_date": "2026-12-01", "license": "CC-BY-SA-4.0", "source": "kaikki.org Wiktextract (simple-enwiktionary)", "text": "An entry with a slash.", "url": "https://en.wiktionary.org/wiki/a%2Fb_c"}, "dump_sense_index": null, "edition": "simple-enwiktionary", "etymology_number": null, "example": {"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "id": null, "license": "CC-BY-SA-4.0", "modifications": "", "modified": false, "source": "wiktionary", "text": "A slashy sentence."}, "glosses": ["An entry with a slash."], "needs_agent_draft": false, "pos": "noun", "sense_index": 0, "tags": [], "word": "a/b c", "word_display": "a/b c", "word_key": "a/b c"}], "found": true, "index": {"dump_date": "2026-12-01", "edition": "simple-enwiktionary", "path": "index.sqlite"}, "schema": "vocabcard.fetch/v1", "sources": [{"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "bytes": 261, "edition": "simple-enwiktionary", "license": "CC-BY-SA-4.0", "sha256": "348e0e1335e4080a094f3fa526161908d278c1fbf67a24cb35e6f7028dbd0b01", "source": "kaikki", "version": "2026-12-01"}, {"attribution": "Tatoeba contributors (CC0 1.0, courtesy credit)", "bytes": 33, "edition": null, "license": "CC0-1.0", "sha256": "8325c107de2498e462966cec3957ec3af82e83578a5344f7ba817c1e5d47c216", "source": "tatoeba", "version": "tatoeba-2026-01"}], "word": "A/B C", "word_key": "a/b c"}
```
3. The four failure classes each exit 1 with exactly one stderr line, empty stdout, and a
   typo'd `--db` leaves no file (`not missing.exists()` is asserted in
   `test_failure_case_19_*`):
   - `fetch_word.py: typo.sqlite: no such index file` — `rc=1`, stdout 0 bytes,
     stderr 1 line; `ls typo.sqlite` → `No such file or directory`
   - `fetch_word.py: junk.sqlite: not a SQLite database (file is not a database)` — `rc=1`
   - `fetch_word.py: v99.sqlite: unsupported index user_version 99 (expected 1)` — `rc=1`
   - `fetch_word.py: bare.sqlite: index has no senses table` — `rc=1`
     (a file with `user_version = 1` and no `senses` table)
   Usage errors exit 2: missing `--word` → `rc=2`; `--limit -1` →
   `fetch_word.py: error: argument --limit: must be zero or positive: '-1'`, `rc=2`;
   `--edition big` → `rc=2`.
4. Each chain outcome is exercised with its licence asserted:
   - dump example → `example.source == "wiktionary"`, `id` `null`, licence
     `CC-BY-SA-4.0`, attribution non-empty (`test_fetch_case_16_*`)
   - Tatoeba → `tatoeba-cc0`, ids `9`/`10` at equal length select `9`, licence
     `CC0-1.0`, attribution equal to the index's `tatoeba` row
     (`test_chain_case_17_*`)
   - OEWN → `oewn-2026`, id `oewn-0001-n:0`, licence `CC-BY-4.0`, attribution naming
     both the Open English WordNet team and Princeton WordNet
     (`test_chain_oewn_outcome_*`)
   - empty chain → `example: null`, `needs_agent_draft: true`
     (`test_chain_case_18_*`, second sense)
5. Two senses over one Tatoeba sentence: the first takes it, the second falls through to
   `needs_agent_draft` rather than reusing it (`test_chain_case_18_*`), observed on the
   synthetic index as `sense_index 0 → tatoeba id "1"`, `sense_index 1 → example null`.
6. A word with a space and a slash (`a/b c`) yields
   `https://en.wiktionary.org/wiki/a%2Fb_c` — spaces become underscores, then every
   character outside RFC 3986's unreserved set is percent-encoded
   (`test_fetch_case_20_*`, item 2's pasted document).
7. The structural no-network test from slice 04 passes against this file, and its
   fetch-side half is now unconditional rather than guarded by `FETCH_WORD.exists()`:
   `fetch_word.py` imports no `socket`, `urllib`, `http` or `requests` at module level or
   inside a function (`test_network_case_21_only_download_opens_a_socket`, `rc=0`).

## Artifacts

- proof/05-qa.md - qa PASS: All ten mini-requirements and seven proof items independently re-run: 102 suite tests and the 39-case oracle rc 0; a four-outcome chain built from my own index (wiktionary->tatoeba-cc0->oewn-2026->needs_agent_draft) with its nine provenance fields validated against deck.schema.json and meaning-checked against the source rows; the ast no-network test proven to bite on module-level and function-level socket imports; the licence gate 304/304 with no MISSING section; the ledger reconciled to the two honest nodes, lexical_contract_tests named owed.

## Residue / caveats

- **Two guards beyond the four failure classes.** A row whose `glosses_json` holds no
  string and an index with no `kaikki` `sources` row each exit 1 with one stderr line.
  Neither is reachable through the builder — it never indexes a gloss-less sense (R-07)
  and always writes the kaikki row — and both exist so the script can never emit an empty
  `definition.text` or an attribution it did not read.
- **`urllib.parse` is not imported.** The mission's §5.10 dependency list allows it, but
  R-16's enforced test counts bare `urllib` as a network module (`NETWORK_MODULES`), and
  the lead's dispatch forbids it outright. The two encoded strings (the read-only open
  URI and the entry URL) are built by a local `percent_encode` implementing RFC 3986's
  unreserved set, which reproduces `quote(safe="/")` and `quote(safe="")` for these uses.
- **The test module stays under `lexical_index`.** `ensure-node --from-spec` skipped
  `tests/test_fetch_word.py` because `lexical_index` already owns it, so the mission's
  planned `lexical_contract_tests` node was not created; `word_lookup` owns
  `fetch_word.py` alone. Recorded for the auditor rather than forced.
- **The supplements are not exercised against real archives here.** The synthetic
  fixtures are the contract's; the real Tatoeba and OEWN layouts are slice
  `OPR.0.2.0.7`'s, and the real 20-word run is `OPR.0.2.0.6`'s.
