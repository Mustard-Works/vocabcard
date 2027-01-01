---
id: OPR.0.5.0.1
slice: 01-core-reference
mission: release-0.5.0
status: active
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Write the reference skill every step skill points at \u2014 scripts, exit codes, paths, the nine-row card mapping, the index build and the refusal list \u2014 and create the ledger node the chain owns."
depends_on: []
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: compiled
node_id: skill_chain
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/SKILL.md]
hacf_oracle: null
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.5.0 `vocab-core` — the one lookup table the other six cite

## Intent

Write the reference skill every step skill points at: which script does what, every exit code, where the schema, fonts, content list, capacity table and templates live, the nine-row card mapping, how the index is built, and what the product refuses — and create the one ledger node the chain owns.

## Covers

none: it is the reference the six step skills cite, and it delivers no user story of its own.

## 1. The Confidence Mandate

**Score: 9/10.** Every fact this file states already exists in the shipped scripts, `deck.schema.json`, `data/capacity.json` and the v0.5.0 SuperPRD's §5.1 and §5.6; the slice is transcription with one verification (each flag against `--help`, each render refusal against the source). The withheld point is that a reference is only correct at the moment it is written: check 3 of the mission re-runs the `--help` comparison at audit, and a drift there is the failure this file exists to prevent.

## Mini-requirements

1. Create the ledger node `skill_chain` before any skill file exists: `python3 .agents/scripts/hyper_ledger.py ensure-node --id skill_chain --dimension Module --member-of vocabcard --files <the seven SKILL.md paths> --depends-on deck_schema,deck_validator,sense_ranker,deck_linter,approval_hash,duplex_renderer`. Record `hyper_ledger.py show` and `hypergraph_updater.py`'s blast radius in the proof.
2. Write `plugins/vocabcard/skills/vocab-core/SKILL.md` with YAML frontmatter: `name: vocab-core` and a `description` that says it is the shared reference and is not invoked as a step.
3. A script table naming the six scripts the chain calls — `fetch_word.py`, `disambiguate.py`, `validate.py`, `lint.py`, `approval_hash.py`, `render_duplex.py` — each with its exact invocation shape and its exit codes, copied from SuperPRD §5.1 and verified flag by flag against that script's `--help`.
4. A paths table: `schemas/deck.schema.json`, the two bundled faces and their licence texts under `fonts/`, `data/content_flags.txt`, `data/capacity.json`, `templates/`, and `.cache/index.sqlite`.
5. The index section: how `index_kaikki.py` fetches and builds, where the database goes, that **no skill runs it**, and R-13's sentence — the build bounds supplement examples to 4–15 words from its own metadata while Wiktionary dump examples are unbounded (maximum 113 tokens in the staged index), so any future length budget must name which source it governs.
6. The nine-row card mapping of SuperPRD §5.6, table verbatim, including `pos` → `part_of_speech` and the placeholder's three substituted values.
7. The five `render_duplex.py` exit-1 stderr lines, each quoted from the script's source with its `file:line`, so `vocab-render` classifies by transcription rather than guesswork.
8. The refusal list of SuperPRD §5.8, in plain sentences, each with its named next step.
9. A plain statement that it is **not a step in the chain**, names no successor, and that the other six cite it rather than restating it.
10. No other file changes; no script runs from this skill.

## 3. Implementation Plan (Task List)

- [ ] Run `ensure-node` with the seven file globs and the six `depends_on` edges; paste `hyper_ledger.py show`.
- [ ] Write the frontmatter and the "this is not a step" statement.
- [ ] Transcribe the script table; check every flag against `--help`.
- [ ] Transcribe the paths table and the index section, with R-13's sentence.
- [ ] Transcribe the nine-row mapping table.
- [ ] Read `render_duplex.py`'s `require_approved`, `read_layout`, `resolve_browser`, `check_fonts` and `main`, and quote the five exit-1 lines with their `file:line`.
- [ ] Write the refusal list.
- [ ] Run the mission's check 1, 2 and 3 against this file and paste the output.

## 4. The Negative Space (Constraints)

- **DO NOT** name a successor or present a "next step"; this file is a reference.
- **DO NOT** restate a rule the other six need in a different wording — they cite this file, and a second wording is a second fact.
- **DO NOT** invent a flag, an exit code or a path; every value is read from the script or the tree.
- **DO NOT** run any script from this skill, including `index_kaikki.py`.
- **DO NOT** state a length rule as a rule; R-13 allows one descriptive sentence about the index build's existing filter and nothing more.
- **DO NOT** edit `spec/compiled/architecture.yml` by hand; `ensure-node` is the only writer.

## Proof contract

- [ ] `hyper_ledger.py show` lists `skill_chain` as a Module with `member_of: vocabcard` and the six dependencies, pasted.
- [ ] The frontmatter parses as YAML, `name` is `vocab-core` and matches the directory, and `description` is non-empty — pasted.
- [ ] Every script and every flag the file cites appears in that script's `--help`; the comparison is pasted (mission check 3).
- [ ] The five `render_duplex.py` exit-1 stderr lines are quoted with `file:line`, and a run of the mission's check 4 shows the exit codes cited match §5.1 — pasted.
- [ ] The nine-row mapping table in the file matches SuperPRD §5.6 row for row — pasted side by side.
- [ ] The file contains the sentence that it is not a step and names no successor, and `hyper_stories.py` output shows it listed with its `none:` reason — pasted.

## Source material

- `spec/active/Draft_PRD.md` §§5.1, 5.4, 5.8
- `spec/active/RedTeam_Report_v0.5.0.md` R-09, R-11, R-13
- `plugins/vocabcard/skills/vocab-core/scripts/*.py`, `schemas/deck.schema.json`, `data/capacity.json`
- `missions/release-0.5.0/SPEC.md` §5.6, §5.8, §5.11

## Intent visual

N/A — a reference document.

## Status

- compiled

## Dependencies

- (none)
