# PROOF - OPR.0.2.0.7 Supplement readers against the published archives

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

Range: `1db8243eefe4a947fff3f984d71b1ecde19de5dd` (Start) to this slice's build commit on
`feature/v0.2.0` (the sha is named in the handoff, because a commit cannot name itself).

**Status: HALTED, not handed to audit.** The Tatoeba half is proven end to end against the
staged CC0 archive. The OEWN half is implemented and unit-tested against the published shapes,
but the both-supplement build **cannot exit 0 on the archive as published**: one `.json` member
is not a synset document, and the slice's own rule for a member the reader cannot read is
"stops and reports rather than inventing a shape". The build stopped and reported, as written.
Proof items 2, 4, 5 (OEWN half) and 6 (both-supplement peak RSS) are therefore **not met**, and
the decision that unblocks them belongs to the lead (options below).

**How the evidence was produced.** Every gate ran through this machine's host runner
(`/Users/graypouponmustard/.openrig/specs/vocabcard-hacf/bin/hacf-host.py job run --job <name> --
<command>`); the host runner records no exit code, so each `rc=` below is the status observed at
the call site. The real builds wrote outside the repository, into a fresh directory
(`/tmp/opr0207-real.GFMjKLgh/`). The archives were only read; nothing was executed from their
directories, and nothing was extracted to disk.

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

**Options for the lead** (a scope call; the owner is away and this seat does not make it):

- **A — classify non-synset members by content, count and report them (smallest change).** A
  `.json` member is a synset document only when its object is non-empty and every key is a synset
  id; anything else (`frames.json`, the 27 entry maps) is counted in a new reported field rather
  than read, so nothing is silent and no shape is invented. With that rule the real build reads
  the 53 synset maps, stores 34,872 examples, and exits 0. It amends mini-requirement 3 and the
  negative space to name the "not a synset document, counted and reported" outcome, and adds no
  flag, URL or licence.
- **B — keep fail-fast and narrow the supplied archive** (a synset-only export, or an operator
  filtering step). This contradicts the slice's own "the download table is not narrowed" and
  leaves `--download oewn` fetching an artefact no build consumes, which is the defect this slice
  exists to close.
- **C — teach the reader the entry and frame documents.** Entries contribute zero examples
  (measured) and frames are sentence patterns, not examples; this is scope with no ingest, and it
  would make entry maps produce lemma-keyed `external_id`s if they ever carried examples.

## Proof contract, item by item

1. **[x] Digests.** The `shasum -a 256` output pasted above prints both recorded digests
   (`e3d9c1a2…`, `126d2718…`), `rc=0`.
2. **[ ] One both-supplement build exits 0.** **Not met.** The argv, exactly as run through
   `job=opr-020-7-realbuild rc=? at=2026-12-31T08:39:20Z` (observed `rc=1`):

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
   index_kaikki.py: preflight free_bytes=82918731776 required_bytes=277888964
   index_kaikki.py: .../english-wordnet-2026-json.zip:src/yaml/frames.json: not a JSON object of synsets
   ```

   The Tatoeba half of the same build had already ingested; the failure is the OEWN pass.
3. **[x] No tab and no `date-added` in Tatoeba text, with `children` rows pasted.** Real
   Tatoeba-only build, argv as in item 2 without `--oewn`/`--oewn-version`,
   `job=opr-020-7-tatoeba-real rc=? at=2026-12-31T08:40:09Z`, observed `rc=0`, summary:

   ```
   index_kaikki.py: senses=73204 skipped_no_gloss=8 examples[tatoeba]=203625 examples[oewn]=0 skipped_lines=0 elapsed=4.0s peak_rss=50MiB index_bytes=50278400 sha256=fa7bf110ffadddd1c4a618869216ab352f275a2b33e28f71d7737523fd8be13a
   ```

   On `/tmp/opr0207-real.GFMjKLgh/tatoeba-only.sqlite`:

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

   The old reader's `children` rows ended in `\t<date>`; these carry the sentence alone.
4. **[ ] OEWN rows pasted with `<synset>:<ordinal>` ids.** **Not met against the real archive**
   (no OEWN pass can complete, per item 2). The form is asserted instead by
   `test_oewn_zip_members_are_read_one_sorted_member_at_a_time` and
   `test_oewn_keyed_whole_document_expands_one_record_per_synset`, whose real-shape rows are
   e.g. `("avenged", "03159292-a:0", "an avenged injury that healed")`, and by the 50,040 rows
   measured above.
5. **[ ] Two `sources` rows with staged digests.** **Half met, half blocked.** The Tatoeba row,
   read from the real index:

   ```
   ('tatoeba', 'tatoeba-2026-12-31', 'e3d9c1a27edafe352f4692ec3c58802b09723aaf7585b952f5e3582c6b15e2a9',
    7964014, 'CC0-1.0', 'Tatoeba contributors (CC0 1.0, courtesy credit)')
   ```

   equals the staged file's digest and size. No OEWN `sources` row exists because no build
   completed; the attribution constant still names both `Open English WordNet` and `Princeton
   WordNet`, asserted unchanged by `test_supplement_both_sources_write_identity_rows`.
6. **[ ] Bounds, largest member, peak RSS.** **Partly met.** The builds ran under the unchanged
   bounds (256 MiB per document/whole member; **no** `--allow-large-oewn`); the largest OEWN
   member measured is 3,502,220 bytes (`src/yaml/adj.all.json`) and the archive is 9,392,609
   bytes compressed, so neither needs the flag; the Tatoeba supplement pass measured
   `peak_rss=50MiB`. There is no both-supplement `peak_rss` because that build stopped at the
   member named above.
7. **[x] Targeted tests and untouched assertions.** `job=opr-020-7-supptests rc=? at=
   2026-12-31T08:40:32Z`, observed `rc=0`:
   `uv run pytest tests/test_fetch_word.py -k "tatoeba or oewn or exclude or supplement" -q` →
   `20 passed, 28 deselected in 1.56s`. The oracle `job=opr-020-7-oracle rc=? at=
   2026-12-31T08:40:30Z`, observed `rc=0`: `-k "tatoeba or oewn"` →
   `15 passed, 33 deselected in 1.29s`. `git diff` over `tests/test_fetch_word.py` leaves
   `test_supplement_case_11_exact_token_association`, `…case_12…`, `…case_14…` and
   `test_supplement_both_sources_write_identity_rows` byte-identical (checked by extracting each
   function's text from `HEAD` and the worktree and comparing).
8. **[x] Full file, schema, ruff.** All `rc=0`, observed at the call site:
   `uv run pytest tests/test_fetch_word.py -q` → `48 passed in 3.84s`
   (`job=opr-020-7-file at=2026-12-31T08:40:24Z`); `uv run pytest tests/test_schema.py -q` →
   `63 passed in 0.57s` (`job=opr-020-7-schema`); `uv run ruff check .` → `All checks passed!`
   (`job=opr-020-7-ruffcheck`); `uv run ruff format --check .` → `108 files already formatted`
   (`job=opr-020-7-rufffmt`).
9. **[x] No artefact in the tree.** `git status --porcelain` lists only the two product files
   and the three script-written progress files; no dump, archive, extracted member or index.
   The real builds live in `/tmp/opr0207-real.GFMjKLgh/`, outside the repository.
10. **[x] Unreadable member/line and per-member bound, tested.**
    `test_oewn_zip_member_that_does_not_parse_fails_naming_the_member` asserts exit 1 with the
    member name in stderr; `test_oewn_jsonl_bad_line_names_its_line` asserts exit 1 at
    `…:2: not JSON`; `test_oewn_zip_member_over_the_bound_is_refused` builds a 257 MiB member and
    asserts exit 2, the member name and the `--allow-large-oewn` hint.
11. **[x] The owed sentence, quoted and discharged.** Quoted and answered under "The observation
    slice 03 owed" above: both archives were read on 2026-12-31, their digests and layouts are
    recorded, and the Tatoeba defect the note predicted is fixed and proven. The OEWN layout the
    note expected does not match the archive, which is the halt above — the observation is
    settled; the reader it motivated is proven for Tatoeba and blocked at the archive's third
    document kind.

## Artifacts

- None yet. The QA artifact is the audit seat's to add.

## Residue / caveats

- **The slice's OEWN premise is false and this proof cannot amend it.** The 81 files are three
  document kinds, not 81 synset maps. Proof items 2, 4, 5 and 6 stay unticked until the lead
  rules on the options above; a ruling that skips non-synset members by content is the only one
  seen here that keeps the real archive readable without removing a source, adding a flag or
  silently dropping data.
- **Entry maps are accepted but empty under the current code.** `entries-*.json` values are
  dicts, so the keyed-object reader takes them as synsets and yields zero rows (no
  `example`/`examples` at any depth). Nothing is stored wrongly, but nothing is reported either;
  whatever rule the lead picks should name these members explicitly.
- **The `date-added` predicate in the contract is weaker than the defect.** The fourth column's
  values are spread across 2019–2024, so `LIKE '%2019-%'` sees only part of the old damage; the
  tab predicate is the complete one and both return 0.
- **The ledger is not flagged and `--event executed` is not recorded.** The build stopped before
  a finished slice exists, so `ensure-node`/`hypergraph_updater.py` (skill steps 4–5) and
  `--event executed` (step 6) were not run; they run in the fix round that follows the lead's
  ruling. The slice is recorded `blocked`, and `blocked → executing` is an allowed transition.
- **Nothing in `tests/fixtures/` changed.** The new cases write their own synthetic archives in
  `tmp_path`; no real member was promoted, extracted or committed.
