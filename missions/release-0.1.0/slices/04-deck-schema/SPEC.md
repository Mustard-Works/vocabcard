---
id: OPR.0.1.0.4
slice: 04-deck-schema
mission: release-0.1.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Freeze the handoff's deck contract as a strict JSON Schema 2020-12 document with every field, enum, range and cross-field constraint the later stages depend on."
depends_on: []
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: deck_schema
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json]
hacf_oracle: [[uv, run, python, "-c", "import json, pathlib; json.loads(pathlib.Path('plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json').read_text())"]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: Authoritative deck JSON Schema

## Intent

Freeze the handoff's deck contract as a strict JSON Schema 2020-12 document with every field, enum, range and cross-field constraint the later stages depend on.

## Covers

US4

## 1. The Confidence Mandate

**Score: 10/10.** Every field, enum, range and added constraint is specified in mission §5.3, transcribed from `docs/handoff/v0.1.0.md` and the Red Team's decided fixes. The schema is data, not behaviour; the validator and tests that exercise it are the next slice. The one variable is the person's `grid` / `cards_per_page` decision (mission R-02), which changes one semantic note, not the field set.

## Mini-requirements

1. `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json` declares `$schema` 2020-12, `$id`, `title` and a `description` that states the compatibility policy (R-13) and the `grid` / `cards_per_page` precedence (R-02).
2. The top level, `print`, `source_policy`, card and `provenance` objects carry exactly the fields in mission §5.3, with `additionalProperties: false` on each.
3. All enums, `minLength`, patterns, `minimum`, `minItems: 1` and `maxItems: 1000` match mission §5.3: `definition_url` `^https://`; `definition_dump_date` `^[0-9]{4}-[0-9]{2}-[0-9]{2}$`; the three licence strings `minLength: 1`; `part_of_speech` `minLength: 1` with the Wiktextract vocabulary in `description` (R-06).
4. The four cross-field invariants are named in the schema `description` as validator checks, not JSON Schema keywords.
5. No field or enum member is added or omitted relative to the handoff's lists.

## 3. Implementation Plan (Task List)

- [x] Transcribe the handoff's field and enum lists into the schema.
- [x] Add the §5.3 constraints and `additionalProperties: false` to every object.
- [x] Write the `description`: compatibility policy, `grid` precedence, POS vocabulary, cross-field invariant names.
- [x] Check the field/enum sets against the handoff lists with a one-off script; record its output in the proof.
- [x] Confirm the JSON parses and `$schema` is `https://json-schema.org/draft/2020-12/schema`.

## 4. The Negative Space (Constraints)

- **DO NOT** add a top-level `deck_version` (R-13 defers it to the first breaking change).
- **DO NOT** turn `part_of_speech` into an enum; the handoff gives no enum and an invented one rejects valid later data.
- **DO NOT** add fields beyond the handoff's lists.
- **DO NOT** encode `n` uniqueness or the policy rule in JSON Schema keywords they cannot express; name them as validator checks.
- **DO NOT** loosen any constraint the Red Team added.

## Proof contract

- [x] `uv run python -c "import json, pathlib; json.loads(pathlib.Path('plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json').read_text())"` exits 0.
- [x] `$schema` is `https://json-schema.org/draft/2020-12/schema`.
- [x] Every object has `additionalProperties: false`.
- [x] The field-name and enum-member sets equal the handoff's lists; the proof records the comparison output.
- [x] The `description` states the compatibility policy, the `grid` precedence, the POS vocabulary and the four validator invariants by name.
- [x] `cards` has `minItems: 1` and `maxItems: 1000`; `cards_per_page` is 4–12.

## Source material

- `missions/release-0.1.0/SPEC.md` §5.3, §5.11
- `docs/handoff/v0.1.0.md` ("deck.schema.json Required Top-Level Fields", "Card Object Required Fields")
- `spec/active/RedTeam_Report.md` R-02, R-06, R-07, R-13, R-19, R-20

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- (none)
