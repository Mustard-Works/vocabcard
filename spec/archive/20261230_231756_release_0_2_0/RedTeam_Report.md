---
hacf_schema: 1
hacf_type: RedTeamReport
hacf_status: draft
review_of: spec/active/Draft_PRD.md
review_of_commit: d241376
reviewed_by: spec-red-team@vocabcard-hacf
findings: {blocker: 1, high: 5, medium: 11, low: 7, total: 24}
verdict: do-not-compile-until-R-01-is-answered
---

# Red Team Report — v0.2.0 Offline Lexical Index & Fallback Ingestion

**Artifact under review:** `spec/active/Draft_PRD.md` at `d241376`
**Base:** `a9aff0e`. Working tree clean at review time; nothing else changed.
**Stage:** `/hyper-redteam`, Phase 1. This report decides nothing; `/hyper-resolve` triages it.

**What was measured, not assumed**

| Check | Command | Result |
|---|---|---|
| Blast radius (files) | `hyper_ledger.py impact --files …/index_kaikki.py,…/fetch_word.py,tests/test_fetch_word.py` | `nodes: ["deck_validator"]`, `blast_radius: ["deck_validator"]`, `unmapped: []` — matches §5.1 |
| Blast radius (nodes) | `hyper_ledger.py impact --nodes deck_validator,vocabcard` | `["deck_validator", "vocabcard"]` — matches §5.1 |
| Gate mode | `hyper_gates.py mode` | `interactive` — matches §5.1 |
| Code graph | `hyper_codegraph.py search --pattern fetch_word --json` | `backend: "none"`, `status: "unsupported"` — the dependency edge is LLM-read, as §5.1 says |
| Lore | `hyper_lore.py list --json` | 14 decisions + 1 story, all **PROPOSED**, `binding: false` on every node |
| Tree | `git status --porcelain` | clean |

**Binding lore:** none. There are zero CANON nodes and no PROPOSED node with `origin: user-decision`, so no finding below cites a binding constraint. ADR-0012 ("data attribution is checked before it is asserted") and ADR-0013 (CC-BY-SA deck data is the person's exception) are cited as **context only**; the project's own licence-first rule in `CLAUDE.local.md` is the standing constraint that makes R-03 and R-06 serious.

**Licence-first compliance of this stage:** no third-party data or code was read. Only files in this repository and its already-recorded licence checks in `DATA_ATTRIBUTION.md` were consulted. kaikki.org's dump was not fetched or opened.

---

## Findings summary

| ID | Sev | Finding | Anchor |
|---|---|---|---|
| R-01 | **Blocker** | P2's "nothing asserted" answer has no implementable form: `sources.license NOT NULL` + deck `definition_license` `minLength: 1` + "no licence is hard-coded" cannot all hold, so §2's "valid under every answer" is false | §2 P2, §5.3, §5.6, `deck.schema.json` |
| R-02 | High | How a Tatoeba/OEWN sentence is associated with a word is unspecified — the supplement tables cannot be built unambiguously | §5.3 `examples.word`, §5.4 |
| R-03 | High | Provenance strings are operator assertions with no content binding: no input digest/size is recorded, so a mislabelled archive produces confidently wrong licences | §5.3 `sources`, §5.9 |
| R-04 | High | `etymology_number` NULL defeats the `UNIQUE` key (SQLite treats NULLs as distinct); the PRD's stated fallback is wrong, and duplicate senses survive | §5.3, US2, test 6 |
| R-05 | High | The 20-word gate is a silent skip with no enforcing actor, and even when run it asserts field presence, not correctness — the version's headline metric is unenforced | US8, test 19, §8 |
| R-06 | High | OEWN's two-party attribution obligation (OEWN team **and** Princeton WordNet) has no field in the fetch contract, so v0.5.0 cannot carry it | §5.6, `DATA_ATTRIBUTION.md` |
| R-07 | Medium | An empty gloss becomes `definition.text: ""`, which cannot become a card (`definition` `minLength: 1`); US3's "drops in without translation" is false for it | §5.6, US3, `deck.schema.json` |
| R-08 | Medium | Test 14 presumes one index holding both editions; `sources(source PRIMARY KEY)` cannot represent that and one `--input` cannot build it | §5.3, §5.5, test 14 |
| R-09 | Medium | The partial file has a fixed name and no lock: two concurrent builds collide, and one failure can delete the other's partial | §5.4, US2 |
| R-10 | Medium | "One transaction" over a 2.9 GB dump means a multi-GB rollback journal and long rollback, when batched commits into the unpublished partial are already safe | §5.3, §5.4 |
| R-11 | Medium | One malformed line fails a multi-hour full-dump build with no resume or continue option | §5.4 |
| R-12 | Medium | `sqlite3.connect` on a typo'd `--db` path creates an empty file — a write outside `--out`, contradicting US5 and §6 | US5, §6 |
| R-13 | Medium | No example content-safety filter; shortest-sentence selection can put unsuitable text on a k-2 card | §5.6, §7 |
| R-14 | Medium | The 512 MiB RSS bound is asserted only for the dump; the OEWN supplement is a single JSON document the stdlib cannot stream | §5.4, §8 |
| R-15 | Medium | Example length bounds and `--batch` are not recorded in the index, so two differently-built indices are indistinguishable by provenance | §5.3, §5.4 |
| R-16 | Medium | No test enforces the "no network" success metric | §8 |
| R-17 | Medium | `sources.version` for supplements is unspecified when `--tatoeba-version`/`--oewn-version` is omitted, inviting mtime/path leakage into content | §5.3, §5.4 |
| R-18 | Low | `external_id` tie-breaking is lexicographic, so Tatoeba "10" sorts before "9" | §5.6 |
| R-19 | Low | Every sense of a polysemous word gets the same first Tatoeba row — duplicates are deterministic and certain | §5.6 |
| R-20 | Low | `definition.url` points at the word page, not the sense, and needs full path-component encoding | §5.6 |
| R-21 | Low | `--edition` default (`any`?) and the echoed `word` (input vs display spelling) are unspecified | §5.5 |
| R-22 | Low | Determinism is broken by `sources.origin` if the same bytes are named by a different path spelling | §5.3, US2 |
| R-23 | Low | `--dump-date` is an unpinned operator typo risk with no cross-check (12-01 vs 01-12) | §5.4 |
| R-24 | Low | No progress output, ETA or disk-space preflight for a silent multi-hour build | §5.4, §5.9 |

**What I would call blocking:** R-01 only. R-01 is not a design debate — it is a contradiction inside the draft that resolve cannot decide without the person. R-02, R-03, R-04 and R-06 must be **decided** before execute (each changes code), but they do not block compile; R-05 must be decided before **audit** can claim a PASS.

---

## §1 Introduction & Goals Analysis

* **Clarifying Questions:**
  1. "A dictionary it owns locally" — owns under what licence? The index is a derivative of Wiktionary text; the PRD says so in §5.9, but the goal sentence in §1 does not, and the goal is what a reader quotes. Is the goal "a dictionary we may keep locally", and under which of P2's three answers?
  2. The stated value of v0.2.0 is "a deck can no longer carry a fabricated definition". A definition copied from a gloss is not fabricated, but it can still be **wrong for the word's part of speech or the card's sense**. Is that a v0.2.0 claim or a v0.3.0 one? §3 says ranking is v0.3.0, so the goal sentence overclaims.
  3. Is "the human user runs `index_kaikki.py` once per dump" the only operational path? Nothing states whether a stale index is detectable or rebuilt — see R-23.
* **What-If Scenarios:**
  - **The fabricated-definition claim fails at the seam.** `glosses_json[0]` is a gloss of *a* sense, not necessarily the sense the card intends. A deck built end-to-end on v0.2.0 can carry a real, sourced, and wrong definition. That is an improvement over fabrication but not the absence of error the goal sentence suggests.
  - **The "local" claim vs P2.** If P2 is "hold off", the goal is unachievable in the version, and the PRD's own §2 says the kaikki path is "proven only on synthetic fixtures". The Introduction should say that, because it is the first thing a reader believes.
* **Points for Improvement:**
  - Narrow the goal to what is proved: *definitions and examples carry source, date, URL and licence, and no field is invented*. Move "correct for the card" to v0.3.0 explicitly (R-05's restatement depends on this too).

## §2 Confidence Mandate Analysis

* **Clarifying Questions:**
  1. §2 claims the design "is written to be valid under every answer". Under P2's third answer — *local-never-committed with nothing asserted* — what exact string does `sources.license` receive? It is `NOT NULL` (§5.3), and `definition_license` is `minLength: 1` in `deck.schema.json`. Any string is an assertion; the empty string is schema-invalid. **R-01.**
  2. Confidence is 7/10 with two open person calls. What is the confidence **conditional on each answer**? A single number hides that one answer (P2 "nothing asserted") currently has no valid implementation at all.
  3. §2.1 item 2 says the indexer "never opens a socket (that form is required under every possible answer)". Is that true for a person who says "download it for me"? The draft says a separate fetch step would be added — a separate **script**, or a flag on this one? If a flag, "never opens a socket" is false under that answer.
* **What-If Scenarios:**
  - **P1 = full dump, P2 = licence resolved.** Execute builds against a 2.9 GB archive, the first real read reveals that `etymology_number` or `sense_index` are named differently (or absent), and the parser silently degrades. §7 covers this — but see R-04: the *documented* degradation path is itself broken.
  - **P2 answered "hold off" after execute has started.** Everything except case 19 still ships (the PRD's claim), but the reviewable artifact is then a parser no one has ever pointed at real data. The report should say which proof claims survive: schema conformance, determinism, exit codes, fallback chain — and which do not: "the dump's fields are what the documentation says".
* **Points for Improvement:**
  - Add a per-answer validity column to the P1/P2 table: for each answer, the files built, the tests that run, and the claims provable. R-01 disappears the moment that column exists and shows a "build refuses / no index produced" cell instead of an invented licence string.
  - State the confidence **conditionally**: "8/10 if P2 permits a real read; 6/10 if it does not".

## §3 Scope Analysis

* **Clarifying Questions:**
  1. `--tatoeba-version` and `--oewn-version` exist but their default behaviour is unstated (R-17). Is supplying a version part of the documented workflow, or optional? If optional, what is written when it is omitted?
  2. Test 14 requires "an index holding both editions" (R-08). Is the intended model one index per edition (then `--edition any` in fetch is dead weight) or one index holding many (then `sources` needs a composite key and the builder needs multiple `--input`s)? This is a scope decision, not an implementation detail.
  3. Are the supplement archives part of v0.2.0's *proved* scope or only *implemented* scope? The 20-word gate and the supplement tests both need real files that are not on disk; only Tatoeba and OEWN are licence-cleared to be fetched. Is fetching them in scope for execute's proof, or also person-gated?
* **What-If Scenarios:**
  - **Scope creep by test.** A fix for R-02 (word↔sentence matching) is a tokenizer and a normalisation table. Unless the scope names the matching rule, execute will grow one anyway, under a test name, and the "two scripts and one test module" inventory will be false.
  - **Scope creep by ledger.** Checklist step 7 asks execute to add nodes and narrow a glob. That is a `spec/compiled/architecture.yml` write in a version whose §3 says "Any `missions/`, slice, ledger or lore write" is out of scope. The two statements contradict; it is recorded as a checklist step, so it will be followed.
* **Points for Improvement:**
  - Put the matching rule in §5.4 as a contract line (R-02), so it cannot expand silently.
  - Reconcile §3 "out of scope: any ledger write" with checklist step 7. Suggested: the ledger write is execute/audit's, and §3 should say so, rather than forbidding it in one place and scheduling it in another.

## §4 User Stories Analysis

* **Clarifying Questions:**
  1. **US3**: "the values drop into `cards[i].provenance` without translation". Is that true for every candidate? An empty gloss yields `definition.text: ""` (R-07); the deck's `definition` is `minLength: 1`. Which is the intended behaviour — the candidate is emitted and the deck build fails, or the candidate is flagged?
  2. **US2**: "Two builds of the same input into two paths yield identical logical content". Is `sources.origin` part of logical content? If yes, `./dump.jsonl` and `/abs/dump.jsonl` are different inputs (R-22). If no, the comparison must name the table columns it excludes.
  3. **US5**: "a DB whose `PRAGMA user_version` is not 1 exits 1". What about a file that *is* SQLite, has `user_version = 1`, but has no `senses` table (a crafted or truncated file)? The PRD's three cases do not cover it, and `sqlite3.connect` will happily open it.
  4. **US8**: "records the person's answer gate" — who enforces that the recording happened? No test reads the proof.
* **What-If Scenarios:**
  - **US4's "a candidate never reports a source it did not read" is satisfied vacuously.** The three source strings are constants in code. A candidate whose example came from the *wrong* row still reports a source it "read" at some point. Presence of a source string is not evidence of the row it came from; R-19 is the same weakness in miniature.
  - **US1's row-per-sense claim vs R-04.** If `etymology_number` is absent in the real dump, two rows differing only in that column both insert. US1's "one `senses` row per (word, edition, pos, etymology, sense)" silently becomes two.
  - **US6 "each source's presence, version and licence is recorded in `sources`"** — but not its *identity*. Two different Tatoeba exports with the same label are indistinguishable (R-03).
* **Points for Improvement:**
  - Make US3's acceptance criterion conditional on a non-empty gloss, and add a fifth chain outcome or a flag (`definition_is_empty`) so the downstream failure is predictable (R-07).
  - Add to US6: each `sources` row carries the input's `sha256` and byte length (R-03).
  - Give US8 an enforcement clause: audit cannot PASS without either a recorded real-data run or a person-signed waiver (R-05).

## §5 Technical Specifications Analysis

* **Clarifying Questions:**
  1. **`sources` key (R-08).** `source TEXT PRIMARY KEY` permits at most one `kaikki` row, yet test 14 builds an index "holding both editions" and §5.5 accepts `--edition any`. Which is the contract?
  2. **`examples.word` provenance (R-02).** A Tatoeba sentence is stored against a `word`; what rule decides that association? Exact token equality after casefolding? Substring? Inflection table? Whitespace tokenisation on what punctuation? Nothing in §5.3 or §5.4 says. Without it the table cannot be built, and the licence claim ("this sentence illustrates this word") is unverifiable.
  3. **Uniqueness under NULL (R-04).** §5.3 says: *"if the field is absent the column stays `NULL` and uniqueness holds on the remaining four columns"*. In SQLite, NULLs are distinct for `UNIQUE`, so this sentence is false: two rows equal on the other four columns both insert. Was the intended fallback a sentinel (`0`/`-1`) or a `COALESCE(etymology_number, -1)` expression index? And if the dump also lacks `sense_index`, what is synthesised — enumeration order within the entry? `sense_index` is `NOT NULL`.
  4. **RSS bound (R-14).** §5.4 sets 512 MiB "on the full English dump". What is the bound for `--oewn`? If the OEWN archive holds one JSON document, `json.load` materialises it whole; the stdlib offers no streaming JSON parser. Is a higher, stated bound acceptable, or must OEWN be indexed line-wise from a different export?
  5. **Read-only open (R-12).** US5 requires exit 1 for a missing file. Does `fetch_word.py` open with `sqlite3.connect(f"file:{db}?mode=ro", uri=True)`? Without `mode=ro`, a typo'd path creates an empty database — a write outside `--out`, against §6.
  6. **Recording selection parameters (R-15).** §5.3 defers the example-length bounds to "only if the red team asks". It does: `--min-example-words` and `--max-example-words` change which sentences exist in the index, so two indices built with different bounds are different artifacts with identical `sources` rows. A `params_json` column (or folding the bounds into `version`) is needed.
  7. **Transaction scope (R-10).** "written in one transaction" — on a 2.9 GB dump, that journal can be gigabytes and a failure rolls back hours. Since the partial is unpublished until `os.replace`, why one transaction rather than batched commits into the partial?
* **What-If Scenarios:**
  - **Two builds at once (R-09).** Two operators (or one script and one hand-run) start `index_kaikki.py` with the same `--out`. Both write `<out>.partial`. Outcomes: `database is locked`, one process deletes the other's partial on failure, or a partially-overwritten partial is published. None is in the test plan; all are reachable with one command typed twice.
  - **Full dump, one bad line at 80 % (R-11).** Six hours in, line 41,000,000 is malformed. The build exits 1 and deletes the partial. There is no resume, no checkpoint, and no "keep going and report" mode. The operator's only recourse is restarting.
  - **Disk exhaustion (R-10, R-24).** 2.9 GB compressed → tens of GB decompressed → index plus journal on the same volume. Nothing preflights free space, and the failure mode is `sqlite3.OperationalError: database or disk is full` at an arbitrary point.
  - **A mislabelled archive (R-03).** `--tatoeba sentences.tar.bz2` pointed at a non-CC0 export, or `--edition simple` pointed at the full dump. Every row is then labelled CC0/`simple-enwiktionary`, and the deck inherits a false licence. Recording `sha256` + bytes per source makes this auditable after the fact and lets the proof pin identity.
  - **OEWN attribution (R-06).** A card whose example came from OEWN carries `example_source: oewn-2026`, `example_license: CC-BY-4.0`. `DATA_ATTRIBUTION.md` requires attribution to the OEWN team **and** Princeton WordNet. No field in the fetch document carries that text, and `deck.schema.json` has no attribution field — v0.4.0's footer is not yet specified to fill the gap, and v0.5.0 copies only the five example fields.
  - **`fetch_word` against a rebuild (concurrency).** Atomic replace is correct for the publish, but an open reader holds the old inode: a fetch that began before the replace silently serves the previous index while `index.path` names the new file. Probably acceptable; it should be a stated property, not an accident.
* **Points for Improvement:**
  - Add to §5.3: `sources.sha256`, `sources.bytes`, `sources.attribution`, `sources.params_json`; change the supplement version's default to the archive basename and make `--tatoeba-version`/`--oewn-version` required when the file is supplied (or record "unset" explicitly).
  - Replace the NULL-etymology fallback with a numeric sentinel and say so (R-04).
  - Specify the word↔sentence matching rule, its tokenizer, and its normalisation (casefold first; punctuation as separators; exact token equality; no stemming) (R-02).
  - Specify `mode=ro` and a test that a typo'd `--db` leaves no file behind (R-12).
  - Replace the fixed partial name with a `tempfile.mkstemp(dir=out.parent)` sibling and an advisory `flock` on the target, or state that concurrent builds are unsupported and make the failure clean (R-09).
  - Batch commits inside the partial, note the journal mode, and preflight free space (R-10, R-24).
  - State the RSS bound for supplements and how each archive is streamed (R-14).

## §6 Negative Constraints Analysis

* **Clarifying Questions:**
  1. "DO NOT guess either pending answer: no `definition_license` value is hard-coded for kaikki". Under P2's "nothing asserted", every possible value is a guess except the empty string, which the deck schema rejects. Is the intended outcome that v0.2.0 produces **no** kaikki-backed candidates under that answer? If so, the negative constraint needs a matching positive statement (a documented refusal path), or the constraint is unsatisfiable (R-01).
  2. "DO NOT read the kaikki dump … before P2 is answered." Does that also forbid **execute** from running case 19 under a synthetic index named by `VOCABCARD_INDEX`? A synthetic index is not the dump, so the letter permits a "real-data" run on fake data — which is exactly what R-05 warns about.
  3. "DO NOT write outside `--out` (and its sibling partial file)". Is a SQLite `-journal`/`-wal` file beside the partial a write outside `--out`? It is by the letter of the constraint, and it is unavoidable unless journal placement or mode is specified.
* **What-If Scenarios:**
  - **The empty-string loophole.** An implementer honouring "never invent a licence" writes `license: ""` for kaikki. The index builds. Fetch emits `definition_license: ""`. `validate.py` rejects the deck — after the content is written, at review time. A fail-fast at index time would be honest; the draft has no such check.
  - **`needs_agent_draft` misread.** §6 already forbids generating text. But the *name* invites it, and the handoff's wording ("so vocab-draft can generate a synthetic age-appropriate example") is the sentence a future seat will quote. The mapping to the deck's `example_source: agent_draft` and the `allow_agent_draft_examples` gate is stated in §5.6 but not in §6.
* **Points for Improvement:**
  - Add: "Under P2 'nothing asserted', the builder refuses to label kaikki rows: `index_kaikki.py` exits 3 with one stderr line and writes no index" — a positive statement that makes the negative constraint satisfiable (R-01).
  - Add: "`needs_agent_draft: true` is a signal; a card may only carry `example_source: agent_draft` when `source_policy.allow_agent_draft_examples` is true, and validate.py enforces it" — restating the v0.1.0 invariant where the new field is defined.

## §7 Risks & Mitigation Analysis

* **Clarifying Questions:**
  1. The row "Wiktextract field names differ … absent fields degrade to `NULL`/empty rather than crashing" is the mitigation R-04 shows to be wrong for `etymology_number`. What replaces it?
  2. "The index is committed by accident" is mitigated by explicit paths and a `.gitignore` review *at audit*. If the person picks an in-repo location (an open answer), the mitigation is a conditional A2 that may not be written. Is "no in-repo default in the code" enough when `--out .` is a legal invocation?
  3. No risk row covers **example content suitability** (R-13) or **input identity** (R-03). Are these accepted risks with a named owner, or omissions?
* **What-If Scenarios:**
  - **The index lands in the repo.** A user follows the docs, runs `--out cache.sqlite` at the repo root, and `git add -A` commits a CC-BY-SA derivative (or an unlicensed one under P2's third answer). `.gitignore` says nothing about `*.sqlite`. The audit check catches it only if the audit reads `git status` after the fact — the repository can already be pushed by then.
  - **A "successful" build with empty tables.** Every supplement is optional; a build with no Tatoeba and no OEWN is a success (US6). The operator sees exit 0 and assumes examples exist. No summary line reports what was ingested (see R-24).
  - **The 512 MiB bound measured on the wrong corpus.** The proof records peak RSS on "the answered dump". If P1 is the simple dump, the bound has never been tested where it matters, and the risk table presents it as mitigated.
* **Points for Improvement:**
  - Add a `.gitignore` entry for `*.sqlite`/`*.sqlite.partial` **unconditionally** (derived data is never committable under any answer), rather than only under A2's in-repo branch. This is compatible with every P1/P2/index-location answer.
  - Replace the NULL-degradation mitigation with the sentinel rule and a test that two entries differing only in a missing etymology are deduplicated or kept as specified (R-04).
  - Add risk rows for R-03 (input identity), R-12 (write outside `--out`), R-13 (example suitability), each with owner and mitigation.
  - Print a one-line build summary to stderr (senses, examples by source, elapsed) — cheap, and it converts several silent-failure scenarios into visible ones (R-24).

## §8 Success Metrics Analysis

* **Clarifying Questions:**
  1. **R-05, in the terms the lead asked for.** "20-word query spanning k-2 → gre (gated on P1+P2)" — what agent enforces that the gate was satisfied? In this version there is no CI (CI is v1.0.0), the test skips unless `VOCABCARD_INDEX` is set, and nothing in the checklist or audit sets it. Is the metric's owner the audit stage, and is that written anywhere?
  2. "No network | Both scripts run with sockets unusable; no import of `urllib`/`http`/`requests`" — which test asserts it? The test plan has no such case (R-16).
  3. "Committed data | Zero dump, archive or index files in `git status`" — checked by whom, at what point, and against which untracked baseline? v0.1.0 recorded a baseline (ADR-0010, PROPOSED); this version does not mention one.
  4. "18/18 non-gated cases pass" — the plan has 18 non-gated cases plus case 19. Does "18/18" include case 19 as skipped, and is a skip counted as a pass in the proof? It should never be.
* **What-If Scenarios:**
  - **The gate is green and empty.** `uv run pytest` exits 0 with 18 passed, 1 skipped. The proof says "tests pass". The headline acceptance criterion — the only one about real data — was never executed, and no line in any artifact distinguishes that from a run that did execute it. **This is the trap, and it is real.**
  - **The gate is green and wrong.** Suppose case 19 is enabled against a real index. It asserts that each record carries `source`, `dump_date`, `url`, `license`. Those are constants plus one interpolated URL; a parser that reads `glosses_json[1]`, or that collapses etymologies, still passes. The test as written cannot detect the failure it exists to detect.
  - **A waiver decays into a pass.** If resolve records "case 19 waived under P2", the waiver must be re-read at audit; nothing binds the waiver to a commit or an index digest.
* **Points for Improvement — what would make the 20-word criterion enforceable.** Three mechanisms, in increasing strength:
  1. **Split the criterion.** The part that is testable now — *a fetched record carries the four provenance fields for every chain outcome* — is already covered by cases 9–12 and 17. State the v0.2.0 metric as that, and name the real-data run separately as "the licence-gated end-to-end check". The version then has a metric that a gate enforces, and a claim that is honestly gated.
  2. **Fail closed.** Add `VOCABCARD_PROOF=1`: when set, case 19 **fails** (not skips) if `VOCABCARD_INDEX` is unset, and the audit's checklist requires one run of the suite in that mode. A skip is then impossible in the audit profile; the skip remains only for casual local runs.
  3. **Bind the artifact.** Audit records a proof file naming the index's `sha256`, the dump's `sha256`/date, the command and the full JSON output, and a small **ground-truth** sample (3–5 words with the expected gloss text recorded by hand from the dump at review time). That converts presence into correctness and makes a fabricated or mislabelled run detectable after the fact.
* **Additional metric gaps:** add "`fetch_word` opens the DB read-only; a typo'd path creates no file" (R-12), and "no example string in the output is absent from the index" (a cheap invariant that would catch R-19-style reuse and invented text).

---

## The 20-word gate: verdict

The lead asked directly whether the skip is honest or hollow.

**It is honest in wording and hollow as a gate.** The draft does not pretend the check ran: US8 and test 19 say it is gated on a real index and that the result is recorded rather than asserted. That is more than most drafts do. But three facts make it non-enforcing:

1. `pytest.mark.skipif` exits 0; a skip is indistinguishable from a pass in the only signal the version has (process exit code), and there is no `-rs` or report step that surfaces it.
2. Nothing in v0.2.0's own scope sets `VOCABCARD_INDEX` — CI is v1.0.0, and the checklist does not set it. The only candidate is the audit seat, and no checklist item requires it.
3. Even when it runs, it asserts field **presence**, which constants satisfy.

The version's headline acceptance criterion therefore has no enforcing agent, which is exactly the shape of a metric that reads as met and is not. The fix is not to drop the gate — the licence answer genuinely forbids the real-data run — but to (a) restate the metric so the provable part is a normal test, (b) make the audit profile fail closed instead of skipping, and (c) bind the real-data proof to input and index digests with a few hand-checked expected glosses. With those, "P2 says hold off" becomes a **signed waiver naming P2**, which is a decision someone owns, instead of a silent skip nobody sees.

---

## Verification notes

- No finding above depends on unmeasured structure: the ledger impact, gate mode, codegraph status and lore state were each read from the scripts named in §5.1 and matched the draft.
- The two SQLite claims (R-04 NULL uniqueness; R-12 `connect` creating a file) are properties of the SQLite/sqlite3 behaviour named, not of this repository; they should be re-checked by execute against the interpreter it actually runs (`uv run` on the 3.10 floor).
- The deck-schema constraints cited (R-01, R-07) were read directly from `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json`: `definition` and `example_sentence` are `minLength: 1`; `provenance.definition_license` and `example_license` are `minLength: 1`; `example_source` is `enum: [wiktionary, tatoeba-cc0, oewn-2026, agent_draft]`.
- No third-party artifact was fetched or opened in producing this report.

---

## Hand-off

**To:** `spec-resolve@vocabcard-hacf` via `orch-lead@vocabcard-hacf`.
**Report:** `spec/active/RedTeam_Report.md`.
**Counts:** 24 findings — **1 Blocker**, 5 High, 11 Medium, 7 Low.
**Blocking compile:** R-01 (P2 "nothing asserted" has no valid implementation; it needs a person answer or a documented refusal path).
**Must be decided before execute:** R-02 (word↔sentence matching rule), R-03 (input identity in `sources`), R-04 (NULL etymology defeats the unique key), R-06 (OEWN attribution carrier). Each changes code, none changes design direction.
**Must be decided before audit can PASS:** R-05 (the 20-word gate's enforcement), R-12 (read-only open).
**Next stage:** `/hyper-resolve` triages every finding and compiles the mission; R-01 is the only one that should stop compilation if it cannot be answered from an existing person row.
