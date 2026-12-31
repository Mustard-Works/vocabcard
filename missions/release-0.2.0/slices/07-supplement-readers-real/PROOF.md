# PROOF - OPR.0.2.0.7 Supplement readers against the published archives

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

Range: `1db8243eefe4a947fff3f984d71b1ecde19de5dd` (Start) to this slice's build commit on
`feature/v0.2.0` (the sha is named in the handoff). The first build halted (commit `c75fcd8`,
slice `blocked`) because the staged OEWN archive's documents are not all synset maps; replan
**R-28** (`441f034`) ruled option A — classify each `.json` document by content, read the synset
documents, count and report the recognised non-synset ones — and this round implements and proves
that rule. The halt is kept below as the record of why the rule exists.

**Status: built, every proof item met.** The one both-supplement build over the staged archives
exits 0 with `oewn_documents[synset]=53 oewn_documents[entries]=27 oewn_documents[frames]=1`,
`examples[tatoeba]=203625` and `examples[oewn]=229512`.

**How the evidence was produced.** Every gate ran through this machine's host runner
(`/Users/graypouponmustard/.openrig/specs/vocabcard-hacf/bin/hacf-host.py job run --job <name> --
<command>`); the host runner records no exit code, so each `rc=` below is the status observed at
the call site. The real builds wrote outside the repository, into a fresh directory
(`/tmp/opr0207-real.GFMjKLgh/`). The archives were only read; nothing was executed from their
directories, and nothing was extracted to disk.

### Fix round 2 — a one-line `.json` input is a document, not a record stream

Audit iteration 1 (loop `~/.hacf/vocabcard-hacf/loops/hacf-loop-07-supplement-readers-real.md`)
failed mini-requirement 3's first sentence: `_opens_as_a_whole_document` treated a first line that
parsed as one JSON value as a record stream, so a compact one-line keyed document never reached
classification — a one-line entry map reported `oewn_documents[...]=0/0/0` and exited 0, and a
one-line synset document stored its row while reporting `synset=0`.

The input is now inspected as a document first: if the first line is one complete JSON value and
nothing but whitespace follows it, the whole input is one document and goes through
`oewn_document_kind`; only further content makes it a record stream. A parsed object that is the
documented `{"id": …, "examples": […]}` record shape is read as a record — the shape
mini-requirement 4 keeps unchanged, and what the two-supplement build's single-record `.jsonl`
input holds — while any other object of no recognised class still fails. The zip path, the Tatoeba
half, the association rule, the download table and the size bounds are untouched, so the
real-archive counts in this proof stand.

Observed on compact one-line inputs (builder run directly against a one-entry dump,
`--oewn-version 2026`; the same five shapes are pinned by tests):

| One-line input | rc | observed counts / message |
|---|---|---|
| entry map | 0 | `examples[oewn]=0 oewn_documents[synset]=0 oewn_documents[entries]=1 oewn_documents[frames]=0` |
| synset map | 0 | `examples[oewn]=1 oewn_documents[synset]=1 oewn_documents[entries]=0 oewn_documents[frames]=0`, row `03159292-a:0` |
| frame table | 0 | `examples[oewn]=0 oewn_documents[synset]=0 oewn_documents[entries]=0 oewn_documents[frames]=1` |
| `{"foo": 1}` | 1 | `not a recognised OEWN document` |
| two-record `.jsonl` stream | 0 | `examples[oewn]=1 oewn_documents[synset]=0 oewn_documents[entries]=0 oewn_documents[frames]=0`, row `oewn-1-n:0` |

Pinned by five added tests: `test_oewn_one_line_entry_map_document_is_classified_and_counted`,
`test_oewn_one_line_synset_document_is_classified_and_read`,
`test_oewn_one_line_frame_table_document_is_classified_and_counted`,
`test_oewn_one_line_unrecognised_document_fails_naming_it` and
`test_oewn_multi_record_jsonl_stream_still_reads_as_records`. Gates, through the host runner (which
records no exit code, so `rc=` is the status observed at the call site):
`uv run pytest tests/test_fetch_word.py -k "tatoeba or oewn or exclude or supplement"` → `30 passed,
28 deselected`, `rc=0`; `uv run pytest tests/test_fetch_word.py tests/test_schema.py` → `121 passed`,
`rc=0`; `uv run ruff check .` → `All checks passed!`, `rc=0`; `uv run ruff format --check .` →
`108 files already formatted`, `rc=0`. `git diff tests/test_fetch_word.py` is additions only: cases
11, 12, 14 and the two-supplement build's assertions are byte-identical to Start.

### The observation slice 03 owed, and where it is settled

Slice `OPR.0.2.0.3` recorded: *"The real-archive observed keys remain owed — no real Tatoeba or
OEWN archive exists on this machine, and neither the proof nor this note claims one was read."*

**Discharged here** (2026-12-31, by reading the staged files):

```
$ shasum -a 256 ~/.hacf/vocabcard-hacf/data/downloads/sentences_CC0.tar.bz2 \
    ~/.hacf/vocabcard-hacf/data/downloads/english-wordnet-2026-json.zip
e3d9c1a27edafe352f4692ec3c58802b09723aaf7585b952f5e3582c6b15e2a9  .../sentences_CC0.tar.bz2
126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597  .../english-wordnet-2026-json.zip
```

`sentences_CC0.tar.bz2` is 7,964,014 bytes; `english-wordnet-2026-json.zip` is 9,392,609 bytes.
Both digests and sizes equal the table in the slice SPEC and slice `OPR.0.2.0.4`'s audit.

**Tatoeba, as published.** The tar holds one file member, `sentences_CC0.csv` (41,878,853 bytes
uncompressed), whose lines carry **four** tab-separated fields. One whole line, read from the
archive and shown with Python's `repr` so the tabs are visible:

```
'10111314\teng\tChildren can be messy.\t2021-06-18 20:01:51\n'
```

The `date-added` value varies per line (the 15 sentences that begin `Children` alone carry
fourteen distinct dates, `2019-01-12 19:39:42` through `2024-03-07 21:04:56`). That is why the
proof contract's `LIKE '%2019-%'` predicate tests only part of the defect and the tab predicate
is the decisive one; both are reported below.

**OEWN, as published — the premise this slice was compiled against is wrong in two ways.**
`english-wordnet-2026-json.zip` has 83 zip entries: **81 files and 2 directories** (the slice's
"83 `src/yaml/*.json` files" counted the directory entries). Of the 81 files, **not every one is
a keyed synset map**. Reading every member's top level:

| Kind | Members | Shape |
|---|---|---|
| synset map | 53 `src/yaml/{adj,adv,noun,verb}.*.json` | one object keyed by synset id; values carry `definition`, `example` (singular, a list of strings), `members`, `partOfSpeech` |
| entry map | 27 `src/yaml/entries-*.json` | keyed by lemma; values are entry objects `{pos: {sense: […], pronunciation: …}}`, with no `example`/`examples` at any depth (every value walked) |
| frame table | 1 `src/yaml/frames.json` | 39 `"<frame>": "<pattern>"` string pairs, e.g. `"ditransitive": "Somebody ----s somebody something"` |

The largest member is `src/yaml/adj.all.json`, 3,502,220 bytes, and the sample synset the slice
SPEC quotes is real — from `src/yaml/adj.ppl.json`, verbatim:

```json
{"definition": ["for which vengeance has been taken"], "example": ["an avenged injury"], "ili": "i18097", "members": ["avenged"], "partOfSpeech": "a"}
```

The reader's documented and published shapes are unit-tested; the 53 synset maps parse to
**50,040 example rows**, of which **34,872** would store against the staged index's `words`
table under the same tokeniser and bounds (4–15 words) — measured in-process, read-only, over
the real archive.

### The halt, in one paragraph

The single build over both staged archives (argv in item 2 below) exits **1** with:

```
index_kaikki.py: .../english-wordnet-2026-json.zip:src/yaml/frames.json: not a JSON object of synsets
```

Mini-requirement 3 selects "Members whose name ends `.json`"; the negative space says a member the
reader cannot parse is a build failure, never a silent skip; and the slice's own decision section
says "If the build finds a member it cannot read within the stated bounds, it **stops and
reports** rather than inventing a shape." `frames.json` is such a member, so the build stopped.
The same reading makes the 27 `entries-*.json` members a second face of the same finding: they
are accepted by the current code as keyed objects and yield **zero** rows, so they are not read
as synsets either, just silently.

**Resolved by replan R-28 (`441f034`): option A adopted.** The three options the halt raised
(A — classify non-synset documents by content and count/report them; B — keep fail-fast and
narrow the archive; C — teach the entry and frame shapes) were decided by resolve as A. The
reader now classifies every keyed `.json` document (zip member or whole document) by content
alone: a **synset document** is read, a **recognised non-synset document** (entry map, frame
table) is counted by class in `oewn_documents[…]` and not read, and a document of no recognised
kind, one that does not parse, or an empty one still fails naming the member. On the staged
archive that yields `oewn_documents[synset]=53 oewn_documents[entries]=27
oewn_documents[frames]=1` and the build exits 0.

## Proof contract, item by item

1. **[x] Digests.** The `shasum -a 256` output pasted above prints both recorded digests
   (`e3d9c1a2…`, `126d2718…`), `rc=0`.
2. **[x] One both-supplement build exits 0.** The argv, exactly as run through
   `job=opr-020-7-realbuild2` (observed `rc=0`):

   ```
   python3 plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py \
     --input ~/.hacf/vocabcard-hacf/data/downloads/simple-extract.jsonl.gz \
     --edition simple --dump-date 2026-12-31 \
     --out /tmp/opr0207-real.GFMjKLgh/index.sqlite \
     --tatoeba ~/.hacf/vocabcard-hacf/data/downloads/sentences_CC0.tar.bz2 \
     --tatoeba-version tatoeba-2026-12-31 \
     --oewn ~/.hacf/vocabcard-hacf/data/downloads/english-wordnet-2026-json.zip \
     --oewn-version 2026
   ```

   stderr, both lines, in order:

   ```
   index_kaikki.py: preflight free_bytes=82788638720 required_bytes=277888964
   index_kaikki.py: senses=73204 skipped_no_gloss=8 examples[tatoeba]=203625 examples[oewn]=229512 oewn_documents[synset]=53 oewn_documents[entries]=27 oewn_documents[frames]=1 skipped_lines=0 elapsed=6.1s peak_rss=81MiB index_bytes=83456000 sha256=76fc182365e3bfdd62017e4ec6458f42678eb67f2d596cd9644da821ece0b147
   ```

   Both example counts are non-zero and the three class counts are 53/27/1, as the archive
   yields. (The pre-R-28 build of this slice exited 1 at
   `…:src/yaml/frames.json: not a JSON object of synsets`; that halt is recorded above.)
3. **[x] No tab and no `date-added` in Tatoeba text, with `children` rows pasted.** Queried on the
   completed both-supplement index, `/tmp/opr0207-real.GFMjKLgh/index.sqlite`:

   ```
   SELECT count(*) FROM examples WHERE source = 'tatoeba'
     AND (text LIKE '%' || char(9) || '%' OR text LIKE '%2019-%');
   → 0
   SELECT count(*) FROM examples WHERE text LIKE '%' || char(9) || '%';  → 0   (every source)
   SELECT word, external_id, text FROM examples WHERE source='tatoeba' AND word='children'
     ORDER BY length(text), CAST(external_id AS INTEGER), external_id LIMIT 3;
   → ('children', '10111314', 'Children can be messy.')
     ('children', '10090762', 'My cats are my children.')
     ('children', '12153690', 'War is bad for children.')
   ```

   The Tatoeba supplement holds 203,625 rows in the same build. The old reader's `children` rows
   ended in `\t<date>`; these carry the sentence alone. (The halt round also proved this half
   alone: `job=opr-020-7-tatoeba-real`, observed `rc=0`.)
4. **[x] OEWN rows pasted with `<synset>:<ordinal>` ids.** From the same completed index:

   ```
   SELECT word, external_id, substr(text, 1, 60) FROM examples WHERE source = 'oewn' ORDER BY id LIMIT 5;
   → ('she', '00001740-a:1', 'she was able to program her computer')
     ('was', '00001740-a:1', 'she was able to program her computer')
     ('able', '00001740-a:1', 'she was able to program her computer')
     ('to', '00001740-a:1', 'she was able to program her computer')
     ('program', '00001740-a:1', 'she was able to program her computer')
   ```

   `examples[oewn]=229512`; `SELECT count(*) … WHERE external_id NOT GLOB
   '[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]-[a-z]:[0-9]*'` → 0, and 26,354 distinct synset ids
   appear. The pasted synset `00001740-a` is a key of `src/yaml/adj.all.json` (verified by
   reading that member), so the rows come from a synset document — never from an entry map or the
   frame table, which the reader counts and does not read.
5. **[x] Two `sources` rows with staged digests.** From the same build:

   ```
   ('oewn', '2026', 'CC-BY-4.0',
    '126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597', 9392609,
    'Open English WordNet team and Princeton WordNet (CC BY 4.0; Princeton WordNet data under the WordNet License)')
   ('tatoeba', 'tatoeba-2026-12-31', 'CC0-1.0',
    'e3d9c1a27edafe352f4692ec3c58802b09723aaf7585b952f5e3582c6b15e2a9', 7964014,
    'Tatoeba contributors (CC0 1.0, courtesy credit)')
   ```

   Both digests and byte counts equal the staged files, and the OEWN attribution still names both
   `Open English WordNet` and `Princeton WordNet` (R-06).
6. **[x] Bounds, largest member, peak RSS.** The build ran under the unchanged bounds (256 MiB per
   document and per zip member; **no** `--allow-large-oewn`). The largest **synset** member it
   read is `src/yaml/adj.all.json`, 3,502,220 bytes; the archive is 9,392,609 bytes compressed,
   so neither needs the flag. The both-supplement pass whose class counts are pasted above
   measured `peak_rss=81MiB` and `elapsed=6.1s`.
7. **[x] Targeted tests and untouched assertions.** `job=opr-020-7-f-supptests`, observed `rc=0`:
   `uv run pytest tests/test_fetch_word.py -k "tatoeba or oewn or exclude or supplement" -q` →
   `25 passed, 28 deselected in 1.83s`. The oracle `job=opr-020-7-f-oracle`, observed `rc=0`:
   `-k "tatoeba or oewn"` → `20 passed, 33 deselected in 1.56s`. Cases 11, 12, 14 and the
   two-supplement build are byte-identical to Start `1db8243` (each function's text extracted
   from the commit and the worktree and compared).
8. **[x] Full file, schema, ruff.** All `rc=0`, observed at the call site:
   `uv run pytest tests/test_fetch_word.py -q` → `53 passed in 3.66s`
   (`job=opr-020-7-f-file2`); `uv run pytest tests/test_schema.py -q` → `63 passed in 0.56s`
   (`job=opr-020-7-f-schema`); `uv run ruff check .` → `All checks passed!`
   (`job=opr-020-7-f-ruffcheck2`); `uv run ruff format --check .` →
   `108 files already formatted` (`job=opr-020-7-f-rufffmt2`).
9. **[x] No artefact in the tree.** `git status --porcelain` lists only the two product files
   and the three script-written state files; no dump, archive, extracted member or index.
   The real builds live in `/tmp/opr0207-real.GFMjKLgh/`, outside the repository.
10. **[x] Unreadable member/line and per-member bound, tested.**
    `test_oewn_zip_member_that_does_not_parse_fails_naming_the_member` asserts exit 1 with the
    member name in stderr; `test_oewn_jsonl_bad_line_names_its_line` asserts exit 1 at
    `…:2: not JSON`; `test_oewn_zip_member_over_the_bound_is_refused` builds a 257 MiB member and
    asserts exit 2, the member name and the `--allow-large-oewn` hint. The R-28 cases add
    `test_oewn_zip_unrecognised_member_fails_naming_it` (exit 1 naming `src/yaml/odd.json`) and
    `test_oewn_whole_document_of_no_recognised_kind_fails_naming_it` (an empty and an
    unrecognised whole document, both exit 1 naming the input).
11. **[x] The owed sentence, quoted and discharged.** Quoted and answered under "The observation
    slice 03 owed" above: both archives were read on 2026-12-31, their digests and layouts are
    recorded, the Tatoeba defect the note predicted is fixed and proven, and the OEWN reader now
    reads the archive as it is actually published under R-28's content rule.

## Artifacts

- None yet. The QA artifact is the audit seat's to add.
- proof/07-qa.md - qa PASS: All eight mini-requirements re-run against 1db8243..4f34885: the five pinned one-line cases, the trailing-whitespace/pretty-printed/array attacks and a 21 MB 154,203-record stream (peak 30 MiB) behave as stated; the real both-supplement build reproduces sha256 76fc1823… with 53/27/1 and 203625/229512; licence gate 305/305 with no MISSING section.

## Residue / caveats

- **The classification is by content, and two format ambiguities remain inherent.** A whole
  `.json` input written as a single compact line is indistinguishable from a one-record JSONL
  stream, and the reader treats a line as a record (so a one-line entry map is read as a record
  and yields nothing, exactly as the replan's "a JSONL line stays a record" says). The documented
  `.json` **array** of records is read but is not one of the three counted kinds (the counts
  describe keyed documents), so an array supply reports `oewn_documents[synset]=0`.
- **The `date-added` predicate in the contract is weaker than the defect.** The fourth column's
  values are spread across 2019–2024 (fourteen distinct dates on `Children`-initial sentences
  alone), so `LIKE '%2019-%'` sees only part of the old damage; the tab predicate is the complete
  one and both return 0 on the completed index.
- **Entry maps and the frame table are counted, never read** — by R-28's rule, not by a skip.
  The counts appear in every summary line (`0` for each when no OEWN input is supplied), so no
  recognised document is dropped silently, and an unrecognised or empty one still fails the
  build naming it.
- **Nothing in `tests/fixtures/` changed.** The new cases write their own synthetic archives in
  `tmp_path`; no real member was promoted, extracted or committed. The staged archives stayed
  outside the repository and nothing was executed from their directories.
- **The halted round's commit `c75fcd8` stays in the range.** The audit judges
  `Start..<fix-round commit>`; the halt is part of the trail, and `SPEC.md`'s Replan (R-28)
  records it. The ledger and `--event executed` run in this round.
