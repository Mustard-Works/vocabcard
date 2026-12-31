---
id: OPR.0.2.0.7
slice: 07-supplement-readers-real
mission: release-0.2.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Make the Tatoeba and OEWN readers read the archives as they are actually published \u2014 the CC0 export's fourth column and OEWN's zipped, keyed-object JSON \u2014 proven against the staged real archives with their digests, while the exact-token association rule stays exactly as mission \u00a75.7 fixes it."
depends_on: [OPR.0.2.0.2, OPR.0.2.0.3, OPR.0.2.0.4]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: compiled
node_id: lexical_index
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py, tests/test_fetch_word.py]
hacf_oracle: [[uv, run, pytest, tests/test_fetch_word.py, "-k", "tatoeba or oewn"]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: Supplement readers against the published archives

## Intent

Make the Tatoeba and OEWN readers read the archives as they are actually published — the CC0 export's fourth column and OEWN's zipped, keyed-object JSON — proven against the staged real archives with their digests, while the exact-token association rule stays exactly as mission §5.7 fixes it.

## Covers

US6

## The owed observation this slice discharges

Slice `OPR.0.2.0.3` recorded, in its own replan note: *"The real-archive observed keys remain owed —
no real Tatoeba or OEWN archive exists on this machine, and neither the proof nor this note claims
one was read."* Slice 04's download mode then fetched the archives, and the audit of `OPR.0.2.0.4`
(`qitem-20261231082419-4e3fdd5a`, close-out `1098fea`) measured them and ruled that **no open slice
owned supplement-reader conformance**, recommending a new slice. Slice 03 is audited and finished
and is not edited; this is that new slice, and the observation is made here.

Measured on the staged files (this stage re-read them; `shasum -a 256` re-run at review):

| File | Bytes | sha256 |
|---|---|---|
| `sentences_CC0.tar.bz2` | 7,964,014 | `e3d9c1a27edafe352f4692ec3c58802b09723aaf7585b952f5e3582c6b15e2a9` |
| `english-wordnet-2026-json.zip` | 9,392,609 | `126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597` |

- **Tatoeba** holds one member, `sentences_CC0.csv`, with **four** tab-separated columns (`id`,
  `lang`, `text`, `date-added`). Reproduced this stage: `iter_tatoeba_sentences` yields
  `'Children who spend more time outdoors have a lower risk of myopia.\t2019-01-12 19:39:42'`. The
  reader splits at most twice, so every shipped example keeps `\t<date-added>` appended to its text.
- **OEWN** holds 83 members under `src/yaml/` (largest `adj.all.json`, 3,502,220 B; 46,885,778 B
  uncompressed). Each is **one JSON object keyed by synset id**, whose records carry `example`
  (singular) as a list of strings and no record-level `id`, e.g.
  `{"03159292-a": {"definition": ["for which vengeance has been taken"], "example": ["an avenged injury"], "ili": "i18097", "members": ["avenged"], "partOfSpeech": "a"}, …}`.
  Reproduced this stage: `iter_oewn_examples` on that archive raises
  `BuildError: oewn:1: not JSON (Expecting value)` — the zip is read as JSONL — and even parsed, the
  keyed object yields nothing, because `oewn_example_rows` requires a record-level `id`.

## The one decision this slice owns

The `--download oewn` entry already ships a consumer-shaped artefact and the reader cannot read it.
**The reader learns the downloaded container; the download table is not narrowed.** Dropping the
OEWN entry would remove one of the three licence-cleared sources the person's answers cover, which
is scope this stage may not remove; teaching the reader the `.zip` stays inside the approved scope
and needs no new licence, URL or flag. No person question is raised for this slice on that account.
If the build finds a member it cannot read within the stated bounds, it **stops and reports** rather
than inventing a shape.

## 1. The Confidence Mandate

**Score: 9/10.** Both defects are measured on the real files, not inferred, and each fix is bounded
by what the archive actually carries: a fourth column to discard, a container to open, a record
shape to widen. Every requirement below names a test or a pasted proof line. The residue is the one
thing this text cannot guarantee from inside itself — that all 83 OEWN members share the shape
verified on a sampled member — so the proof runs the whole archive, and a member that disagrees is
a stop-and-report, never a silent skip.

## Mini-requirements

1. Tatoeba's line parser accepts **three or four** tab-separated fields: with four, the fourth
   (`date-added`) is **discarded** and never reaches `examples.text`; with three, behaviour is
   unchanged. Any other field count, a non-decimal id or a non-UTF-8 line stays a bad line under
   R-11. Member selection (`.csv`/`.tsv`), the `eng` filter, the streaming `tar.bz2` reader and the
   stated stream bound (R-14) are unchanged.
2. On the staged CC0 archive, every text the reader yields contains no tab and no `date-added`
   value, and the sentence count is unchanged from the four-column read (nothing is dropped by the
   fix).
3. `iter_oewn_examples` accepts a **zip** archive, detected by content (`zipfile.is_zipfile`), never
   by suffix. Members whose name ends `.json` are read **one at a time, sorted by name**, so peak
   memory is one member plus its parsed document, not the 46,885,778 B archive.
4. The OEWN reader accepts the **published record shape** — a JSON object keyed by synset id, whose
   record values carry `example` (also accepting `examples`) as a list of strings or example
   objects — **and** keeps the documented `{"id": …, "examples": […]}` shape working unchanged. A
   keyed object expands to one record per key, so it parses identically from a zip member, a whole
   `.json` document and a JSONL line.
5. `external_id` remains `<synset>:<ordinal>`, ordinal being the example's position in its own
   record's list (`R-19`); the `examples` uniqueness key and the `sources` row shape are unchanged;
   a real OEWN row therefore reads e.g. `03159292-a:0`.
6. The memory bounds are unchanged in value and now stated per container: 256 MiB per document
   **and per zip member**, raised to 1 GiB only by `--allow-large-oewn`. The observed real sizes
   (largest member 3,502,220 B; archive 9,392,609 B compressed) need no flag, and the proof states
   them beside the measured peak RSS.
7. The download table and the reader agree: the `oewn` entry's `filename`
   (`english-wordnet-2026-json.zip`) is a container the reader accepts, asserted by a test, so
   `--download oewn` has a consumer and no extraction step. `--oewn-version` stays required (`R-17`)
   and no new flag is added.
8. The association rule, the tokeniser, the denylist, the id forms and the licence constants are
   **untouched** (mission §5.7, `R-02`, `R-06`, `R-13`, `R-17`). Cases 11, 12, 14 and the
   two-supplement build pass **unmodified** — the diff adds tests, it does not rewrite them.

## 3. Implementation Plan (Task List)

- [ ] Extend `_iter_tatoeba_lines` to three-or-four fields, discarding the fourth, and keep the
      bad-line reasons for everything else.
- [ ] Add content-sniffed zip support to `iter_oewn_examples`: one sorted `src/yaml/*.json` member
      at a time, each parsed under the per-member bound.
- [ ] Generalise `oewn_example_rows` to expand a keyed object and to read the singular `example`
      key, leaving the documented shape's behaviour identical.
- [ ] Name the accepted OEWN containers in one place and assert the download table's `oewn`
      filename is one of them.
- [ ] Add the cases: a four-column Tatoeba `.tsv` and the four-column archive member; a synthetic
      zip with two `src/yaml/*.json` members; a keyed whole document; a keyed JSONL line; the
      per-member bound refusal; the download/reader container agreement.
- [ ] Run the real-archive build and record digests, the summary line, the queries and peak RSS in
      `PROOF.md`.
- [ ] Run the gates listed under the proof contract and hand the proof to audit.

## 4. The Negative Space (Constraints)

- **DO NOT** change the association rule, the tokeniser, the denylist, the `examples` schema, the
  `external_id` form or any licence/attribution constant.
- **DO NOT** extract the zip to disk: no `shutil.unpack_archive`, no temporary directory, no file
  written outside `--out` and its own partial, journal and lock siblings.
- **DO NOT** pick the container from a suffix, the download table's name or the process's cwd.
- **DO NOT** load the whole archive, or more than one member at a time, into memory.
- **DO NOT** accept arbitrary extra Tatoeba columns: the fourth is `date-added` and only the fourth
  is discarded.
- **DO NOT** reopen, edit or reword slice `OPR.0.2.0.3`; its proof and its owed note stay as
  recorded, and this slice's proof is the one that discharges the note.
- **DO NOT** touch `fetch_word.py`, `deck.schema.json`, the root `SPEC.md`, `REUSE.toml`,
  `lore/**` or the ledger.
- **DO NOT** promote a real archive, an extracted member or a derived excerpt into
  `tests/fixtures/`; only the person may.
- **DO NOT** download anything in this slice; `--download` and the network path belong to slice 04,
  and the archives are staged by the operator.
- **DO NOT** turn a member or line the reader cannot parse into a silent skip: without
  `--skip-bad-lines` it is a build failure naming the member and line.

## Proof contract

- [ ] `shasum -a 256` over the two staged archives (paths in the table above) prints the two
      recorded digests, pasted with the command's own output.
- [ ] One builder run over the staged dump with `--tatoeba <staged tar> --tatoeba-version
      tatoeba-2026-12-31 --oewn <staged zip> --oewn-version 2026` exits 0, and the pasted summary
      line carries `examples[tatoeba]=N` and `examples[oewn]=M` both non-zero, with `elapsed`,
      `peak_rss` and `sha256`; the whole argv is pasted in the proof.
- [ ] `SELECT count(*) FROM examples WHERE source = 'tatoeba' AND (text LIKE '%' || char(9) || '%'
      OR text LIKE '%2019-%')` returns 0, and three `children` rows are pasted showing clean text.
- [ ] `SELECT word, external_id, substr(text, 1, 60) FROM examples WHERE source = 'oewn' ORDER BY id
      LIMIT 5` is pasted and every `external_id` matches `<synset>:<ordinal>`.
- [ ] The two `sources` rows are pasted and their `sha256`/`bytes` equal the staged digests and
      sizes; the OEWN `attribution` still names both `Open English WordNet` and `Princeton WordNet`.
- [ ] The proof states the container bounds it ran under (256 MiB per member/document, no
      `--allow-large-oewn`), the largest member it read, and the measured peak RSS for the
      supplement pass.
- [ ] `uv run pytest tests/test_fetch_word.py -k "tatoeba or oewn or exclude or supplement"` exits
      0, and `git diff` shows cases 11, 12, 14 and the two-supplement build's assertions unchanged.
- [ ] `uv run pytest tests/test_fetch_word.py` and `uv run pytest tests/test_schema.py` exit 0;
      `uv run ruff check .` and `uv run ruff format --check .` exit 0.
- [ ] `git status --porcelain` shows no dump, archive, extracted member or index.
- [ ] A member the reader cannot parse fails the build with the member name and line, tested; and
      the per-member bound refuses a member over 256 MiB without `--allow-large-oewn`, tested.
- [ ] The proof quotes slice 03's owed sentence and states it is discharged here, with the observation
      that produced it pasted beside it.

## Source material

- `missions/release-0.2.0/SPEC.md` §5.4, §5.7 (R-02), §5.9, §5.13 (R-11, R-14, R-17, R-19, R-27),
  §8
- Audit row `qitem-20261231082419-4e3fdd5a` (close-out `1098fea`) — the "new slice — recommended"
  ruling and the measured archive layouts
- Slice `OPR.0.2.0.3` `## Replan (R-26)` — the owed real-archive observation this slice discharges
- `DATA_ATTRIBUTION.md` — the Tatoeba CC0 and OEWN two-party obligations

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- OPR.0.2.0.2
- OPR.0.2.0.3
- OPR.0.2.0.4
