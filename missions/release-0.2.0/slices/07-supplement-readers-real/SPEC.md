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
hacf_status: executed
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
- **OEWN** holds **83 zip entries = 81 files + 2 directories** under `src/yaml/` (largest file
  `adj.all.json`, 3,502,220 B; 46,885,778 B uncompressed). The 81 files are **three document
  kinds**, not 81 synset maps, measured by reading every member (halt row
  `qitem-20261231084157-6a3acadd`, commit `c75fcd8`):
  - **53** `src/yaml/{adj,adv,noun,verb}.*.json` — one JSON object keyed by synset id
    (`<offset>-<pos>`, e.g. `03159292-a`), whose records carry `example` (singular) as a list of
    strings and no record-level `id`, e.g.
    `{"03159292-a": {"definition": ["for which vengeance has been taken"], "example": ["an avenged injury"], "ili": "i18097", "members": ["avenged"], "partOfSpeech": "a"}, …}`.
    These parse to 50,040 example rows.
  - **27** `src/yaml/entries-*.json` — keyed by lemma, values `{pos: {sense: […], …}}`, with no
    `example`/`examples` at any depth; zero example rows.
  - **1** `src/yaml/frames.json` — 39 `"<frame>": "<pattern>"` string pairs, e.g.
    `"ditransitive": "Somebody ----s somebody something"`; not synsets.
  Reproduced this stage: `iter_oewn_examples` on that archive raises
  `BuildError: oewn:1: not JSON (Expecting value)` — the zip is read as JSONL — and even parsed, the
  keyed object yields nothing, because `oewn_example_rows` requires a record-level `id`. Against the
  current reader the both-supplement build exits 1 at `src/yaml/frames.json: not a JSON object of
  synsets`, and the 27 entry maps are accepted but yield zero rows silently.

## The one decision this slice owns

The `--download oewn` entry already ships a consumer-shaped artefact and the reader cannot read it.
**The reader learns the downloaded container; the download table is not narrowed.** Dropping the
OEWN entry would remove one of the three licence-cleared sources the person's answers cover, which
is scope this stage may not remove; teaching the reader the `.zip` stays inside the approved scope
and needs no new licence, URL or flag. No person question is raised for this slice on that account.
A `.json` document is classified by content, never by name: a **synset document** is read, a
**recognised non-synset document** (a lemma-keyed entry map or the frame table) is counted and
reported by class, and a document of no recognised kind — or one that does not parse — **stops and
reports** rather than inventing a shape or being skipped silently.

## 1. The Confidence Mandate

**Score: 9/10.** Both defects are measured on the real files, not inferred, and each fix is bounded
by what the archive actually carries: a fourth column to discard, a container to open, a record
shape to widen. Every requirement below names a test or a pasted proof line. The residue was
resolved by reading the archive whole: its 81 files are three named document kinds, so the proof now
runs the whole archive under a content-classification rule, and a member of no recognised kind — or
one that does not parse — is a stop-and-report, never a silent skip.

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
   memory is one member plus its parsed document, not the 46,885,778 B archive. Each `.json`
   **document** (a zip member or a whole `.json` input) is **classified by content, never by name**:
   - a **synset document** is a non-empty object whose every top-level key is a synset id
     (`<offset>-<pos>`, e.g. `03159292-a`) and whose every value is an object — its records are
     read;
   - a **recognised non-synset document** is counted by class and reported, never read and never an
     error: the **entry map** (a non-empty object whose every value is a non-empty object keyed
     only by part-of-speech tags `n`, `v`, `a`, `s`, `r`, optionally suffixed `-<digits>`, each
     carrying a `sense` list) and the **frame table** (a non-empty object whose every value is a
     string);
   - a member that is **neither** kind, does not parse, or is empty **fails the build naming the
     member**. The summary line reports the three counts (e.g.
     `oewn_documents[synset]=53 oewn_documents[entries]=27 oewn_documents[frames]=1`), so no member
     is skipped silently.
4. The OEWN reader accepts the **published record shape** — a JSON object keyed by synset id, whose
   record values carry `example` (also accepting `examples`) as a list of strings or example
   objects — **and** keeps the documented `{"id": …, "examples": […]}` shape working unchanged. A
   keyed **synset** object expands to one record per key, so it parses identically from a zip
   member, a whole `.json` document and a JSONL line (the classification in item 3 decides which
   documents reach this step).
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

- [x] Extend `_iter_tatoeba_lines` to three-or-four fields, discarding the fourth, and keep the
      bad-line reasons for everything else.
- [x] Add content-sniffed zip support to `iter_oewn_examples`: one sorted `src/yaml/*.json` member
      at a time, each parsed under the per-member bound and classified by content — synset
      documents read, entry maps and frame tables counted and reported, anything else named and
      failed.
- [x] Generalise `oewn_example_rows` to expand a keyed object and to read the singular `example`
      key, leaving the documented shape's behaviour identical.
- [x] Name the accepted OEWN containers in one place and assert the download table's `oewn`
      filename is one of them.
- [x] Add the cases: a four-column Tatoeba `.tsv` and the four-column archive member; a synthetic
      zip with two `src/yaml/*.json` members; a keyed whole document; a keyed JSONL line; the
      per-member bound refusal; the download/reader container agreement; a zip whose members are a
      synset map, an entry map and a frame table, proving the synset rows are stored, the other two
      counted, and an unrecognised fourth member still fails naming it.
- [x] Run the real-archive build and record digests, the summary line, the queries and peak RSS in
      `PROOF.md`.
- [x] Run the gates listed under the proof contract and hand the proof to audit.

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
- **DO NOT** turn a member or line the reader cannot parse into a silent skip. A **recognised
  non-synset document** (entry map, frame table) is counted and reported by class; a document of no
  recognised kind, one that does not parse, and a bad line without `--skip-bad-lines` are build
  failures naming the member and line. Never invent a shape and never silently skip a member that
  parses.
- **DO NOT** classify a member or document by its name, its path or the input's suffix: the kind is
  decided by the parsed document's content.

## Proof contract

- [x] `shasum -a 256` over the two staged archives (paths in the table above) prints the two
      recorded digests, pasted with the command's own output.
- [x] One builder run over the staged dump with `--tatoeba <staged tar> --tatoeba-version
      tatoeba-2026-12-31 --oewn <staged zip> --oewn-version 2026` exits 0, and the pasted summary
      line carries `examples[tatoeba]=N` and `examples[oewn]=M` both non-zero, the three document
      counts `oewn_documents[synset]=53 oewn_documents[entries]=27 oewn_documents[frames]=1` (or the
      counts the staged archive yields, named), and `elapsed`, `peak_rss` and `sha256`; the whole
      argv is pasted in the proof.
- [x] `SELECT count(*) FROM examples WHERE source = 'tatoeba' AND (text LIKE '%' || char(9) || '%'
      OR text LIKE '%2019-%')` returns 0, and three `children` rows are pasted showing clean text.
- [x] `SELECT word, external_id, substr(text, 1, 60) FROM examples WHERE source = 'oewn' ORDER BY id
      LIMIT 5` is pasted, `examples[oewn]` is non-zero, every `external_id` matches
      `<synset>:<ordinal>`, and every pasted synset id is one a synset document carries — no row
      comes from an entry map or the frame table.
- [x] The two `sources` rows from that same build are pasted and their `sha256`/`bytes` equal the
      staged digests and sizes; the OEWN `attribution` still names both `Open English WordNet` and
      `Princeton WordNet`.
- [x] The proof states the container bounds it ran under (256 MiB per member/document, no
      `--allow-large-oewn`), the largest **synset** member it read, and the measured peak RSS for
      the both-supplement pass whose class counts it pasted.
- [x] `uv run pytest tests/test_fetch_word.py -k "tatoeba or oewn or exclude or supplement"` exits
      0, and `git diff` shows cases 11, 12, 14 and the two-supplement build's assertions unchanged.
- [x] `uv run pytest tests/test_fetch_word.py` and `uv run pytest tests/test_schema.py` exit 0;
      `uv run ruff check .` and `uv run ruff format --check .` exit 0.
- [x] `git status --porcelain` shows no dump, archive, extracted member or index.
- [x] A member the reader cannot parse fails the build with the member name and line, tested; and
      the per-member bound refuses a member over 256 MiB without `--allow-large-oewn`, tested.
- [x] The proof quotes slice 03's owed sentence and states it is discharged here, with the observation
      that produced it pasted beside it.

## Replan (R-28, 2026-12-31)

The OEWN premise in `## The owed observation this slice discharges` was false, so the seed is
corrected to the archive as published. The builder read the staged zip whole, halted rather than
skipping a member (the slice's own stop rule), and recorded the measurement and three options —
halt row `qitem-20261231084157-6a3acadd` (execute, commit `c75fcd8`, slice recorded `blocked`); loop
record `~/.hacf/vocabcard-hacf/loops/hacf-loop-07-supplement-readers-real.md`, named by the current
run and not yet given a verdict because the slice stopped before audit. The measured archive holds
83 zip entries = 81 files + 2 directories, and the 81 files are three document kinds — 53 synset
maps, 27 `entries-*.json` lemma maps and one `frames.json` frame table — not 81 synset maps. Under
mini-requirement 3 as written the build therefore exited 1 at
`…/english-wordnet-2026-json.zip:src/yaml/frames.json: not a JSON object of synsets`, and proof
items 2, 4, 5 (OEWN half) and 6 were unsatisfiable whatever the build did; the 27 entry maps were
also accepted by the keyed-object reader and yielded zero rows, silently.

**Option A is adopted** — the smallest fix, and the one that keeps `--download oewn` a consumer of
the artefact it fetches: classify a `.json` document by content, read the synset documents, and
count and report the recognised non-synset documents by class instead of failing on them or
silently yielding zero. The amendments:

- **Mini-requirement 3** now states the classification rule and names the three classes: a synset
  document is a non-empty object whose every top-level key is a synset id and whose every value is
  an object; an entry map is a non-empty object whose every value is a non-empty object keyed only by
  part-of-speech tags and carrying `sense` lists; a frame table is a non-empty object whose every
  value is a string. Synset documents are read; entry maps and frame tables are counted by class and
  reported in the summary (`oewn_documents[synset|entries|frames]`); a document of no recognised
  kind, one that does not parse, or an empty one fails the build naming it. The rule applies to a
  zip member and to a whole `.json` input alike; a JSONL line stays a record.
- **The negative space** now distinguishes a recognised non-synset document (counted and reported)
  from a document of no recognised kind or one that does not parse (a build failure), and forbids
  choosing a kind from a name, path or suffix: never invent a shape, never silently skip a member
  that parses.
- **Proof items 2, 4, 5 and 6** are restated so they are satisfiable on the archive as published:
  item 2 requires the build to exit 0 and the summary to paste the three class counts; item 4
  requires non-zero OEWN rows whose synset ids come only from synset documents; item 5 reads the two
  `sources` rows from that same completed build; item 6 records the bounds and the both-supplement
  peak RSS of that build.
- **The Confidence Mandate and the measurement section** are reworded to the measured taxonomy, so
  the slice no longer asserts the false premise, and the two amended task boxes are reopened for the
  fix round.

Nothing else changes: the Tatoeba half (the fourth `date-added` column), the association rule, the
tokeniser, the denylist, the id forms, the licence constants and the download table are untouched; no
flag, URL, licence or source is added or removed; no product code is written by this replan; and no
finished slice is edited. R-27's measured claim is narrowed, not rewritten: the keyed-object shape
carrying singular `example` holds for the 53 synset documents, and the entry maps and frame table are
the two additional kinds this replan measured. Whether OEWN ingestion ships remains the owner's
morning gate; this replan only makes the reader honest about the artefact as published. Mission
trade-off log: **R-28**.

## Source material

- `missions/release-0.2.0/SPEC.md` §5.4, §5.7 (R-02), §5.9, §5.13 (R-11, R-14, R-17, R-19, R-27,
  R-28), §8
- Audit row `qitem-20261231082419-4e3fdd5a` (close-out `1098fea`) — the "new slice — recommended"
  ruling and the measured archive layouts
- Halt row `qitem-20261231084157-6a3acadd` (commit `c75fcd8`) — the measured OEWN member taxonomy
  and the option-A ruling this replan records; loop record
  `~/.hacf/vocabcard-hacf/loops/hacf-loop-07-supplement-readers-real.md` (no verdict yet)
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
