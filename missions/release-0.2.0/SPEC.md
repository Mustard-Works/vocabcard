---
id: OPR.0.2.0
mission: release-0.2.0
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope mission create)"
created: "2026-12-31"
intent: "Build a deterministic offline lexical index from a kaikki.org Wiktextract JSONL dump plus Tatoeba and OEWN example fallbacks, and a lookup that returns candidate senses with complete, schema-ready provenance."
depends_on: []
hacf_schema: 1
hacf_type: SuperPRD
hacf_status: compiled
node_id: null
lore_refs: []
hacf_source: {draft: spec/active/Draft_PRD.md}
---

# SuperPRD: v0.2.0 — Offline Lexical Index & Provenance-Carrying Fallback Lookup

## Intent

Build a deterministic offline lexical index from a kaikki.org Wiktextract JSONL dump plus Tatoeba and OEWN example fallbacks, and a lookup that returns candidate senses with complete, schema-ready provenance.

## 1. Introduction & Goals

**Problem.** v0.1.0 validates `deck.yaml` but produces no lexical content: every definition and example sentence is typed by hand or invented by an agent. A deck that passes validation today can still carry a fabricated definition. The missing capability is a dictionary the project owns locally, and a lookup whose every value names where it came from.

**Solution (v0.2.0).** Two scripts and one test module:

1. `index_kaikki.py` reads one kaikki.org Wiktextract JSONL dump (optionally gzipped or bzip2) and builds one local SQLite index of gloss-bearing senses, plus word-keyed example tables for the Tatoeba CC0 and Open English WordNet 2026 fallbacks. It also carries one explicit `--download` mode, so an operator can fetch an archive without a second tool — the only network path in the version.
2. `fetch_word.py` opens that index **read-only** and prints the candidate senses for one word as JSON: definition provenance (source, dump date, URL, licence, attribution) and one selected example with its own source, id, licence and attribution, or `needs_agent_draft: true` when the chain is empty.

**Primary inputs and outputs.**

| | |
|---|---|
| Input | One kaikki.org Wiktextract JSONL dump (`.jsonl`, `.jsonl.gz`, `.jsonl.bz2`), optionally the Tatoeba CC0 sentence export and the Open English WordNet 2026 JSON export; every one supplied as a local path, or fetched explicitly with `--download` |
| Output | One SQLite index (`PRAGMA user_version = 1`) built atomically, and one JSON document per lookup (`vocabcard.fetch/v1`) |

**The value loop.** An operator fetches and builds the index once per dump (`--download`, then `--input … --out .cache/index.sqlite`) → a deck build asks `fetch_word.py --word plant --db .cache/index.sqlite` → each candidate carries a definition, a gloss-derived text, a licence, an attribution and either a sourced example or an explicit `needs_agent_draft` signal → v0.3.0 ranks those candidates, v0.5.0 copies them into `cards[i].provenance`, v0.4.0 prints the attribution. No step in the loop touches the network.

**Audience.** The immediate consumer is another script (v0.3.0), then the skill chain (v0.5.0). The human user fetches the archives and builds the index rarely, and runs `fetch_word.py` by hand only to inspect a word.

**Deliberate absence.** v0.2.0 makes no appropriateness claim: it returns candidates in deterministic *document* order and never says which sense is right for a grade band. It drafts no text, renders nothing, and wraps nothing in a skill.

**Provenance of this mission.** `spec/active/Draft_PRD.md` (`d241376`) is the architect's draft; `spec/active/RedTeam_Report.md` (`52667f6`) names 24 findings — 1 Blocker, 5 High, 11 Medium, 7 Low. This mission is the resolved form: every finding has a decision in §5.13, the person's four answers are quoted with their queue-row ids, and the six slices are cut from those decisions.

## 2. Confidence Mandate

**Confidence in the documented plan: 9 of 10.** The contracts, file inventory, error behaviour, matching rule and test matrix are specified precisely enough to build against, and the decisions that decide whether real data may be read are now made. The remaining uncertainty is not *what* to build but whether the build matches this mission — that is execute's and audit's question.

**Settled and sourced — not reopened:**

- Python **3.10+**, `uv` + `pyproject.toml` + committed `uv.lock`, every gate via `uv run` (mission `OPR.0.1.0` §5.11; person rows `qitem-20261231014616-53f8108615169fd7`, `qitem-20261231021010-7e84abba55f52bb5`).
- Ingestion uses the **Python standard library only** (`json`, `sqlite3`, `gzip`, `bz2`, `zipfile`, `tempfile`, `pathlib`, `urllib.request` only inside `download()`); **no vendored `wiktextract`**; **no live Wikimedia API** anywhere.
- The deck provenance contract already exists (`plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json`); v0.2.0 produces values that validate against it unchanged. **No schema change in this version.**
- Tatoeba (CC0-1.0), Open English WordNet (CC-BY-4.0) and Wiktionary text (CC-BY-SA-4.0) are recorded with source URL and check date in `DATA_ATTRIBUTION.md`.
- The kaikki.org dump is **approved by the person** as CC-BY-SA 4.0 by provenance with attribution (§5.13 R-01; row `qitem-20261231070722-e98b036d505d83f7`).

**No person call remains open.** Four answers were taken and are quoted in §5.13. Nothing in this mission is written to be "valid under every answer"; the claims below hold under the answers given, and the alternatives that are no longer reachable are named where they matter.

**Why 9 and not 10.** Two things cannot be settled by writing: the exact Wiktextract and OEWN field layouts in the real archives (asserted only as *documented*, recorded as *observed* by the proof — R-02, R-14), and the measured peak RSS of a real build (a proof target, not a design claim).

## 3. Scope

### In scope — v0.2.0 only

- `plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py` — the index builder, its `--download` mode, and its summary output (§5.3, §5.4, §5.9).
- `plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py` — the read-only lookup and fallback chain (§5.5, §5.6).
- `tests/test_fetch_word.py` — the contract tests, inline data only, plus the gated real-index case and the structural no-network case (§5.8).
- `pyproject.toml` *(edit)* — `[tool.pytest.ini_options] testpaths = ["tests"]` (A1).
- `.gitignore` *(edit)* — `.cache/` and the index artefact patterns, outside the HACF managed block (A2, the person's `index-location: "b"` answer).
- `DATA_ATTRIBUTION.md` *(edit)* — the kaikki.org source row with the person's licence answer, and the derived index as never-committed (A3).

Creating any other *product* file is a scope violation.

### Out of scope

- **Sense ranking for a grade band** (`disambiguate.py`, `lint.py`, `approval_hash.py`) — v0.3.0.
- **All rendering, fonts, PDFs, fit reports** — v0.4.0.
- **The 7-skill chain and `vocab-core/SKILL.md`** — v0.5.0.
- **Starter decks, wordlists, `examples/` content** — v0.6.0.
- **CI, `THIRD_PARTY.md`, README, CHANGELOG, release tags** — v1.0.0.
- **A multi-edition index** — one index holds one kaikki edition (§5.13 R-08).
- **Resume/checkpoint of a failed build** — R-11, deferred with a named owner.
- **A general-purpose downloader** — `--download` knows exactly the three sources in its table and nothing else; no arbitrary URL flag, no "download if missing".
- **A content-suitability classifier** — an operator denylist only (R-13).
- **Any live Wikimedia API call, any JSON deck format, any Typst renderer** — graveyard decisions.
- **Any ledger, lore or `SPEC.md` write by this mission's slices** — execute adds the nodes; the scribe carries §5.14.

## 4. User Stories (Atomic)

- **US1 — Index build.** As the pipeline, I want an index built from the dump so deck builds never touch the network. **Acceptance:** `python3 index_kaikki.py --input <path> --edition simple --dump-date 2026-12-01 --out <db>` exits 0 and the database holds exactly one `senses` row per **gloss-bearing** sense of the dump, keyed `(word, source_edition, pos, etymology_number, sense_index)` with no NULL key column, carrying `glosses_json`, `tags_json`, `examples_json` and `dump_date`; a sense with no non-empty gloss is counted as `skipped_no_gloss` and not indexed. **P0.**
- **US2 — Reproducible, atomic, single-writer.** As a maintainer, I want the same input to produce the same index and a failed build never to damage a good one. **Acceptance:** two builds of the same input differ in no table except `sources.origin` (compared column by column); a rebuild replaces the target atomically via `os.replace`; a build that fails leaves the previous file byte-identical and deletes only its own partial; a second concurrent build exits 1 naming the lock holder. **P0.**
- **US3 — Schema-ready candidates.** As the v0.5.0 fetch skill, I want one word's candidate senses as JSON with every provenance field the deck schema requires. **Acceptance:** `fetch_word.py --word plant --db <db>` prints one JSON document whose candidates carry `definition.{text,source,dump_date,url,license,attribution}` and `example.{source,id,license,attribution,modified,modifications}` or `needs_agent_draft: true`; `definition.text` is never empty; the deck's five definition and five example provenance values copy without translation. **P0.**
- **US4 — Fallback chain.** As a deck author, I want an example when the dump has none. **Acceptance:** the chain is dump example → Tatoeba CC0 → OEWN 2026 → `needs_agent_draft: true`; each outcome is exercised by a test with its licence string asserted; the selected example names its own source, id and licence; **the same supplement sentence is never selected twice within one fetch** (R-19); a candidate never reports a source it did not read. **P0.**
- **US5 — Fails loudly on a foreign index.** As an operator, I want a corrupted, foreign or missing database to fail instead of returning nonsense. **Acceptance:** a missing file, a non-SQLite file, `PRAGMA user_version` ≠ 1, and a SQLite file with no `senses` table each exit 1 with one stderr line naming the problem; the database is opened `mode=ro`, so a typo'd `--db` leaves **no file behind**; a word with no senses exits **0** with `found: false` and `candidates: []`. **P0.**
- **US6 — Composable inputs, recorded identity.** As a maintainer, I want the supplements optional and every input's identity recorded. **Acceptance:** the index builds with the dump alone, with either supplement, or with both; each supplied source has exactly one `sources` row carrying `version`, `license`, `attribution`, `origin`, `sha256`, `bytes` and the canonical `params_json`; omitting a supplement is not an error. **P1.**
- **US7 — Proved without committed data.** As a maintainer, I want the contract proved with no sample dump in the repository. **Acceptance:** `uv run pytest tests/test_fetch_word.py` passes with every input written inline into `tmp_path`; the suite reads no fixture directory, writes nothing under `tests/`, and commits no sample dump; the only case that touches real data is the gated one (US8). **P0.**
- **US8 — The real-data claim is enforced, not asserted.** As the person, I want the headline check to have an enforcing actor. **Acceptance:** the metric is split — provenance completeness is a normal test, and the real-index run is separate (R-05); `VOCABCARD_PROOF=1` makes the real-index case **fail** (not skip) when `VOCABCARD_INDEX` is unset; the audit's proof names the index `sha256`, the dump `sha256` and date, the exact command, the full JSON output, and a hand-recorded ground-truth sample of at least three words; a skip is never recorded as a pass. **P0.**
- **US9 — Explicit download.** As the operator, I want the indexer to fetch an archive deliberately, by source, without me hunting URLs. **Acceptance:** `index_kaikki.py --download <kaikki|tatoeba|oewn> [--download-to .cache/downloads]` streams that source's archive from the module's recorded table (each entry carrying its URL, the page it was read from and the read date), writes it atomically, prints one JSON line with `source`, `url`, `path`, `bytes` and `sha256`, and builds nothing; an unknown source exits 2; a source whose table entry has `license: null` exits 1 naming the block; an existing file is kept without `--force`; `--download` with `--input` exits 2; `--download` is the only code path that opens a socket, proved structurally. **P1.**
- **US10 — The index cannot be committed.** As a maintainer, I want derived data out of version control by default. **Acceptance:** the documented location is `.cache/index.sqlite`; `.gitignore` covers `.cache/`, `*.sqlite`, `*.sqlite-journal`, `*.sqlite-wal`, `*.sqlite.partial` and `*.sqlite.lock`; `git check-ignore` accepts `.cache/index.sqlite`; after a real build, `git status --porcelain` shows no index, archive or dump. **P0.**

## 5. Technical Specifications

### 5.1 Starting point (measured, not assumed)

- **Ledger:** six nodes (`vocabcard`, `plugin_manifests`, `deck_schema`, `deck_validator`, `project_dependencies`, `reuse_licensing`) and one edge, `deck_validator → deck_schema`. `deck_schema` and `deck_validator` are `needs_review` because their edge was read by an LLM (code-graph backend `none`); this mission does not rely on it.
- **Blast radius, measured at compile:** `python3 .agents/scripts/hyper_ledger.py impact --files plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py,plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py,tests/test_fetch_word.py` → `nodes: ["deck_validator"]`, `blast_radius: ["deck_validator"]`, `unmapped: []`. That is a glob artefact: `deck_validator`'s `files:` covers `scripts/**` and `tests/**`. Execute must add `lexical_index`, `word_lookup` and `lexical_contract_tests` and narrow `deck_validator`'s glob to `validate.py` and `tests/test_schema.py`, or the graph will keep reporting a false dependency (§5.11, checklist step 1).
- **Gate mode:** `python3 .agents/scripts/hyper_gates.py mode` → `interactive`; every person call was taken through the queue.
- **Lore:** 14 PROPOSED decisions and 1 PROPOSED story, 0 CANON, none `binding: true`. Context only; this mission proposes new nodes and approves none.
- **What exists to build on:** `validate.py`, `deck.schema.json`, `tests/test_schema.py`, the committed `uv.lock`, and `DATA_ATTRIBUTION.md` with the three data-licence checks dated 2026-12-31. No `fetch_word.py`, no `index_kaikki.py`, no test for either, no `.cache/` directory, and `.gitignore` has no `*.sqlite` pattern.

### 5.2 File inventory (exactly what v0.2.0 creates)

| Path | Purpose |
|---|---|
| `plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py` | Builds the SQLite index; carries the `--download` mode (§5.3, §5.4, §5.9) |
| `plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py` | Looks up one word and applies the fallback chain (§5.5, §5.6) |
| `tests/test_fetch_word.py` | Contract tests, inline data only, plus the gated real-index case (§5.8) |
| `pyproject.toml` *(edit)* | Adds `[tool.pytest.ini_options] testpaths = ["tests"]` (A1) |
| `.gitignore` *(edit)* | Adds `.cache/` and the index artefact patterns outside the managed block (A2) |
| `DATA_ATTRIBUTION.md` *(edit)* | Adds the kaikki.org source row and the derived-index row (A3) |

No other product file. `tests/fixtures/` and `tests/candidate_outputs/` are untouched: the first is for person-promoted baselines, the second is written only by the project's generator.

### 5.3 Index contract

One SQLite file, `PRAGMA user_version = 1`, `PRAGMA journal_mode = DELETE`, `PRAGMA synchronous = FULL`, published atomically. One index holds exactly one kaikki edition (R-08); two editions are two files at two paths.

```sql
CREATE TABLE sources (
  source       TEXT PRIMARY KEY,   -- 'kaikki' | 'tatoeba' | 'oewn'
  edition      TEXT,               -- 'simple-enwiktionary' | 'enwiktionary' | NULL for supplements
  version      TEXT NOT NULL,      -- --dump-date, or the required --*-version label (R-17)
  license      TEXT NOT NULL,      -- 'CC-BY-SA-4.0' | 'CC0-1.0' | 'CC-BY-4.0'
  attribution  TEXT NOT NULL,      -- the exact credits string owed (R-06)
  origin       TEXT NOT NULL,      -- the input path exactly as given (R-22)
  sha256       TEXT NOT NULL,      -- sha256 of the input file's bytes as delivered (R-03)
  bytes        INTEGER NOT NULL,   -- its length in bytes (R-03)
  filter       TEXT,               -- the --words path if filtered, else NULL
  params_json  TEXT NOT NULL       -- canonical (sorted-key) JSON of resolved build parameters (R-15)
);

CREATE TABLE words (
  key TEXT PRIMARY KEY             -- every casefolded single-token senses.word (R-02)
);

CREATE TABLE senses (
  id                INTEGER PRIMARY KEY,
  word              TEXT NOT NULL,   -- casefolded lookup key
  word_display      TEXT NOT NULL,   -- the dump's own spelling
  source_edition    TEXT NOT NULL,   -- 'simple-enwiktionary' | 'enwiktionary'
  pos               TEXT NOT NULL,
  etymology_number  INTEGER NOT NULL, -- -1 when the dump gives none (R-04)
  sense_index       INTEGER NOT NULL, -- builder-assigned ordinal, the key (R-04)
  dump_sense_index  INTEGER,          -- the dump's own index when it gives one, else NULL
  glosses_json      TEXT NOT NULL,    -- JSON array of strings, order preserved, never empty (R-07)
  tags_json         TEXT NOT NULL,    -- JSON array of strings, order preserved
  examples_json     TEXT NOT NULL,    -- JSON array of the dump's own example objects
  dump_date         TEXT NOT NULL,    -- YYYY-MM-DD, from --dump-date
  UNIQUE (word, source_edition, pos, etymology_number, sense_index)
);
CREATE INDEX senses_by_word ON senses (word, source_edition);

CREATE TABLE examples (
  id           INTEGER PRIMARY KEY,
  word         TEXT NOT NULL,      -- casefolded lookup key
  source       TEXT NOT NULL,      -- 'tatoeba' | 'oewn'
  external_id  TEXT NOT NULL,      -- Tatoeba sentence id; '<synset>:<ordinal>' for OEWN (R-19)
  text         TEXT NOT NULL,
  license      TEXT NOT NULL,
  UNIQUE (source, external_id, word)
);
CREATE INDEX examples_by_word ON examples (word, source);
```

- **No key column is NULL**, so the `UNIQUE` constraint actually holds. `etymology_number` is `-1` when the dump gives none and `fetch_word.py` maps it back to JSON `null` (R-04). `sense_index` is **assigned by the builder**, never trusted from the dump: the position of the sense within its entry's `senses[]`, plus a running offset over preceding entries with the same `(word, source_edition, pos, etymology_number)`. The dump's own index, when present, is kept in `dump_sense_index` so nothing is silently discarded.
- **`words` is the association index** for supplementary sentences: a word key is inserted only when it is a single token (contains no whitespace). It is the set membership test for the matching rule (R-02). `found` is derived from `senses`, not from `words`, so a multi-token entry still resolves its definitions even though it can never receive a supplement sentence.
- **No wall clock, no random value and no absolute-path leakage into content** except `sources.origin`, which records the input path on purpose and is the one column excluded from the determinism comparison (R-22). `built_at` is deliberately absent.
- **`examples` only holds sentences worth putting on a card**: a sentence is indexed only when its whitespace-token count is within `--min-example-words` (default 4) and `--max-example-words` (default 15), and only for words present in `words`. The bounds and both filters are recorded in `params_json`.
- **Size discipline.** One `examples` row per (sentence, matching word), so a sentence that mentions three indexed words is stored three times and no more.

### 5.4 `index_kaikki.py` contract

```
python3 plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py \
    --input <path.jsonl[.gz|.bz2]> --edition <simple|full> --dump-date <YYYY-MM-DD> --out <cache.sqlite> \
    [--words <wordlist.txt>] \
    [--tatoeba <sentences_CC0.tar.bz2|.tsv> --tatoeba-version <label>] \
    [--oewn <.json|.jsonl[.gz]|.zip> --oewn-version <label>] \
    [--min-example-words 4] [--max-example-words 15] [--batch 5000] \
    [--exclude-words <denylist.txt>] [--skip-bad-lines] [--allow-large-oewn] \
    [--progress-every 1000000]
```

- **Input compression is sniffed, not trusted:** the first two bytes `1f 8b` mean gzip, `42 5a 68` bzip2, anything else is read as UTF-8 text. A suffix never decides the parser.
- **Streaming and bounded memory:** one line at a time, `json.loads` per line, `executemany` in batches of `--batch` rows per transaction. Peak RSS must stay under **512 MiB on the dump pass**; the proof records the measured figure and the input it was measured on.
- **Free-space preflight (R-10, R-24):** before creating the partial, compare free space on `--out`'s filesystem with `2 × input bytes + 256 MiB`; print both numbers to stderr and exit 1 when the requirement is not met. The journal is created beside the partial, inside `--out`'s directory.
- **Single writer (R-09):** take an exclusive, non-blocking `fcntl.flock` on `<out>.lock` (created if absent, pid written) for the whole build. A second builder exits 1 with one stderr line naming the lock path and the held pid. The partial is `tempfile.mkstemp(dir=out.parent, prefix=f".{out.name}.", suffix=".partial")`, so two builders can never share a partial name. A failure deletes only its own partial.
- **Malformed input (R-11):** default fails the build — the first unparsable line prints `index_kaikki.py: <input>:<line>: <reason>` to stderr and exits 1, publishing nothing. With `--skip-bad-lines`, unparsable lines are counted, reported in the summary, and recorded as `skipped_lines` in `params_json`; the build succeeds. Resume/checkpoint is deferred (§5.13 R-11).
- **Atomic publish:** `os.replace(partial, out)` only after the final commit; the previous file is untouched on any failure.
- **`--dump-date` (R-23):** a real calendar date (exit 2 otherwise) within `2000-01-01 … today (UTC)`. It is the only source of the dump date, because the extraction carries none. The resolved date is echoed in the summary.
- **`--words`:** keeps only senses whose casefolded word is listed; the path is recorded in `sources.filter` and its `sha256` in `params_json`.
- **`--exclude-words` (R-13):** a denylist of tokens; a **supplement** sentence containing any listed token (same tokeniser as R-02) is not indexed. The path is recorded in `params_json` with its `sha256`.
- **`--tatoeba` / `--oewn`: optional and independent (US6).** Supplying a supplement **requires** its `--*-version` label (R-17); omitting it is exit 2, and omitting the supplement entirely is not an error. Containers and columns follow what each source publishes (R-27, R-28): a Tatoeba line may carry the export's fourth `date-added` column, which is discarded and never reaches example text; an OEWN `.zip` is read one `src/yaml/*.json` document at a time, sorted by name, and each document is **classified by content** — a synset document (every key a synset id) expands to one record per synset id and is read, while a recognised non-synset document (the lemma-keyed `entries-*.json` maps and `frames.json`) is counted and reported by class rather than read, failed or silently skipped; a document of no recognised kind still fails naming it (R-28).
- **Exit codes:** 0 built; 1 input, parse, lock or database failure; 2 usage error. `--download` has its own codes (§5.9).
- **`--edition`** maps to `simple-enwiktionary` / `enwiktionary` exactly as the handoff spells them.
- **Summary (R-24, R-28):** one line to stderr at exit, always:
  `index_kaikki.py: senses=N skipped_no_gloss=N examples[tatoeba]=N examples[oewn]=N oewn_documents[synset]=N oewn_documents[entries]=N oewn_documents[frames]=N skipped_lines=N elapsed=<s>s peak_rss=<MiB>MiB index_bytes=N sha256=<of --out>`
  The three `oewn_documents` counts are the content-classified OEWN documents read and recognised (R-28); they are `0` when the OEWN supplement is not supplied. Progress lines go to stderr every `--progress-every` input lines when non-zero.

### 5.5 `fetch_word.py` contract

```
python3 plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py \
    --word <word> --db <cache.sqlite> [--edition <simple|full|any>] [--limit <n>] [--index-digest]
```

- **Read-only open (R-12):** `sqlite3.connect(f"file:{quote(str(db.resolve()), safe='/')}?mode=ro", uri=True)`. No `mode=rwc`, so a typo'd path creates no file. Four failure classes each exit 1 with one stderr line: missing file, not SQLite, `user_version` ≠ 1, and SQLite without a `senses` table.
- **Lookup key:** `word.strip().casefold()`, exact match only. No stemming, no fuzzy match, no morphological reduction — v0.3.0's business.
- **Deterministic document order:** `ORDER BY source_edition, pos, etymology_number, sense_index`. This is *document order*, explicitly not a ranking. `--limit 0` (default) returns every candidate.
- **Output:** one JSON document on stdout, UTF-8, `sort_keys=True`, trailing newline, no other text. Failures go to stderr only.
- **Exit codes:** 0 for any successful read, **including a word with no senses** (`found: false`); 1 for the four failure classes; 2 for usage errors.

```json
{
  "schema": "vocabcard.fetch/v1",
  "word": "plant",
  "word_key": "plant",
  "found": true,
  "index": {"path": "<as given>", "edition": "simple-enwiktionary", "dump_date": "2026-12-01"},
  "sources": [
    {"source": "kaikki", "edition": "simple-enwiktionary", "version": "2026-12-01",
     "license": "CC-BY-SA-4.0", "attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org",
     "sha256": "…", "bytes": 4718592}
  ],
  "candidates": [
    {
      "word": "plant", "word_key": "plant", "word_display": "plant",
      "pos": "noun", "etymology_number": null, "sense_index": 0, "dump_sense_index": 0,
      "edition": "simple-enwiktionary",
      "glosses": ["Any of various organisms that grow in soil or water."],
      "tags": [],
      "definition": {
        "text": "Any of various organisms that grow in soil or water.",
        "source": "kaikki.org Wiktextract (simple-enwiktionary)",
        "dump_date": "2026-12-01",
        "url": "https://en.wiktionary.org/wiki/plant",
        "license": "CC-BY-SA-4.0",
        "attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org"
      },
      "example": {
        "text": "The plant needs water.", "source": "tatoeba-cc0", "id": "12345",
        "license": "CC0-1.0", "attribution": "Tatoeba contributors (CC0 1.0, courtesy credit)",
        "modified": false, "modifications": ""
      },
      "needs_agent_draft": false
    }
  ]
}
```

- **`--edition` (R-21)** defaults to `any`; `simple` / `full` filter `source_edition` and yield `found: false` against an index of the other edition.
- **Word fields (R-21):** the top-level `word` echoes the input after `strip()`; each candidate carries `word_key` (casefolded) and `word_display` (the dump's spelling), so the input spelling, the lookup key and the printed word are never conflated.
- **`--index-digest`** adds `index.sha256` (sha256 of the index file) and is used by the real-data proof. It is off by default because the v0.5.0 skill calls fetch per word.

### 5.6 The fallback chain, exactly

For each candidate sense, in this order, first hit wins:

1. **Dump example** — the first element of `examples_json` whose `text` is a non-empty string, in the dump's own order. `example.source = "wiktionary"`, `example.id = null`, `example.license = "CC-BY-SA-4.0"`, `example.attribution` from the kaikki `sources` row.
2. **Tatoeba CC0** — rows in `examples` with `source = 'tatoeba'` for the word key, ordered `length(text) ASC, CAST(external_id AS INTEGER) ASC, external_id ASC` (R-18), skipping any sentence already selected in this fetch (R-19); first remaining row. `example.source = "tatoeba-cc0"`, `example.id = external_id`, `example.license = "CC0-1.0"`.
3. **OEWN 2026** — same shape with `source = 'oewn'`, ordered `length(text) ASC, external_id ASC`, same no-reuse rule. `example.source = "oewn-2026"`, `example.license = "CC-BY-4.0"`, and `example.attribution` names **both** the Open English WordNet team and Princeton WordNet (R-06).
4. **Nothing** — `example: null`, `needs_agent_draft: true`. v0.2.0 never drafts text; it only signals.

`modified` is always `false` and `modifications` always `""` in v0.2.0: nothing rewrites text.

**Definition provenance** is filled from `senses` and `sources`: `source` is `kaikki.org Wiktextract (<edition>)`, `dump_date` from the row, `url` is `https://en.wiktionary.org/wiki/<percent-encoded word_display with spaces as underscores>` (R-20), `license` and `attribution` from the kaikki `sources` row. `text` is `glosses_json[0]`; because the builder never indexes a gloss-less sense, `text` is never empty (R-07).

**Mapping to the deck.** v0.5.0 copies `definition.{source,dump_date,url,license}` to `provenance.definition_*` and `example.{source,id,license,modified,modifications}` to `provenance.example_*`. `attribution` has no deck field — v0.4.0's footer consumes the strings from the fetch document, and `deck.schema.json` is unchanged (R-06).

### 5.7 Matching rule (R-02)

A sentence is associated with word key `w` if and only if all three hold:

1. `w` is a **single token**: the casefolded word contains no whitespace.
2. Tokenising the sentence yields a token equal to `w`, where a token is a **maximal run of `str.isalnum()` characters**, and each token is compared after `str.casefold()`.
3. The sentence's whitespace-token count is within the example-length bounds and it contains no denylisted token.

No substring match, no stemming, no inflection table, no punctuation stripping beyond tokenisation. `Plant` associates with `plant`; `Plants` associates with `plants` and not `plant` — casefolding is not stemming, so a plural is not the singular; `planted` associates with neither. A multi-token entry (`kick the bucket`, `pos: phrase`) never receives a supplement sentence and falls through to `needs_agent_draft`; that limit is deliberate, recorded here, and carried to v0.3.0. The Tatoeba `external_id` must be a decimal integer string at build time (a non-numeric one is a bad line under the R-11 rules); OEWN's `external_id` is `<synset id>:<example ordinal>` so several examples of one synset can coexist.

**Why this rule and not a smarter one.** Any inflection- or semantics-aware match is a linguistic model, which is v0.3.0's ranking scope. An exact token is the only association v0.2.0 can defend: a sentence either contains the word or it does not, and the claim "this sentence illustrates this word" is then verifiable by a reader.

### 5.8 Test plan (`tests/test_fetch_word.py`)

Every case builds its own JSONL / TSV / JSON / archive in `tmp_path` and calls the scripts as processes (`subprocess.run([sys.executable, script, …])`, asserting exit code and stream contents). The scripts are imported by path where a function-level test is clearer, as `tests/test_schema.py` already does for `validate.py`. No fixture directory is read or written.

| # | Case | Expectation |
|---|---|---|
| 1 | Build from a three-entry synthetic JSONL | Rows, casefolded keys, display spelling, arrays preserved in order |
| 2 | Same JSONL gzipped and bzipped under a `.jsonl` suffix | Identical index content; sniffing ignores the suffix |
| 3 | Malformed line 2 of 3 | Exit 1, stderr names file and line, `--out` not created |
| 4 | Failed build over an existing index | Previous file byte-identical afterwards; no partial left |
| 5 | Rebuild same input twice | Equal in every table except `sources.origin`, compared column by column (R-22) |
| 6 | Two entries, same word + pos, no etymology numbers | Both retained, `etymology_number = -1`, distinct builder `sense_index`; fetch emits `null` (R-04) |
| 7 | `--words` list of two words | Only those senses indexed; `sources.filter` set; `words` holds only those keys |
| 8 | `--dump-date` missing, malformed, impossible, before 2000, after today | Exit 2 each; a valid past date builds (R-23) |
| 9 | A sense with `glosses: []` | Not indexed, counted in `skipped_no_gloss`; that word fetches `found: false` (R-07) |
| 10 | Second builder while the lock is held | Exit 1 naming lock and pid; `--out` unchanged; no partial left (R-09) |
| 11 | Tatoeba matching | `Plants` matches `plant`; `planted` does not; a phrase key gets no supplement row (R-02) |
| 12 | `--exclude-words` | A sentence containing a listed token is not indexed; its `sha256` is in `params_json` (R-13) |
| 13 | `--skip-bad-lines` on the malformed line | Exit 0, `skipped_lines=1` in the summary and `params_json`; without the flag, exit 1 (R-11) |
| 14 | `--tatoeba` without `--tatoeba-version` | Exit 2, message names the required flag (R-17) |
| 15 | Two builds differing only in `--min-example-words` | Different `params_json` and different example sets (R-15) |
| 16 | Dump example present | `example.source == "wiktionary"`, `id` null, licence `CC-BY-SA-4.0`, attribution non-empty |
| 17 | Tatoeba selection with ids `9` and `10` at equal length | `9` selected (numeric, not lexicographic); shortest sentence wins (R-18) |
| 18 | Two senses, one Tatoeba sentence, no OEWN | First gets tatoeba, second gets `needs_agent_draft` (R-19) |
| 19 | Missing DB, non-SQLite file, `user_version = 99`, SQLite without `senses` | Exit 1 with one stderr line each; a typo'd `--db` leaves no file (R-12) |
| 20 | Document shape and defaults | `schema`, `word`, `word_key`, `found`, `index`, `sources`, `candidates`; `sort_keys`; trailing newline; `--edition` defaults to `any`; a word with a space and a slash is percent-encoded in `url` (R-20, R-21) |
| 21 | Structural no-network and download guards | Both scripts import no network module except `urllib.request` inside `download()`; an unknown source exits 2; a source whose table entry is `license: null` exits 1 and writes nothing; an existing destination without `--force` exits 1 (R-16, US9) |
| 22 | **20-word check, k-2 → gre**, `pytest.mark.skipif` unless `VOCABCARD_INDEX` is set | Every record carries source, dump date, URL, licence and attribution; with `VOCABCARD_PROOF=1` and no index the case **fails**; with `VOCABCARD_GROUND_TRUTH=<json>` every recorded gloss substring is found (R-05) |

The 20-word list is written inline in the test module with its grade band per word, so the check is reproducible without a fixture, and the proof quotes the index it ran against.

### 5.9 `--download` (person answer `input-delivery: "b"`)

```
python3 …/index_kaikki.py --download <kaikki|tatoeba|oewn> [--download-to .cache/downloads] [--force]
```

- **One path, one purpose:** fetch exactly one named source's archive into `--download-to` (default `.cache/downloads`, relative to the working directory as the documented workflow assumes the repository root); the build modes are untouched, and a build never downloads implicitly.
- **A source table, not an operator URL.** The module holds exactly three entries, one per source: `{url, read_from, read_date, license, filename, max_bytes}`. Execute reads each URL from the source's own landing page at implementation time and records the page and the date, exactly as `DATA_ATTRIBUTION.md` records its licence checks. No URL is invented; a source whose `license` is `null` is **refused** (exit 1, one stderr line naming the block), which is how an unlicensed source stays unsent without the code pre-judging it. After the person's answer, kaikki's entry carries `CC-BY-SA-4.0`, Tatoeba's `CC0-1.0` and OEWN's `CC-BY-4.0`.
- **One archive, named by its source:** the destination file is the source's recorded archive name; `--download` with an unknown source is a usage error (exit 2).
- **Atomic and non-destructive:** the body streams to a `mkstemp` partial in `--download-to`, then `os.replace`; an existing file is kept unless `--force`, and its digest is printed either way.
- **Bounded and honest:** a total timeout and a size ceiling per entry, a plain identifying `User-Agent`, no redirect off the recorded host, and a streamed copy (never `read()` of the whole body). Success prints exactly one JSON line to stdout — `{"source","url","path","bytes","sha256"}` — and nothing else.
- **Identity is recorded, not verified:** the digest is printed and lands in the index's `sources.sha256`; v0.2.0 has no published upstream digest to compare against, and pinning one is a named v1.0.0 gap.
- **Exit codes:** 0 downloaded; 1 I/O failure, an existing file without `--force`, or a refused (null-licence) source; 2 usage error, including an unknown source or `--download` combined with `--input`.

### 5.10 Dependencies

No new dependency. `sqlite3`, `gzip`, `bz2`, `zipfile`, `tarfile`, `json`, `tempfile`, `pathlib`, `subprocess`, `fcntl`, `hashlib`, `resource`, `re`, `shutil`, `urllib.parse`, and `urllib.request` (only inside `download()`). `pytest` is already a dev dependency. `jsonschema` and `ruamel.yaml` are untouched.

### 5.11 Blast radius and planned nodes

Measured at compile: `deck_validator`, via the glob artefact in §5.1. Planned nodes for execute, through the ledger writer only: `lexical_index` (index_kaikki.py), `word_lookup` (fetch_word.py), `lexical_contract_tests` (tests/test_fetch_word.py), each `member_of: vocabcard`; and `deck_validator`'s `files:` narrowed to `plugins/vocabcard/skills/vocab-core/scripts/validate.py` + `tests/test_schema.py`. `hypergraph_updater.py` then flags the true blast radius.

**Novel-output frontier:** none. Every output is deterministic and derived; no Candidate Artifact protocol applies until agent-drafted examples (v0.5.0).

### 5.12 Execution checklist (ordered; execute runs it top to bottom)

- [ ] 1. Ledger: `ensure-node` `lexical_index`, `word_lookup`, `lexical_contract_tests`; narrow `deck_validator`'s glob; run `hypergraph_updater.py` and record the blast radius.
- [ ] 2. Slice `01`: `pyproject.toml` testpaths, `.gitignore` patterns, `DATA_ATTRIBUTION.md` rows (A1–A3).
- [ ] 3. Slice `02`: `index_kaikki.py` build mode — CLI, sniffed reader, sense key, gloss skip, `sources`/`words`/`senses`, params, lock, batches, preflight, progress, summary, atomic publish.
- [ ] 4. Slice `03`: supplement readers, `examples` table, matching rule, denylist, version requirement.
- [ ] 5. Slice `04`: `--download` mode, the three-entry source table read from its pages, and the structural no-network test.
- [ ] 6. Slice `05`: `fetch_word.py` — read-only open, ordering, chain, attribution, document, exit codes.
- [ ] 7. Slice `07`: Tatoeba's fourth `date-added` column discarded; OEWN's `.zip` container, its documents classified by content (synset maps read, entry maps and frame tables counted and reported, anything else named and failed) and the synset records read one member at a time; both readers proven on the staged archives with their digests (R-27, R-28).
- [ ] 8. Slice `06`: fail-closed profile, ground-truth hook, the real build and the 20-word proof with digests — the gate runs only after `07` passes.
- [ ] 9. Gates: `uv run pytest tests/test_fetch_word.py`, `uv run pytest tests/test_schema.py`, `uv run ruff check .`, `uv run ruff format --check .`, all exit 0; `git status --porcelain` shows no dump, archive or index.
- [ ] 10. Record the real-data proof: dump `sha256` and date, index `sha256`, command, full JSON, ground truth for ≥3 words, peak RSS.

### 5.13 Trade-off log — every Red Team finding, decided

Owner `person` means the person answered a queue row (quoted below); owner `resolve` means the decision is this stage's, with its reason and the finding's own fix-and-cost.

| ID | Sev | Decision | Owner | Where |
|---|---|---|---|---|
| R-01 | **Blocker** | **Kaikki is CC-BY-SA 4.0 by provenance, with attribution.** `sources.license` and `definition_license` are `CC-BY-SA-4.0`, stored once as `KAIKKI_LICENSE` carrying the person's row id; `sources.attribution` and `definition.attribution` carry the credits string. The draft's "valid under every answer" claim is withdrawn; the "no licence is hard-coded" constraint is replaced by "exactly one asserted constant, never inferred". Closed — the contradiction cannot arise under this answer. The two unchosen answers are unreachable; if one is ever chosen, the builder gains a documented refusal path in a replan. | person | `qitem-20261231070722-e98b036d505d83f7`, `kaikki-licence: "a"` |
| R-02 | High | **Exact-token association.** Casefolded word, single-token only; tokens are maximal `str.isalnum()` runs; membership, not substring; no stemming. Phrase entries get no supplement sentence (documented limit, v0.3.0). §5.7 is the contract; three tests. | resolve | §5.7, case 11 |
| R-03 | High | **Input identity is recorded.** `sources.sha256` (bytes as delivered), `sources.bytes`, `sources.attribution`, `sources.params_json`; the fetch document repeats them under `sources`. A mislabelled archive is auditable after the fact, and the proof pins it. | resolve | §5.3, §5.5 |
| R-04 | High | **No NULL in the unique key.** `etymology_number INTEGER NOT NULL` with `-1` = "none"; `sense_index` builder-assigned over `(word, edition, pos, etymology)`; `dump_sense_index` keeps the dump's own value; fetch maps `-1 → null`. The key now holds by construction. | resolve | §5.3, case 6 |
| R-05 | High | **Split, fail closed, bind.** The enforced metric is provenance completeness (cases 16–18, 20); `VOCABCARD_PROOF=1` fails when `VOCABCARD_INDEX` is unset; the audit proof names index sha256, dump sha256 and date, command, full output and ≥3 hand-recorded ground-truth glosses passed via `VOCABCARD_GROUND_TRUTH`; a skip is never a pass. All three ship — P1/P2 are answered, so no waiver is expected. | resolve | §5.8 case 22, §8 |
| R-06 | High | **Attribution has a field.** `sources.attribution` per source, emitted on every `definition` and `example`; the OEWN string names **both** the OEWN team and Princeton WordNet, as `DATA_ATTRIBUTION.md` requires. The deck schema is unchanged; v0.4.0's footer consumes the strings. | resolve | §5.3, §5.6 |
| R-07 | Med | **A gloss-less sense is not indexed.** Counted as `skipped_no_gloss`; `definition.text` can never be empty, so US3 holds unconditionally and a deck build cannot fail on `minLength: 1` after the fact. | resolve | §5.3, case 9 |
| R-08 | Med | **One index holds one edition.** `sources` keeps its single-row shape; a second edition is a second file at a second path; `fetch --edition` defaults to `any` and yields `found: false` against the other edition. Multi-edition indices are explicitly unsupported (carry-forward v0.3.0). | resolve | §5.3, §5.13 carry-forward |
| R-09 | Med | **Unique partial plus an advisory lock.** `mkstemp` beside the target and `flock` on `<out>.lock`; a second builder exits 1 naming the pid; a failure deletes only its own partial. | resolve | §5.4, case 10 |
| R-10 | Med | **Batched commits, not one transaction.** `--batch` rows per transaction into the unpublished partial, `journal_mode=DELETE`, `synchronous=FULL`, plus a free-space preflight. The journal lives beside the partial inside `--out`'s directory, which the rewritten constraint allows by name. | resolve | §5.4 |
| R-11 | Med | **`--skip-bad-lines` now; resume deferred.** Default stays fail-fast; the flag counts and records skipped lines. Resume is deferred to **v0.3.0** (owner: resolve replan) because the answered dump is 4.5 MB gzipped and a rebuild is minutes; it becomes required if P1 ever moves to the full dump. | resolve | §5.4, case 13 |
| R-12 | Med | **Read-only URI open** plus a fourth failure class (SQLite with `user_version` 1 but no `senses` table); a typo'd path creates no file, tested. | resolve | §5.5, case 19 |
| R-13 | Med | **No classifier; an operator lever.** `--exclude-words` drops supplement sentences containing a listed token, with the denylist's digest recorded. Suitability ranking is v0.3.0's and the human approval round is v0.5.0's; both names are in the risk row. | resolve | §5.4, case 12, §7 |
| R-14 | Med | **Stated bound per input.** 512 MiB on the dump pass; Tatoeba streams under 512 MiB; OEWN is streamed from `.jsonl[.gz]`, and the whole-document `.json` path refuses a document over 256 MiB (exit 2) unless `--allow-large-oewn`, which raises the accepted bound to 1 GiB and is recorded in `params_json`. The proof records peak RSS per input. | resolve | §5.4, §5.10 |
| R-15 | Med | **`params_json` records the resolved parameters** canonically: bounds, batch, edition, filter and denylist digests, `skip_bad_lines`, `allow_large_oewn`, `user_version`. Two indices built with different bounds are distinguishable. | resolve | §5.3, case 15 |
| R-16 | Med | **A structural test enforces the network claim:** `ast`-parse both scripts; `fetch_word.py` imports no network module; in `index_kaikki.py` the only `urllib.request` reference is inside `download()`. Two download guard tests accompany it. | resolve | case 21, §8 |
| R-17 | Med | **Supplements require their version label.** `--tatoeba` without `--tatoeba-version` (and the OEWN pair) exits 2; no basename or mtime default, so nothing nondeterministic can enter content. | resolve | §5.4, case 14 |
| R-18 | Low | **Numeric id ordering for Tatoeba:** `length(text), CAST(external_id AS INTEGER), external_id`; a non-numeric Tatoeba id is a bad line. Test with `9` and `10`. | resolve | §5.6, case 17 |
| R-19 | Low | **No sentence is reused within one fetch.** Selection advances past an already-selected supplement sentence; exhausted chains fall through. Deterministic because selection order is document order. OEWN ids carry an example ordinal so several per synset can exist. | resolve | §5.6, case 18 |
| R-20 | Low | **Entry-level URL, fully encoded:** spaces become underscores, then `quote(..., safe="")`; the URL identifies the entry, and `etymology_number` / `sense_index` locate the sense. | resolve | §5.6, case 20 |
| R-21 | Low | **Defaults and echoes fixed:** `--edition any`; top-level `word` is the stripped input; each candidate carries `word_key` and `word_display`. | resolve | §5.5, case 20 |
| R-22 | Low | **Determinism ignores `sources.origin` and nothing else.** The comparison names every other column, `sha256` and `bytes` included; the same bytes at two path spellings compare equal apart from `origin`. | resolve | §5.3, case 5 |
| R-23 | Low | **Date guard:** a real calendar date within `2000-01-01 … today (UTC)`, echoed in the summary and bound to the dump digest by the audit proof. Stronger upstream binding is impossible (the extraction carries no date) and is accepted. | resolve | §5.4, case 8 |
| R-24 | Low | **Progress, summary and preflight:** `--progress-every`, one final summary line with counts, elapsed, peak RSS and index digest, plus a free-space preflight that prints both numbers. | resolve | §5.4 |
| R-25 | High | **Replan: reword proof contract items 4 and 6 of `OPR.0.2.0.1` so both are re-runnable.** Item 4 — "`git check-ignore --no-index -q /tmp/vocabcard-elsewhere.sqlite` exits 1" — was unsatisfiable: git refuses a path outside the worktree with exit 128 and never consults the ignore rules for it, so the non-over-match is proved in-repo by `README.md` exiting 1 against `.cache/index.sqlite` exiting 0, with the 128 behaviour stated. Item 6 was a pre-commit assertion (`git diff --name-only` prints an empty list once the build is committed); it becomes the fixed range `git diff --name-only f1e0c1b..6f9adc9`, which names the three product files plus this slice's six framework bookkeeping writes and nothing else. No product file, mini-requirement or other proof item changes; the audit judged the build otherwise conformant. | resolve (replan) | §5.13, seed deviations; slice `OPR.0.2.0.1` `## Replan (R-25)`; loop `hacf-loop-01-preconditions.md` |
| R-26 | High | **Replan: reword proof contract item 4 of `OPR.0.2.0.3` — and §5.7's identical sentence — to the outcome the exact-token rule actually produces, and drop the stale `.zip` from §5.4.** Item 4 — "`Plants` associates with `plant` and `planted` does not" — was unsatisfiable: `casefold("Plants")` is `plants`, not `plant`, and the rule is exact-token membership with no stemming (R-02, ADR-0016), so an independent build associates `Plant` with `plant`, `Plants` with `plants`, and `planted` with neither. §5.7 carried the same sentence and is reworded with it, so mission and slice cannot disagree. Separately, §5.4's usage line offered `english-wordnet-2026.zip`, a form R-14 and the slice's mini-requirement 6 never accepted (`.jsonl[.gz]` streamed, whole-document `.json` behind the 256 MiB check); the `.zip` is dropped. No product file, mini-requirement, task item or other proof item changes; the audit judged the build otherwise conformant. | resolve (replan) | §5.4, §5.7, seed deviations; slice `OPR.0.2.0.3` `## Replan (R-26)`; loop `hacf-loop-03-supplements.md` |
| R-27 | High | **Mission amendment: new slice `OPR.0.2.0.7` for real-archive supplement-reader conformance, and `OPR.0.2.0.6` now depends on it.** The audit of `OPR.0.2.0.4` (`qitem-20261231082419-4e3fdd5a`) ruled that no open slice owned supplement-reader conformance — `03` is closed and met as written, `06` owns the kaikki real run only — and recommended a new slice. The measured observation: Tatoeba's CC0 export carries a fourth `date-added` column the reader appends to example text, and OEWN's published JSON is a zip of keyed objects carrying `example` (singular), which the reader cannot open. A finished slice is never changed, so the work is a new slice depending on `02`, `03` and `04`, scoped to those two readers and proven against the staged archives with their digests; §5.4's usage and supplement bullet, §5.12's checklist and §8's metrics are updated with it. The `--download oewn` question is answered by teaching the reader the downloaded container, not by dropping one of the three licence-cleared sources. Slice `03`'s owed real-archive observation is discharged by `07`'s proof; `03` itself is not edited. | resolve (amendment) | §5.4, §5.12, §8, seed deviations; slice `OPR.0.2.0.7`; audit row `qitem-20261231082419-4e3fdd5a` |
| R-28 | High | **Replan: `OPR.0.2.0.7` classifies OEWN `.json` documents by content, because the archive's 81 files are three document kinds, not 81 synset maps.** The builder read the staged zip whole (9,392,609 B, sha256 `126d27…`): 83 zip entries = 81 files + 2 directories; the 81 files are **53 synset maps** (50,040 example rows, 34,872 of them storing against the staged index), **27 `entries-*.json` lemma maps** (no `example`/`examples` at any depth, zero rows) and **1 `frames.json` frame table** (39 `"<frame>": "<pattern>"` strings). Mini-requirement 3 said every `.json` member is read as a synset map, so the both-supplement build exited 1 at `src/yaml/frames.json: not a JSON object of synsets` and proof items 2, 4, 5 and 6 were unsatisfiable, while the 27 entry maps were accepted and yielded zero rows silently. **Option A** is adopted: each document is classified by content — a synset document (non-empty, every key a synset id, every value an object) is read; a recognised non-synset document (entry map, frame table) is counted and reported by class in the summary (`oewn_documents[synset\|entries\|frames]`) and never read as synsets; a document of no recognised kind, one that does not parse, or an empty one still fails the build naming it. No flag, URL, licence or source is added or removed, and `--download oewn` keeps a consumer that ingests. R-27's measured claim is narrowed, not rewritten: the keyed-object-with-`example` shape holds for the 53 synset documents, and the entry maps and frame table are the two additional kinds measured here. Whether OEWN ingestion ships remains the owner's morning gate; this replan only makes the reader honest about the artefact as published. Slice `07` is unfinished (`blocked`), so only its seed changed; no product file, no finished slice. | resolve (replan) | §5.4, §5.12, §8, seed deviations; slice `OPR.0.2.0.7` `## Replan (R-28)`; halt row `qitem-20261231084157-6a3acadd` (commit `c75fcd8`); loop `hacf-loop-07-supplement-readers-real.md` |

**Seed deviations (replan R-25, 2026-12-31).**

| Row | Slice | Seed field | From | To | Why |
|---|---|---|---|---|---|
| R-25 | OPR.0.2.0.1 | `## Proof contract` items 4 and 6 | item 4: an out-of-repo path exits 1; item 6: `git diff --name-only` (pre-commit) names exactly the three product files | item 4: in-repo negative control `README.md` exits 1, with the out-of-repo exit 128 stated; item 6: `git diff --name-only f1e0c1b..6f9adc9` names the three product files plus the six prescribed bookkeeping writes | Both seeds were unsatisfiable as written — git exits 128 for any path outside the worktree, and the pre-commit diff is empty after the commit; only an unfinished slice's seed changed |

**Seed deviations (replan R-26, 2026-12-31).**

| Row | Slice | Seed field | From | To | Why |
|---|---|---|---|---|---|
| R-26 | OPR.0.2.0.3 | `## Proof contract` item 4 | "`Plants` associates with `plant` and `planted` does not" | "`Plant` associates with `plant`; `Plants` associates with `plants` and not `plant`; `planted` associates with neither", the rest of the item unchanged | The seed was unsatisfiable as written — `casefold("Plants")` is `plants`, not `plant`, under exact-token membership with no stemming, and the code behaves exactly that way (independent build); only an unfinished slice's seed changed, and §5.4's stale `.zip` form is dropped in the same replan |

**Seed deviations (mission amendment R-27, 2026-12-31).**

| Row | Slice | Seed field | From | To | Why |
|---|---|---|---|---|---|
| R-27 | OPR.0.2.0.6 | `depends_on`, frontmatter and `## Dependencies` | `[OPR.0.2.0.2, OPR.0.2.0.3, OPR.0.2.0.5]` | `[OPR.0.2.0.2, OPR.0.2.0.3, OPR.0.2.0.5, OPR.0.2.0.7]` | The real-run proof gate must not pass while a supplement reader is known broken on the published archive, which is what the audit of `OPR.0.2.0.4` asked for; `06` is unfinished, so only its seed changed and no requirement, task, constraint or proof item did |

**Seed deviations (replan R-28, 2026-12-31).**

| Row | Slice | Seed field | From | To | Why |
|---|---|---|---|---|---|
| R-28 | OPR.0.2.0.7 | `## Mini-requirements` item 3, the decision section's stop rule, the OEWN observation and Confidence Mandate, `## 4. The Negative Space` member rule, `## Proof contract` items 2, 4, 5 and 6, task boxes for the zip reader and its cases | item 3: every `.json` member is read as a synset map; decision: any member the reader cannot read stops the build; observation: "83 members … each is one JSON object keyed by synset id"; negative space: any unreadable member fails; item 2: one both-supplement build exits 0 with both example counts non-zero and no class report; item 6: the largest member and the both-supplement peak RSS | item 3: documents are classified by content — synset documents read, entry maps and frame tables counted and reported, anything else named and failed; decision: a recognised non-synset document is counted and reported, a document of no recognised kind stops the build; observation: 83 zip entries = 81 files + 2 directories in three document kinds; negative space: recognised non-synset counted, malformed or unrecognised still fails; item 2 adds the three `oewn_documents` counts; items 4, 5 and 6 assert the rows and bounds of that completed classified build | The seed assumed 81 synset maps in "83 members"; the staged archive's 81 files are three document kinds, so the seed's own stop rule halted the build at `frames.json` and proof items 2, 4, 5 and 6 could not be met on the archive as published (halt row `qitem-20261231084157-6a3acadd`, commit `c75fcd8`; loop `hacf-loop-07-supplement-readers-real.md`). Only an unfinished slice's seed changed; the Tatoeba half and every requirement's intent beyond the OEWN member taxonomy are unchanged |

**Carry-forwards recorded, not deferred silently:** multi-edition indices (R-08), build resume (R-11), phrase-word examples and inflection matching (R-02), pinning upstream archive digests in the download table, and a suitability ranker (R-13) — each names a later version, and v0.3.0 is the named owner of the first four.

**Person decisions quoted verbatim.**

- **Round 1 — the dump and the licence** — row `qitem-20261231070722-e98b036d505d83f7`, answered 2026-12-31T07:12Z by `tj@external` (answer row `qitem-human-answer-4ce7e3668d8c96929484`):
  - `data-source: "a"` — *"Which dump should v0.2.0 ingest?: Simple English, 4.5 MB gzipped (recommended)"*.
  - `kaikki-licence: "a"` — *"kaikki.org states no licence. How should v0.2.0 treat it?: CC-BY-SA 4.0 by provenance, with attribution (recommended)"*.
- **Round 2 — delivery and location** — row `qitem-20261231070919-2a75362c8b16581c`, answered 2026-12-31T07:12Z by `tj@external` (answer row `qitem-human-answer-7b30f1e6a80473a089c6`):
  - `input-delivery: "b"` — *"v0.2.0: how should the kaikki / Tatoeba / OEWN archives reach this machine?: Add an explicit --download step to the indexer"*.
  - `index-location: "b"` — *"v0.2.0: where should the built SQLite index live?: A gitignored directory inside the repo, e.g. .cache/"*.

**Consequences of the two Round 2 answers, stated plainly.** `input-delivery: "b"` adds §5.9 and removes the draft's absolute "no network in either script" claim, replacing it with "one function, one flag, one purpose". `index-location: "b"` fixes the **documented** location at `.cache/index.sqlite`, makes A2 unconditional, and leaves the CLIs taking explicit paths: the answer settles where the team puts the index, not that the tool guesses a path. A baked default would silently write wherever the process happens to run, which is a worse failure than a required flag.

### 5.14 Owed amendments and carry-forwards

Recorded, **not edited into `SPEC.md`** — the lead routes them to the scribe.

1. **`SPEC.md` §5.4** — the index contract gains `etymology_number`, `sense_index`, the `sources` identity columns and the `words`/`examples` tables.
2. **`SPEC.md` §5.2** — the tree gains `tests/test_fetch_word.py` (already correct) and the `.cache/` convention.
3. **`SPEC.md` §5.4** — `index_kaikki.py` gains `--download`, and the "no network" negative constraint is narrowed to "the build path opens no socket".
4. **`SPEC.md` §5.3 / `DATA_ATTRIBUTION.md`** — kaikki.org is recorded as CC-BY-SA 4.0 by provenance, the person's exception, with the row id.
5. **`SPEC.md` §8** — the v0.2.0 metric is split: provenance completeness (enforced) and the licence-cleared end-to-end check (enforced through `VOCABCARD_PROOF=1`).
6. **Slice `03-supplements` / `SPEC.md` §5.7 (D3, audit of `OPR.0.2.0.3`)** — the Tatoeba reader keeps only `eng` lines; one sentence naming that language filter is owed to the text. The code is correct; the slice does not say so.
7. **`SPEC.md` §5.7 and R-14 (D7, observation, audit of `OPR.0.2.0.3`)** — the 256 MiB guard also fires on the streaming `.jsonl[.gz]` path, though R-14 bounds only the whole-document `.json` path. Harmless; state the wider firing the next time the bound is edited.

## 6. Negative Constraints

- **DO NOT** infer a licence from a path, an extension or a source name. Exactly one constant, `KAIKKI_LICENSE = "CC-BY-SA-4.0"`, carries the person's answer and its row id; the supplement licences are `CC0-1.0` and `CC-BY-4.0` and nothing else is asserted.
- **DO NOT** vendor `wiktextract`, import it, or add it to `pyproject.toml`/`uv.lock`.
- **DO NOT** open a socket outside `download()`, and reach `download()` only through `--download`. No implicit fetch, no HEAD probe, no "if the file is missing, download it".
- **DO NOT** fetch a source whose table entry has `license: null`, and do not fill that entry in to make a download work. A null entry is how a blocked source is represented in code.
- **DO NOT** add a URL to the download table that was not read from the source's own page on the recorded date, and do not add a fourth source or an arbitrary-URL flag.
- **DO NOT** commit a dump, an archive or a built index. `.cache/` and the `*.sqlite*` patterns are gitignored for exactly this reason.
- **DO NOT** read `Eta-Partners/tuckcard`; its licence is unconfirmed.
- **DO NOT** ingest GCIDE v0.54, any GPL/AGPL/LGPL dataset, or any proprietary prep list.
- **DO NOT** rank, filter by grade band, or otherwise claim a sense is age-appropriate — v0.3.0 owns that.
- **DO NOT** generate example text. `needs_agent_draft` is a signal; drafting is v0.5.0's.
- **DO NOT** return a source string or an attribution for an example read from nowhere. An empty chain is `null`.
- **DO NOT** change `deck.schema.json` in this version; the compatibility policy is additive-optional.
- **DO NOT** let a failed or concurrent build replace, delete or truncate a previously good index.
- **DO NOT** write outside `--out` and its own sibling partial, journal and lock files — and never into `spec/`, `missions/`, `tests/fixtures/` or `tests/candidate_outputs/`.
- **DO NOT** make the key depend on a nullable column, and do not trust the dump's `sense_index` as the key.
- **DO NOT** treat a skipped test as a pass. `VOCABCARD_PROOF=1` must fail when no real index is configured.
- **DO NOT** support a multi-edition index in v0.2.0.

## 7. Risks & Mitigation

| Risk | Impact | Mitigation |
|---|---|---|
| Wiktextract field names differ from the documented schema in the real dump | The parser silently drops fields | Field names are asserted only as documented; execute records the observed keys in the proof the moment it reads the real dump (licensed now); a missing field degrades to `-1`/`null`, never to a crash, and the key stays sound (R-04) |
| A mislabelled archive is consumed | Every row carries a confidently wrong licence | `sources.sha256`/`bytes`/`origin` recorded; the audit proof binds dump digest to date and to the licence asserted (R-03) |
| An unsuitable sentence lands on a K-2 card | Bad teaching material reaches print | Length bounds, deterministic selection, an optional `--exclude-words` denylist; **owners:** v0.3.0 ranking/lint, v0.5.0 human approval (R-13) |
| The index is committed by accident | A CC-BY-SA blob under an MIT repository | `.cache/` and `*.sqlite*` ignored unconditionally; `git status --porcelain` is a stated metric; no repo-relative default in code (US10) |
| Two builds at once | Locked database, deleted partial, corrupted publish | Unique mkstemp partial plus `flock`; the second build exits 1 and does nothing (R-09) |
| Disk exhaustion mid-build | `database or disk is full` hours in | Free-space preflight, batched commits, journal beside the partial (R-10) |
| One malformed line fails a long build | Hours lost with no recourse | `--skip-bad-lines` with a reported count; resume deferred to v0.3.0 with the full-dump move as its trigger (R-11) |
| OEWN's single JSON document exceeds the memory bound | OOM on a mid-range machine | `.jsonl` streamed; `.json` bounded at 256 MiB with an explicit opt-in to 1 GiB, recorded in `params_json` (R-14) |
| The 20-word check is green and empty | The headline claim reads as met and is not | Split metric, fail-closed profile, digest-bound proof with ground truth (R-05) |
| A downloaded archive is not what it claims to be | A truncated or substituted dump silently poisons the index | The table records URL, read page and date; `--download` prints `bytes` and `sha256`, and the index records the digest it consumed in `sources.sha256`; a mismatch is an audit finding, and pinning an upstream digest is a named v1.0.0 gap |
| The download table goes stale or is filled from memory | A 404 at the worst moment, or a URL nobody read | Every entry records the page it was read from and the date; nothing is invented; a null-licence entry refuses rather than guesses |
| `deck_validator`'s glob swallows the new scripts | Blast radius falsely reports the validator | Checklist step 1 narrows it and runs `hypergraph_updater.py` |
| Two editions needed by one deck | One index cannot serve both bands | Two files, two paths; `--db` selects; multi-edition is an explicit v0.3.0 carry-forward (R-08) |

## 8. Success Metrics

| Metric | Threshold |
|---|---|
| `uv run pytest tests/test_fetch_word.py` | Exit 0; all 21 non-gated cases pass; no skip except the gated case, which is reported as a skip, never as a pass |
| `VOCABCARD_PROOF=1` with `VOCABCARD_INDEX` unset | The gated case **fails**: non-zero exit, asserted by its own test |
| `uv run pytest tests/test_schema.py` | Exit 0 (no regression) |
| `uv run ruff check .` / `uv run ruff format --check .` | Exit 0 / 0 |
| Real build on the answered dump (Simple English) | Exit 0; peak RSS ≤ 512 MiB; summary line with counts; index `sha256` recorded |
| Same input built twice | Every table equal except `sources.origin`, compared column by column |
| Failed build over a good index | Previous index byte-identical; no partial, no lock damage |
| Read-only lookup | A typo'd `--db` creates no file; four failure classes exit 1 |
| Provenance completeness | Each of the four chain outcomes carries source, dump date, URL, licence and attribution (or a null example and `needs_agent_draft`) |
| 20-word query, k-2 → gre, real index | Every candidate carries the provenance fields; ground truth for ≥3 words matches; index and dump digests recorded by audit |
| No network in the build path | Structural test passes; the only network reference is inside `download()` |
| Real supplements read | `--tatoeba` on the staged CC0 export and `--oewn` on the staged 2026 zip both exit 0 in one build; no `examples.text` carries a tab or the `date-added` value; OEWN ids read `<synset>:<ordinal>`; each `sources` row's `sha256` and `bytes` equal the staged files'; the summary reports the three OEWN document classes (53 synset, 27 entry maps, 1 frame table on the staged archive) and no document is skipped silently (R-27, R-28) |
| Download by source | `--download tatoeba` and `--download oewn` print one JSON line with `url`, `bytes` and `sha256`; an unknown source exits 2; a null-licence entry exits 1 and writes nothing |
| Cache stays out of git | `git check-ignore` accepts `.cache/index.sqlite`; `git ls-files .cache` is empty |
| Committed data | `git status --porcelain` shows zero dump, archive or index files |

## Slices

<!-- BEGIN HACF GENERATED: slices -->
| id | slice | intent |
|---|---|---|
| OPR.0.2.0.1 | slices/01-preconditions | Establish the non-code preconditions the index build depends on: pytest collection scoped to tests, derived-data ignore rules covering .cache/, and DATA_ATTRIBUTION.md carrying the kaikki.org licence answer and the derived-index row. |
| OPR.0.2.0.2 | slices/02-index-build | Build index_kaikki.py's build mode: one sniffed, streamed JSONL pass into a locked, batched, atomically published SQLite index of gloss-bearing senses, with the source row and resolved parameters that make the build auditable. |
| OPR.0.2.0.3 | slices/03-supplements | Add the two optional example sources to index_kaikki.py: a token-exact word association rule, Tatoeba and OEWN readers with required version labels and stated memory bounds, an operator denylist, and per-source identity rows. |
| OPR.0.2.0.4 | slices/04-download | Add the explicit download mode to index_kaikki.py: a source-keyed, HTTPS-only, atomic, non-destructive archive fetch driven by a recorded URL table, with the structural test that proves nothing else opens a socket. |
| OPR.0.2.0.5 | slices/05-fetch-lookup | Build fetch_word.py: a read-only, deterministic lookup that prints one JSON document with schema-ready definition and example provenance for each candidate sense, or an explicit needs_agent_draft signal. |
| OPR.0.2.0.6 | slices/06-proof-gate-real-run | Make the real-data claim enforceable: split the metric, fail rather than skip under the proof profile, and run the suite against a real Simple English index bound to digests and hand-recorded ground truth. |
| OPR.0.2.0.7 | slices/07-supplement-readers-real | Make the Tatoeba and OEWN readers read the archives as they are actually published — the CC0 export's fourth column and OEWN's zipped, keyed-object JSON — proven against the staged real archives with their digests, while the exact-token association rule stays exactly as mission §5.7 fixes it. |
<!-- END HACF GENERATED: slices -->

## Status

- compiled
