---
intent: 'Build a deterministic offline lexical index from a kaikki.org Wiktextract JSONL dump plus Tatoeba and OEWN example fallbacks, and a lookup that returns candidate senses with complete, schema-ready provenance.'
hacf_schema: 1
hacf_type: SuperPRD
hacf_status: draft
lore_refs: []
---

# SuperPRD: v0.2.0 — Offline Lexical Index & Fallback Ingestion

> **Revision log — read this before the report.**
> `d241376` is the revision the red team reviewed (`52667f6`, 24 findings). **This revision
> post-dates that report.** At 2026-12-31T07:12Z the person answered the two calls the reviewed
> draft left open (row `qitem-20261231070919-2a75362c8b16581c`): `input-delivery: "b"` — an explicit
> `--download` step on the indexer — and `index-location: "b"` — a gitignored in-repo `.cache/`.
> What changed, and nothing else: §2's raised-questions paragraph and §2.1 now quote the answers;
> §3 and §5.2 make `--download` and the `.gitignore` rule part of the version; §5.4 gains the
> download contract; §5.8 adds `urllib.request`/`hashlib`; §5.9 fixes residency at `.cache/`; §5.10
> and §5.11 turn A2 from conditional to definite; §6, §7, §8 gain the download and cache risks and
> metrics; §4 gains US9. **P1 and P2 are untouched and still open.** Findings in the report that
> cite §2.1 item 2 ("never opens a socket"), conditional A2, or the index's location are decided by
> these answers; every other finding stands against unchanged text.

> **Stage status.** Architect's draft for `/hyper-redteam`. Scope is **v0.2.0 only**; v0.3.0
> onward appears as context, never as scope. Two person calls are recorded as **pending** and are
> not guessed anywhere below (§2). The lore graph holds 15 PROPOSED nodes and zero CANON nodes, so
> `lore_refs` is empty and nothing is cited as binding.

## 1. Introduction & Goals

**Problem.** v0.1.0 validates `deck.yaml` but produces no lexical content: every definition and
example sentence in a deck is typed by hand or invented by an agent. A deck that passes validation
today can still carry a fabricated definition. The pipeline's one missing capability before it can
be trusted is a dictionary it owns locally.

**Solution.** Two scripts and one test module:

1. `index_kaikki.py` reads a kaikki.org Wiktextract JSONL dump (optionally gzipped) and builds one
   local SQLite index of senses, plus word-keyed example tables for the Tatoeba CC0 and Open
   English WordNet 2026 fallbacks.
2. `fetch_word.py` reads that index and prints the candidate senses for one word as JSON, each
   carrying definition provenance (source, dump date, URL, licence) and one selected example
   carrying its own source, id and licence, or `needs_agent_draft: true` when the chain is empty.

**What this unlocks.** v0.3.0's ranker (`disambiguate.py`) gets a deterministic candidate set to
rank; v0.5.0's `vocab-fetch` skill gets a single JSON contract to copy into
`cards[i].provenance`; v0.4.0's attribution footer gets real, per-card licence strings.

**Audience.** The immediate consumer is another script (v0.3.0), then the skill chain (v0.5.0).
The human user runs `index_kaikki.py` once per dump and `fetch_word.py` rarely by hand.

## 2. Confidence Mandate

**Confidence in the documented plan: 7 of 10.** The contracts, file inventory, error behaviour and
test list are specified precisely enough to build against. The two missing points are not design
gaps — they are person-owned calls that decide whether the kaikki path may be exercised at all.

**Settled and sourced — not reopened:**

- Python **3.10+**, `uv` + `pyproject.toml` + committed `uv.lock`, every gate via `uv run`
  (mission `OPR.0.1.0` §5.11, person rows `qitem-20261231014616-53f8108615169fd7` and
  `qitem-20261231021010-7e84abba55f52bb5`).
- Ingestion uses the **Python standard library only** (`json`, `sqlite3`, `gzip`, `bz2`, `zipfile`,
  `tempfile`, `pathlib`); **no vendored `wiktextract`**; **no live Wikimedia API for batch builds**.
- Tatoeba (CC0-1.0), Open English WordNet (CC-BY-4.0) and Wiktionary (CC-BY-SA-4.0) licences are
  recorded with source URL and check date in `DATA_ATTRIBUTION.md`; those three are usable now.
- The deck provenance contract already exists: `cards[i].provenance` in
  `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json`. v0.2.0 must produce values that
  validate against it unchanged — no schema change in this version.

**Open, person-owned — the design is written to be valid under every answer:**

| # | Question | Live row | What each answer changes |
|---|---|---|---|
| P1 | Which dump is ingested — Simple English (36.2 MB raw / 4.5 MB gzipped) or full English (24.8 GB / 2.9 GB), and may ingestion be wordlist-filtered? | `qitem-20261231070722-e98b036d505d83f7` | Which dump the proof is run on; whether `--words` is mandatory in the documented workflow. The code is identical either way. |
| P2 | How is kaikki.org's **unstated** licence treated — CC-BY-SA 4.0 by provenance, hold off, or local-never-committed with nothing asserted? | same row | Whether the kaikki parser may be verified against a real dump at all, and what `definition_license` contains. Until answered, the kaikki path is built against the documented schema and **proven only on synthetic fixtures**. |

**Answered by the person in this stage** — row `qitem-20261231070919-2a75362c8b16581c`, answered
2026-12-31T07:12Z by `tj@external` through the Slack decision buttons:

- `input-delivery: "b"` — *"v0.2.0: how should the kaikki / Tatoeba / OEWN archives reach this
  machine?: Add an explicit --download step to the indexer"*.
- `index-location: "b"` — *"v0.2.0: where should the built SQLite index live?: A gitignored
  directory inside the repo, e.g. .cache/"*.

**Both answers override this stage's recommendation, and both are now scope.** Neither is
licence-bearing, so neither touches P2: `--download` is an explicit **build-time** step, and using
it for kaikki still waits on P2, while Tatoeba (CC0-1.0) and OEWN (CC-BY-4.0) may be fetched now
(§5.4). The repo-local index makes the `.gitignore` rule part of the version rather than a
contingency (§5.9, A2).

### 2.1 What is still unanswered after this stage

**P1 and P2 only** — the dump choice and the kaikki licence, row
`qitem-20261231070722-e98b036d505d83f7`. Every other call this stage needed has been answered.

## 3. Scope

### In scope — v0.2.0 only

- `plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py` — the index builder (§5.3, §5.4).
- `plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py` — the lookup and fallback chain
  (§5.5, §5.6).
- `tests/test_fetch_word.py` — the contract tests, inline data only (§5.7).
- `--download` on the indexer: an explicit, build-time fetch of one named source into the local
  cache (§5.4) — the person's `input-delivery: "b"`.
- `[tool.pytest.ini_options] testpaths = ["tests"]` added to `pyproject.toml` (§5.10, A1).
- `.gitignore` entry for `.cache/`, the person's chosen index directory (§5.9, A2) — no longer a
  contingency.
- A derived-index row in `DATA_ATTRIBUTION.md` (A3), **still conditional on P2**: it would have to
  name a licence the person has not yet chosen.

### Out of scope

- **Sense ranking for a grade band** (`disambiguate.py`, `lint.py`, `approval_hash.py`) — v0.3.0.
  `fetch_word.py` returns candidates in a deterministic *document* order and makes no
  appropriateness claim.
- **All rendering, fonts, PDFs, fit reports** — v0.4.0.
- **The 7-skill chain and `vocab-core/SKILL.md`** — v0.5.0. Nothing here is wrapped in a skill.
- **Starter decks, wordlists, `examples/` content** — v0.6.0.
- **CI, `THIRD_PARTY.md`, README, CHANGELOG, release tags** — v1.0.0.
- **Any network call at runtime**, in either script or in the tests.
- **Committing any dump, archive or built index.** Inputs stay outside version control; the index
  is derived data (§5.9).
- **A JSON deck format, a Typst renderer, a live-API bulk path** — graveyard decisions.
- **Any `missions/`, slice, ledger or lore write.** The ledger's new nodes are execute/audit's work.

## 4. User Stories (Atomic)

| ID | User story | Acceptance criteria | Priority |
|---|---|---|---|
| US1 | As the pipeline, I want an index built from the dump so deck builds never touch the network. | `python3 index_kaikki.py --input <path> --edition simple --dump-date 2026-12-01 --out <db>` exits 0 and the DB holds one `senses` row per (word, edition, pos, etymology, sense) in the dump, with `glosses_json`, `tags_json`, `examples_json` and `dump_date`. | P0 |
| US2 | As a maintainer, I want the same input to produce the same index, so a rebuild is auditable. | Two builds of the same input into two paths yield identical logical content (`SELECT … ORDER BY` dumps compare equal); a rebuild into an existing path replaces it atomically and a failed build leaves the previous file untouched. | P0 |
| US3 | As the v0.5.0 fetch skill, I want one word's candidate senses as JSON with every provenance field the deck schema requires. | `fetch_word.py --word plant --db <db>` prints one JSON document; every candidate carries `definition.{source,dump_date,url,license}` and `example.{source,id,license,modified,modifications}` or `needs_agent_draft: true`; the values drop into `cards[i].provenance` without translation. | P0 |
| US4 | As a deck author, I want an example when the dump has none. | The chain is dump example → Tatoeba CC0 → OEWN 2026 → `needs_agent_draft: true`; the selected example names its own source, id and licence; a candidate never reports a source it did not read. | P0 |
| US5 | As an operator, I want a corrupted or foreign DB to fail loudly, not return nonsense. | Fetching from a missing file, a non-SQLite file, or a DB whose `PRAGMA user_version` is not 1 exits 1 with one stderr line naming the problem; a word with no senses exits **0** with `found: false` and `candidates: []`. | P0 |
| US6 | As a maintainer, I want the inputs optional and composable. | The index builds with the dump alone (supplement tables empty, fetch falls through to `needs_agent_draft`), with the dump plus either supplement, or with all three; each source's presence, version and licence is recorded in `sources`. | P1 |
| US7 | As a maintainer, I want the contract proved without any real data checked in. | `uv run pytest tests/test_fetch_word.py` passes with every input written inline into `tmp_path`; the suite reads no fixture directory and commits no sample dump. | P0 |
| US8 | As the person, I want the real-data claim gated on my licence answer. | The 20-word end-to-end check runs only when `VOCABCARD_INDEX` names a built index; otherwise it skips with a reason naming P1/P2. Its result is recorded in the proof, not asserted in advance. | P0 |
| US9 | As the person, I want the indexer to fetch the archives itself rather than me hunting URLs. | `--download tatoeba` and `--download oewn` stream into `.cache/downloads/`, print `url`, `bytes` and `sha256`, and never build; `--download kaikki` refuses while its licence entry is null; no build ever opens a socket. | P0 |

## 5. Technical Specifications

### 5.1 Starting point (measured, not assumed)

- **Ledger:** six nodes (`vocabcard`, `plugin_manifests`, `deck_schema`, `deck_validator`,
  `project_dependencies`, `reuse_licensing`) and one edge, `deck_validator → deck_schema`.
  `deck_schema` and `deck_validator` are `needs_review` because their edge was read by an LLM
  (code-graph backend `none`); that is not measured structure and this draft does not rely on it.
- **Blast radius, measured:** `python3 .agents/scripts/hyper_ledger.py impact --files
  plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py,plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py,tests/test_fetch_word.py`
  → `nodes: ["deck_validator"]`, `blast_radius: ["deck_validator"]`, `unmapped: []`. Both new
  scripts and the new test currently resolve to **`deck_validator`** because its `files:` glob is
  `plugins/vocabcard/skills/vocab-core/scripts/**` plus `tests/**`. That is a glob artefact, not a
  design claim: execute must add nodes (`lexical_index`, `word_lookup`) through the ledger writer
  and shrink `deck_validator`'s glob to `validate.py`, or the graph will keep reporting a false
  dependency. `impact --nodes deck_validator,vocabcard` → `["deck_validator", "vocabcard"]`.
- **Gate mode:** `python3 .agents/scripts/hyper_gates.py mode` → `interactive`.
- **Lore:** 15 PROPOSED nodes, 0 CANON, none `binding: true`. Context only.
- **What exists to build on:** `validate.py` (path-imported by its test), `deck.schema.json`, the
  committed `uv.lock`, and `DATA_ATTRIBUTION.md` with the three data-licence checks dated
  2026-12-31. No `fetch_word.py`, no `index_kaikki.py`, no test for either, no cache directory.

### 5.2 File inventory (exactly what v0.2.0 creates)

| Path | Purpose |
|---|---|
| `plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py` | Builds the SQLite index (§5.3, §5.4) |
| `plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py` | Looks up one word and applies the fallback chain (§5.5, §5.6) |
| `tests/test_fetch_word.py` | Contract tests, inline data only (§5.7) |
| `pyproject.toml` *(edit)* | Adds `[tool.pytest.ini_options] testpaths = ["tests"]` (A1) |
| `.gitignore` *(edit)* | Adds `.cache/`, the person's chosen index directory (A2) |

`DATA_ATTRIBUTION.md` (A3) is a **conditional** edit, waiting on P2. Creating any other product
file is a scope violation.

### 5.3 Index contract

One SQLite file, `PRAGMA user_version = 1`, written in one transaction and replaced atomically.

```sql
CREATE TABLE sources (
  source   TEXT PRIMARY KEY,   -- 'kaikki' | 'tatoeba' | 'oewn'
  edition  TEXT,               -- 'simple-enwiktionary' | 'enwiktionary' | NULL for supplements
  version  TEXT NOT NULL,      -- dump date, release label or archive name
  license  TEXT NOT NULL,      -- 'CC-BY-SA-4.0' | 'CC0-1.0' | 'CC-BY-4.0'
  origin   TEXT NOT NULL,      -- the input path exactly as given
  filter   TEXT                -- the --words path if filtered, else NULL
);

CREATE TABLE senses (
  id                INTEGER PRIMARY KEY,
  word              TEXT NOT NULL,   -- casefolded lookup key
  word_display      TEXT NOT NULL,   -- the dump's own spelling
  source_edition    TEXT NOT NULL,   -- 'simple-enwiktionary' | 'enwiktionary'
  pos               TEXT NOT NULL,
  etymology_number  INTEGER,         -- NULL when the dump gives none
  sense_index       INTEGER NOT NULL,
  glosses_json      TEXT NOT NULL,   -- JSON array of strings, order preserved
  tags_json         TEXT NOT NULL,   -- JSON array of strings, order preserved
  examples_json     TEXT NOT NULL,   -- JSON array of the dump's own example objects
  dump_date         TEXT NOT NULL,   -- YYYY-MM-DD, from --dump-date
  UNIQUE (word, source_edition, pos, etymology_number, sense_index)
);
CREATE INDEX senses_by_word ON senses (word, source_edition);

CREATE TABLE examples (
  id           INTEGER PRIMARY KEY,
  word         TEXT NOT NULL,        -- casefolded lookup key
  source       TEXT NOT NULL,        -- 'tatoeba' | 'oewn'
  external_id  TEXT,                 -- Tatoeba sentence id / OEWN synset id
  text         TEXT NOT NULL,
  license      TEXT NOT NULL,
  UNIQUE (source, external_id, word)
);
CREATE INDEX examples_by_word ON examples (word, source);
```

- **`etymology_number` is in the key deliberately.** English Wiktionary carries several etymology
  sections for one word; Wiktextract emits each as its own entry with sense indices restarting at
  zero. Without it, `bank` (noun, river) and `bank` (noun, money) collide and the second is lost.
  The column's presence in the dump is to be confirmed against a real dump once P2 allows it; if the
  field is absent the column stays `NULL` and uniqueness holds on the remaining four columns.
- **No wall-clock, no random, no absolute-path leakage into content** except `sources.origin`, which
  records the input path on purpose. `built_at` is deliberately absent so that determinism is
  testable by content.
- **`examples` only holds sentences worth putting on a card**: a sentence is indexed only when its
  whitespace-token count is within `--min-example-words` (default 4) and `--max-example-words`
  (default 15). Both bounds are recorded in `sources.version`'s neighbours via a
  `PRAGMA user_version`-safe addition only if the red team asks for it; by default they are CLI
  flags with documented defaults, so a rebuild with other bounds is a different index and the
  documented default is what the proof uses.
- **Size discipline.** `examples` rows are created only for words that appear as a `senses.word`
  (there is no fallback for a word with no definition), and only within the length bounds, so the
  table is bounded by the sentence corpus that could ever be selected.

### 5.4 `index_kaikki.py` contract

```
python3 plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py \
    --input <path.jsonl[.gz]> --edition <simple|full> --dump-date <YYYY-MM-DD> --out <cache.sqlite> \
    [--words <wordlist.txt>] \
    [--tatoeba <sentences_CC0.tar.bz2|.tsv>] [--tatoeba-version <label>] \
    [--oewn <english-wordnet-2026-json.zip|.json>] [--oewn-version <label>] \
    [--min-example-words 4] [--max-example-words 15] [--batch 5000]

python3 plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py \
    --download <kaikki|tatoeba|oewn> [--download-to .cache/downloads] [--force]
```

- **Input compression is sniffed, not trusted:** the first two bytes `1f 8b` mean gzip, `42 5a 68`
  mean bzip2, anything else is read as plain UTF-8. A suffix never decides the parser.
- **Streaming and bounded memory:** one line at a time, `json.loads` per line, `executemany` in
  batches of `--batch`. Peak RSS must stay under 512 MiB on the full English dump; the proof
  records the measured figure and the dump it was measured on.
- **Malformed input fails the build**, not the row: the first unparsable line prints
  `index_kaikki.py: <input>:<line>: <reason>` to stderr and exits 1. A partially written index is
  never published.
- **Atomic publish:** build into `<out>.partial` in the same directory, `os.replace` onto `--out`
  on success, delete the partial on any failure. Re-running over a good index is safe.
- **Exit codes:** 0 built; 1 input, parse or database failure; 2 usage error.
- **`--dump-date`** is operator-supplied and validated as a real calendar date; it is the only
  source of the dump date, because the extraction carries none.
- **`--words`** is optional and, when given, keeps only senses whose casefolded word is listed.
  Whether the *documented workflow* requires it is P1's answer, not this stage's call. The flag
  exists either way and its use is recorded in `sources.filter`.
- **`--tatoeba` / `--oewn`** are optional; omitting them leaves those tables empty and is not an
  error (US6). Their archive formats are read under licences already confirmed in
  `DATA_ATTRIBUTION.md`; the builder records the observed container layout in the proof rather than
  asserting it here.
- **`--download <source>` is an explicit, separate build-time step** (the person's answer), never a
  side effect of a build. It fetches that one source's archive into `--download-to` (default
  `<repo>/.cache/downloads/`), prints exactly one JSON line
  `{"source","url","path","bytes","sha256"}` and exits; it builds nothing. Rules:
  - **One URL table, read from the landing page at implementation time.** No URL is invented here;
    each entry records its source URL, the date it was read, and the licence. A source whose table
    entry has `license: null` is **refused** with a stderr line naming the open person question —
    this is how kaikki stays unsent until P2 is answered, without this stage pre-judging the
    answer. Tatoeba (CC0-1.0) and OEWN (CC-BY-4.0) are recorded non-null in `DATA_ATTRIBUTION.md`
    and may be fetched now.
  - The fetch follows no redirect off the recorded host, uses a plain, identifying `User-Agent`,
    and applies a total timeout and a size ceiling. It never runs in a test.
  - `--force` is required to replace an archive already on disk; without it the existing file is
    kept and its hash printed.
  - `--download` and `--input` are mutually exclusive; a build never opens a socket.
  - Because Tatoeba's and kaikki's archives are large, the download is streamed to a `.partial`
    file and replaced atomically, as the index is.
- **`--edition`** maps to `simple-enwiktionary` / `enwiktionary` exactly as the handoff spells them.

### 5.5 `fetch_word.py` contract

```
python3 plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py \
    --word <word> --db <cache.sqlite> [--edition <simple|full|any>] [--limit <n>]
```

- **Lookup key:** `word.strip().casefold()`, exact match only. No stemming, no fuzzy match, no
  morphological reduction — those are v0.3.0's business and inventing them here would pre-empt it.
- **Deterministic document order:** `ORDER BY source_edition, pos, etymology_number, sense_index`
  (NULLs first). This is *document order*, explicitly not a ranking: v0.3.0 ranks. `--limit 0`
  (default) returns every candidate.
- **Output:** one JSON document on stdout, UTF-8, `sort_keys=True`, trailing newline, no other text.
  Failures go to stderr only.
- **Exit codes:** 0 for any successful read, **including a word with no senses** (`found: false`);
  1 when the index is missing, is not SQLite, or carries a `user_version` this build does not
  understand; 2 for usage errors.

```json
{
  "schema": "vocabcard.fetch/v1",
  "word": "plant",
  "found": true,
  "index": {"path": "<as given>", "edition": "simple-enwiktionary", "dump_date": "2026-12-01"},
  "candidates": [
    {
      "word": "plant",
      "pos": "noun",
      "etymology_number": null,
      "sense_index": 0,
      "edition": "simple-enwiktionary",
      "glosses": ["Any of various organisms that grow in soil or water."],
      "tags": [],
      "definition": {
        "text": "Any of various organisms that grow in soil or water.",
        "source": "kaikki.org Wiktextract (simple-enwiktionary)",
        "dump_date": "2026-12-01",
        "url": "https://en.wiktionary.org/wiki/plant",
        "license": "CC-BY-SA-4.0"
      },
      "example": {
        "text": "The plant needs water.",
        "source": "tatoeba-cc0",
        "id": "12345",
        "license": "CC0-1.0",
        "modified": false,
        "modifications": ""
      },
      "needs_agent_draft": false
    }
  ]
}
```

### 5.6 The fallback chain, exactly

For each candidate sense, in this order, first hit wins:

1. **Dump example** — the first element of `examples_json` whose `text` is a non-empty string, in
   the dump's own order. `example.source = "wiktionary"`, `example.id = null`,
   `example.license = "CC-BY-SA-4.0"`.
2. **Tatoeba CC0** — rows in `examples` with `source = 'tatoeba'` for the casefolded word, ordered
   `length(text) ASC, external_id ASC`, first row. `example.source = "tatoeba-cc0"`,
   `example.id = external_id`, `example.license = "CC0-1.0"`.
3. **OEWN 2026** — same shape, `source = 'oewn'`, ordered `external_id ASC`. `example.source =
   "oewn-2026"`, `example.license = "CC-BY-4.0"`.
4. **Nothing** — `example: null`, `needs_agent_draft: true`. v0.2.0 never drafts text; it only
   signals. Drafting and the `agent_draft` flag are v0.5.0's, gated by
   `source_policy.allow_agent_draft_examples`.

`modified` is always `false` and `modifications` always `""` in v0.2.0: nothing rewrites text. A
later rewriting step must set both, and v0.3.0's lint will hold it to that.

**Definition provenance** (`definition.*`) is filled from `senses` and `sources`:
`source` is `<the kaikki source description> (<edition>)`, `dump_date` from the row, `url`
`https://en.wiktionary.org/wiki/<percent-encoded word_display>` (https, satisfying the schema's
`^https://` pattern), `license` from `sources.license` for the kaikki row. `text` is
`glosses_json[0]`, or `""` when the gloss array is empty — an empty gloss is a fact about the dump,
not something to paper over.

**Mapping to the deck.** v0.5.0 copies `definition.{source,dump_date,url,license}` to
`provenance.definition_*` and `example.{source,id,license,modified,modifications}` to
`provenance.example_*`. Names are chosen to make that copy mechanical, and `deck.schema.json` is
unchanged by this version.

### 5.7 Test plan (`tests/test_fetch_word.py`)

Every case builds its own JSONL / TSV / JSON in `tmp_path` and calls the scripts as processes
(`subprocess.run([sys.executable, script, …])`, asserting exit code and stream contents). No
fixture directory is read or written; nothing lands in `tests/fixtures/` or
`tests/candidate_outputs/`. The scripts are imported by path where a function-level test is clearer,
as `tests/test_schema.py` already does for `validate.py`.

| # | Case | Expectation |
|---|---|---|
| 1 | Build from a three-entry synthetic JSONL | Rows, casefolded keys, display spelling, arrays preserved in order |
| 2 | Same JSONL gzipped | Identical index content; sniffing ignores a `.jsonl` suffix |
| 3 | Malformed line 2 of 3 | Exit 1, stderr names file and line, `--out` not created |
| 4 | Failed build over an existing index | Previous file byte-identical afterwards |
| 5 | Rebuild same input twice | Logical content equal |
| 6 | Two entries, same word + pos, different etymology | Both retained as separate candidates |
| 7 | `--words` list of two words | Only those senses indexed; `sources.filter` set |
| 8 | Missing `--dump-date` | Exit 2, argparse message on stderr |
| 9 | Fetch a word with one sense, dump example present | `example.source == "wiktionary"`, `id` null |
| 10 | Same, no dump example, Tatoeba rows present | Shortest Tatoeba sentence selected, id ascending on ties |
| 11 | Same, no dump example, no Tatoeba, OEWN present | `example.source == "oewn-2026"` |
| 12 | Same, nothing anywhere | `example` null, `needs_agent_draft` true |
| 13 | Fetch a word absent from the index | Exit 0, `found` false, `candidates` empty |
| 14 | `--edition simple` over an index holding both editions | Only simple rows returned |
| 15 | Missing DB, non-SQLite file, `user_version = 99` | Exit 1, one stderr line each |
| 16 | Sentences of 2 and of 40 words with `--max-example-words 15` | Neither indexed |
| 17 | Provenance completeness (parametrised over all four chain outcomes) | Every deck-required field non-empty except a legitimately null `example_id` |
| 18 | JSON document shape | `schema`, `index`, `candidates` present; `sort_keys` and trailing newline hold |
| 19 | **20-word check** (k-2 → gre spread), `pytest.mark.skipif` unless `VOCABCARD_INDEX` is set | Every record carries source, dump date, URL and licence. Skips with a reason naming P1/P2. |
| 20 | `--download kaikki` while its table entry has `license: null` | Exit 1, one stderr line naming the open person question; nothing written |
| 21 | `--download tatoeba` paired with `--input`, and a build with `--download` present | Exit 2 each; no socket is opened (the test makes `socket.socket` raise) |

The 20-word list is written inline in the test module with its grade band per word, so the check is
reproducible without a fixture, and the proof quotes the index it ran against.

### 5.8 Dependencies

No new dependency. `sqlite3` (stdlib, version varies by interpreter — hence content-level, not
byte-level, determinism), `gzip`, `bz2`, `zipfile`, `json`, `tarfile`, `pathlib`, `shutil`,
`subprocess`, and for the download step only `urllib.request` and `hashlib`. `pytest` is already a
dev dependency. `jsonschema` and `ruamel.yaml` are untouched by this version. The download uses
the standard library deliberately: adding an HTTP client package for one build-time fetch would
widen the licence surface for no gain.

### 5.9 Runtime, permissions and data residency

- **No network in a build, a fetch or a test.** The one network path in this version is the explicit
  `--download` command (§5.4); `--input`, `--db` and the tests all read local paths.
- **One actor:** the local user. No auth, no service, no daemon. The only security boundary is the
  filesystem: the index is user-owned, and a malformed input must not be able to write outside
  `--out` (the partial file is created beside it, never in a temp dir the user did not name).
- **No secret** is read or written. Input paths are recorded in `sources.origin`; that is a
  provenance record, not a credential.
- **Residency — decided:** the person chose a **repo-local, gitignored cache** at `.cache/` in the
  repository root: `.cache/downloads/` for archives, `.cache/*.sqlite` for built indexes. Nothing
  there is ever committed (`.gitignore` entry A2), because dumps and archives are third-party data
  and the index is a *derived* work of Wiktionary content, i.e. CC-BY-SA 4.0 at best. Both CLIs
  still require an explicit path argument, so no code default silently places data anywhere; the
  documented workflow uses `.cache/` because the person asked for it.

### 5.10 Execution checklist (ordered; execute runs it top to bottom)

- [ ] 1. Add `[tool.pytest.ini_options] testpaths = ["tests"]` to `pyproject.toml` (A1). Rationale:
      today pytest collects from the repo root, which can wander into `.agents/`; the OPR.0.1.0
      debt (§5.12 item 3) requires a glob covering both `tests/*.py` and `tests/unit/*.py`. Add
      `.cache/` to `.gitignore` (A2) in the same edit.
- [ ] 2. Write `index_kaikki.py`: CLI (build and `--download` forms), sniffed reader, streaming
      parse, schema above, atomic publish, bounded memory, the licence table for the download step.
- [ ] 3. Write `fetch_word.py`: lookup, document order, fallback chain, JSON document, exit codes.
- [ ] 4. Write `tests/test_fetch_word.py`, cases 1–18 and 20–21.
- [ ] 5. Run `uv run pytest tests/test_fetch_word.py` and `uv run pytest tests/test_schema.py`, then
      `uv run ruff check .` and `uv run ruff format --check .`; all exit 0.
- [ ] 6. Add case 19 and run it **only if P1 and P2 are answered and a dump is on disk**; record the
      index, the dump and the output in the proof.
- [ ] 7. Ledger: `ensure-node` `lexical_index` and `word_lookup`, narrow `deck_validator`'s glob to
      `validate.py` (execute/audit's call, not this draft's).
- [ ] 8. Apply A3 only if P2 is answered; if P2 says "hold off", nothing in the kaikki path is
      exercised and the version ships with the supplement path and the tests proved.

### 5.11 Owed amendments and carry-forwards

- **A1 — `pyproject.toml`:** `[tool.pytest.ini_options] testpaths = ["tests"]` (this version).
- **A2 — `.gitignore`:** add `.cache/` (this version). The person chose a repo-local index; the
  ignore rule is what keeps a multi-GB third-party blob and its derivative out of the history.
- **A3 — `DATA_ATTRIBUTION.md`, conditional on P2:** add the derived SQLite index to the "What this
  repository holds" table as *never committed, derived, local cache*, with the licence the person
  chooses in P2. Do not assert a licence the person has not chosen. Add the archive-download
  provenance line (source URL, read date) for Tatoeba and OEWN now, which are already recorded.
- **A4 — `SPEC.md` §5.4 (scribe):** the index column list gains `etymology_number` and
  `sense_index`, and the `sources` and `examples` tables are named; §5.2's tree gains
  `tests/test_fetch_word.py` is already correct.
- **Carry-forward (v0.3.0):** ranking, POS selection and morphological matching all live there; this
  version deliberately returns document order.

## 6. Negative Constraints

- **DO NOT** guess either pending answer: no `definition_license` value is hard-coded for kaikki,
  and no default dump, edition or filter is chosen for the person.
- **DO NOT** vendor `wiktextract`, import it, or add it to `pyproject.toml`/`uv.lock`.
- **DO NOT** make a network call during a build, a fetch or a test — not even a HEAD request for a
  dump. The only network verb in this version is the explicit `--download` command, and it builds
  nothing.
- **DO NOT** fetch a source whose licence-table entry is `null`, and **DO NOT** fill that entry in
  to make a download work. A null entry is how the open person question is represented in code.
- **DO NOT** commit `.cache/`, weaken its ignore rule, or `git add -f` anything under it.
- **DO NOT** commit a dump, an archive, or a built index; they are CC-BY-SA 4.0 derivative data at
  best and unlicensed at worst.
- **DO NOT** read the kaikki dump, or any third-party data whose licence is unconfirmed, before P2
  is answered. Documentation and the landing page only.
- **DO NOT** read `Eta-Partners/tuckcard`; its licence is unconfirmed.
- **DO NOT** ingest GCIDE v0.54, any GPL/AGPL/LGPL dataset, or any proprietary prep list.
- **DO NOT** rank, filter by grade band, or otherwise claim a sense is age-appropriate — v0.3.0 owns
  that, and a claim made here would be unaccountable.
- **DO NOT** generate example text. `needs_agent_draft` is a signal; drafting is v0.5.0's.
- **DO NOT** return a source string for an example read from nowhere. If the chain is empty, the
  answer is `null`, never `"unknown"`.
- **DO NOT** change `deck.schema.json` in this version; additive-optional is the compatibility
  policy and nothing here needs it.
- **DO NOT** let a failed build replace or delete a previously good index.
- **DO NOT** write outside `--out` (and its sibling partial file), or into `spec/`, `missions/`,
  `tests/fixtures/` or `tests/candidate_outputs/`.

## 7. Risks & Mitigation

| Risk | Impact | Mitigation |
|---|---|---|
| **P2 answered "hold off"** | The kaikki parser cannot be verified against real data; the 20-word proof cannot run. | Everything else (supplements, contracts, 18 tests) still ships and is provable; case 19 skips with a reason; the draft's shape survives a reversal. |
| **P1 answered "full dump, 2.9 GB"** | Long build; a naive loader exhausts memory. | Streaming, sniffed reader, batched writes, 512 MiB RSS bound measured in the proof; `--words` available. |
| Wiktextract field names differ from the documented schema in the actual dump | Parser silently drops fields. | Field names are asserted only as documented; execute records the observed keys in the proof the moment P2 allows a real read; absent fields degrade to `NULL`/empty rather than crashing. |
| Two etymologies collide in a unique key | Senses silently lost. | `etymology_number` in the key; case 6 covers it. |
| Tatoeba sentence matching picks a sense-inappropriate or huge sentence | Ugly cards, bloated index. | Length bounds at index time; deterministic shortest-then-id selection; ranking is v0.3.0's. |
| SQLite versions differ between 3.10 and 3.12 | A byte-level determinism test would flake. | Determinism is asserted on logical content, not file bytes. |
| The index is committed by accident — now likelier, because the person put it inside the repo at `.cache/` | A CC-BY-SA (or unlicensed) multi-GB blob in an MIT repository. | `.gitignore` `.cache/` before the first download (A2); no code default writes there, every path is explicit; audit runs `git status --ignored` and checks the staged file list. |
| A downloaded archive is not what it claims to be | A truncated or substituted dump silently poisons the index. | `--download` prints and records bytes and SHA-256; the build records the archive name and hash it consumed in `sources.origin`; a mismatch is the auditor's finding, not a silent pass. |
| The one URL table goes stale or is populated from memory | A 404 at the worst moment, or a URL the person never approved. | Every entry records the page it was read from and the date; no URL is invented in this draft (§5.4). |
| The ledger's `deck_validator` glob swallows the new scripts | Blast radius falsely reports the validator, and later audits inherit the lie. | Recorded as §5.1 and checklist step 7; execute/audit fix the graph. |
| `needs_agent_draft` is read as "safe to invent" | Fabricated text reaches a deck. | It is a signal only; v0.5.0 gates it on `allow_agent_draft_examples`; v0.3.0's lint and the approval hash catch the rest. |
| Unbounded `--limit` on a heavily polysemous word | Huge JSON documents. | Document order is deterministic and paging is `--limit`; v0.3.0 decides what a deck needs. |

## 8. Success Metrics

| Metric | Threshold |
|---|---|
| `uv run pytest tests/test_fetch_word.py` | Exit 0, 20/20 non-gated cases pass |
| `uv run pytest tests/test_schema.py` | Exit 0 (no regression) |
| `uv run ruff check .` / `uv run ruff format --check .` | Exit 0 / 0 |
| Index build on the answered dump | Exit 0; peak RSS ≤ 512 MiB; measured throughput recorded |
| Same input built twice | Identical logical content |
| Failed build over a good index | Previous index unchanged, byte for byte |
| 20-word query spanning k-2 → gre (gated on P1+P2) | Every candidate carries source, dump date, URL and licence; zero fabricated values |
| Fallback chain | Each of the four outcomes exercised by a test, with its licence string asserted |
| No network in a build or a test | `index_kaikki.py --input` and `fetch_word.py` run with sockets unusable; neither imports `urllib` on the build path, and the fetch path never imports it |
| Download refuses the unlicensed source | `--download kaikki` exits 1 naming P2 while the table entry is null; `--download tatoeba` and `--download oewn` succeed and print bytes and SHA-256 |
| Cache stays out of git | `git status --ignored` shows `.cache/`; `git ls-files .cache` is empty |
| Committed data | Zero dump, archive or index files in `git status` |

## Status

`draft` — written by the architect seat for `/hyper-redteam`, revised 2026-12-31T07:12Z with the
person's answers to `input-delivery: "b"` and `index-location: "b"` (row
`qitem-20261231070919-2a75362c8b16581c`). Nothing here is approved, built or binding. **P1 and P2
remain open** (row `qitem-20261231070722-e98b036d505d83f7`) and are the only unanswered calls; the
design is valid under every answer to them, so resolve can compile the slices without waiting, and
execute can prove everything except the real-data claim.
