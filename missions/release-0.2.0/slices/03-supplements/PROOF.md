# PROOF - OPR.0.2.0.3 Supplement ingestion — Tatoeba, OEWN and the matching rule

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

Range re-executed: `3f44af1` (Start, the R-26 replan) to the build commit on `feature/v0.2.0`.
The product files of `4896792` are byte-identical; this round records the amended proof contract
(SPEC `## Replan (R-26, 2026-12-31)`) against the product as it stands, with proof item 4's query
output pasted.

**Inputs.** The real dump `~/.hacf/vocabcard-hacf/data/simple-extract.jsonl.gz` (4,726,754 bytes,
`sha256 79afd871…ef70a1`) with two **synthetic** supplement files written for this round:
`sentences.tsv` (Tatoeba layout `id<TAB>lang<TAB>text`, 4 English lines) and `oewn.jsonl` (one
synset record with one example). No real Tatoeba or OEWN archive exists on this machine; this
round reads none, and the real archives' observed keys remain owed (see Residue).

**Build with both supplements** — run through the host runner as
`hacf-host.py job run --job v020-exec-03r -- uv run python …/index_kaikki.py --input <dump> --edition simple --dump-date 2026-12-31 --out /tmp/vocabcard-exec-03/index.sqlite --tatoeba …/sentences.tsv --tatoeba-version tatoeba-2026-01 --oewn …/oewn.jsonl --oewn-version 2026`
→ exit **0** (`job=v020-exec-03r rc=0`), summary line verbatim:

```text
index_kaikki.py: preflight free_bytes=83345813504 required_bytes=277888964
index_kaikki.py: senses=73204 skipped_no_gloss=8 examples[tatoeba]=24 examples[oewn]=5 skipped_lines=0 elapsed=1.1s peak_rss=43MiB index_bytes=20561920 sha256=9afa1682ee16ec40061024dcf61ea5cb673b9975f9dc6025ff8f859745ea61f8
```

**Proof contract, item by item** (all boxes ticked in SPEC.md):

1. Oracle `uv run pytest tests/test_fetch_word.py -k "tatoeba or oewn or exclude or supplement" -q`
   through the host runner (`job=v020-supp-03b`) → exit **0**: `9 passed, 15 deselected in 0.46s`.
2. A dump-only build through the host runner (`job=v020-exec-03plain`) → exit **0**, summary
   `senses=73204 … examples[tatoeba]=0 examples[oewn]=0 …`; queried read-only against that index,
   `SELECT count(*) FROM examples` → `(0,)`, and its only `sources` row is `kaikki`.
3. The two-supplement build writes exactly one row per source; `SELECT source, version, license,
   attribution, bytes FROM sources ORDER BY source` returned, verbatim:

   ```text
   ('kaikki', '2026-12-31', 'CC-BY-SA-4.0', 'Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org', 4726754)
   ('oewn', '2026', 'CC-BY-4.0', 'Open English WordNet team and Princeton WordNet (CC BY 4.0; Princeton WordNet data under the WordNet License)', 76)
   ('tatoeba', 'tatoeba-2026-01', 'CC0-1.0', 'Tatoeba contributors (CC0 1.0, courtesy credit)', 178)
   ```

   Both attribution strings are non-empty, and the OEWN one names `Open English WordNet` **and**
   `Princeton WordNet`.
4. **The association rule, query output pasted.** Against the two-supplement build, read-only
   (`python3 -I`, `file:…?mode=ro`), the exact queries and their output:

   ```text
   > SELECT key FROM words WHERE key IN ('plant','plants','planted','ice cream') ORDER BY key
      ('plant',)
      ('planted',)
      ('plants',)

   > SELECT word, source, external_id, text FROM examples WHERE word IN ('plant','plants','planted') ORDER BY word, source, external_id
      ('plant', 'tatoeba', '9000001', 'Plant trees in the garden.')
      ('planted', 'tatoeba', '9000003', 'She planted a tree in the garden.')
      ('plants', 'oewn', 'oewn-0001-n:0', 'Plants need water to grow.')
      ('plants', 'tatoeba', '9000002', 'Plants grow quickly in warm soil.')

   > SELECT external_id, word FROM examples WHERE external_id IN ('9000002','oewn-0001-n:0','9000003') ORDER BY external_id, word
      ('9000002', 'grow')
      ('9000002', 'in')
      ('9000002', 'plants')
      ('9000002', 'quickly')
      ('9000002', 'soil')
      ('9000002', 'warm')
      ('9000003', 'a')
      ('9000003', 'garden')
      ('9000003', 'in')
      ('9000003', 'planted')
      ('9000003', 'she')
      ('9000003', 'the')
      ('9000003', 'tree')
      ('oewn-0001-n:0', 'grow')
      ('oewn-0001-n:0', 'need')
      ('oewn-0001-n:0', 'plants')
      ('oewn-0001-n:0', 'to')
      ('oewn-0001-n:0', 'water')

   > SELECT count(*) AS phrase_rows FROM examples WHERE word = 'ice cream'
      (0,)

   > SELECT word, source, external_id FROM examples WHERE text = 'Ice cream melts quickly in summer.' ORDER BY word
      ('cream', 'tatoeba', '9000004')
      ('ice', 'tatoeba', '9000004')
      ('in', 'tatoeba', '9000004')
      ('melts', 'tatoeba', '9000004')
      ('quickly', 'tatoeba', '9000004')
      ('summer', 'tatoeba', '9000004')
   ```

   Reading: `Plant` associates with key `plant` (`9000001`); `Plants` associates with `plants`
   (`9000002` Tatoeba, `oewn-0001-n:0` OEWN) and the `9000002` rows contain no `plant` row, so a
   plural is not the singular; the `planted` sentence (`9000003`) yields rows only under `planted`
   and the ordinary tokens, never under `plant` or `plants`, so a different inflection is not a
   match. The phrase key `ice cream` is not a `words` key (multi-token keys are excluded from
   `words`) and has no supplement row even though the sentence supplies rows for `ice` and
   `cream`.
5. `--tatoeba` without `--tatoeba-version` through the host runner (`job=v020-exec-03noversion2`)
   → exit **2**; stderr ends `index_kaikki.py: error: --tatoeba requires --tatoeba-version`, and
   the `--out` database was not created.
6. A build with `--exclude-words deny.txt` (the file holds `garden`) through the host runner
   (`job=v020-exec-03deny`) → exit **0**, summary `examples[tatoeba]=12`; queried read-only,
   `SELECT count(*) FROM examples WHERE text LIKE '%garden%'` → `(0,)`, and the only two example
   texts present are `Ice cream melts quickly in summer.` and `Plants grow quickly in warm soil.`
   — both `garden` sentences are absent. The Tatoeba `params_json` carries
   `"exclude_words": "/tmp/vocabcard-exec-03/deny.txt"` and
   `"exclude_words_sha256": "796bec6fb7d25e9d5294ef3cf8bb4266753d7b0384c05118c92a2cd319016d2e"`
   (the `sha256` of the denylist file used).
7. Peak RSS per supplement, each measured on the real dump above plus the synthetic files, read
   from the builder's own summary line:

   | input | job | `peak_rss` |
   |---|---|---|
   | dump alone | `v020-exec-03plain` | 43 MiB |
   | dump + Tatoeba `.tsv` (178 bytes) | `v020-exec-03tatoeba` | 42 MiB |
   | dump + OEWN `.jsonl` (76 bytes) | `v020-exec-03oewn` | 43 MiB |
   | dump + both | `v020-exec-03r` | 43 MiB |

**Slice gates, run once at the end** (host runner): `uv run pytest -q` → exit **0**
(`job=v020-exec-03pytest rc=0`, `87 passed in 2.05s`); `uv run ruff check .` → exit **0**
(`All checks passed!`); `uv run ruff format --check .` → exit **0**
(`101 files already formatted`); `uvx --from 'reuse[charset-normalizer]' reuse lint` → exit
**1** with only the three allow-listed unused texts and 297 / 297 files carrying both SPDX
fields (`Files with copyright information: 297 / 297`, `Files with license information:
297 / 297`, every other SUMMARY criterion 0) — the R-21 allow-list gate, not a defect.

## Artifacts

No C1 artifact yet. This round's evidence is the runs recorded above; the slice's `qa` artifact
is the audit's, written with `hyper_spec.py proof` when the slice is judged.
- proof/03-qa.md - qa PASS: Independent real-dump build under the host runner reproduced the amended item 4 row for row (Plant->plant, Plants->plants not plant, planted->neither, phrase key 0 rows); 87 full-suite and 9 slice tests rc 0; reuse 297/297 both fields; ledger lexical_index reconciled.

## Residue / caveats

- **The real archives' observed keys are still owed.** No real Tatoeba or OEWN archive exists on
  this machine, so both readers are proven on synthetic files written to the documented layouts.
  Nothing here claims a real supplement was read.
- The audit's D3 (Tatoeba keeps only `eng` lines) and D7 (the 256 MiB guard also fires on the
  `.jsonl[.gz]` path) remain owed amendments, as the R-26 replan records; this round does not
  change the product and does not address them.
- The supplement test fixtures are synthetic in exactly the same sense as above; their sentence
  ids (`9000001`–`9000004`, `oewn-0001-n:0`) are fabricated and carry no external meaning.
