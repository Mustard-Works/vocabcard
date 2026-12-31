---
id: OPR.0.1.0.5
slice: 05-deck-validator-and-tests
mission: release-0.1.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Reject an invalid deck with one structured line per error and prove every positive and negative contract case in tests that run through the locked environment on the declared 3.10 floor."
depends_on: [OPR.0.1.0.1, OPR.0.1.0.4]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: deck_validator
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/validate.py, tests/test_schema.py]
hacf_oracle: [[uv, run, pytest, tests/test_schema.py], [uv, run, "--python", "3.10", pytest, tests/test_schema.py]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: Deck validator and its contract tests

## Intent

Reject an invalid deck with one structured line per error and prove every positive and negative contract case in tests that run through the locked environment on the declared 3.10 floor.

## Covers

US3, US4, US5

## 1. The Confidence Mandate

**Score: 9/10.** The validator contract is fixed by mission §5.4 and the test set by §5.5; every negative case is named and every semantic check has a both-direction test where one exists. The two variables are the person's `grid` / `cards_per_page` decision (changes the R-02 test pair) and the ruamel minor version (recorded in the proof, not guessed).

## Mini-requirements

1. `validate.py` reads the schema (`--schema` or the sibling path), loads the deck with `YAML(typ="safe", pure=True)`, validates with `Draft202012Validator.iter_errors`, and prints one sorted `<json-path>: <message>` line per error to stderr.
2. It runs the four semantic checks by name: `n` unique across the deck; `cards_per_page ≤ rows × columns`; `agent_draft` requires `allow_agent_draft_examples: true`; `definition_dump_date` is a real date.
3. It handles the unreadable deck, invalid schema, duplicate YAML key, multi-line parser message, default-schema path and control-character cases exactly as mission §5.4 says; an `additionalProperties` error is asserted at the parent path.
4. `tests/test_schema.py` covers every positive and negative case in mission §5.5, including the schema-completeness test, and has no fixture files.
5. `uv run pytest tests/test_schema.py` and `uv run --python 3.10 pytest tests/test_schema.py` both pass; `uv run ruff check .` and `uv run ruff format --check .` exit 0.

## 3. Implementation Plan (Task List)

- [x] Write `validate.py` per §5.4: schema read, pinned loader, iter_errors, semantic checks, escaping, exit codes.
- [x] Write the test module: valid deck, every enum member, boundaries, then every negative case with its expected path.
- [x] Add the schema-completeness test (field-name and enum-list comparison against the handoff literal).
- [x] Add the no-`--schema` test and the `additionalProperties` parent-path test.
- [x] Run both pytest invocations and both ruff commands; record exit codes and the ruamel version.
- [x] Confirm no `tests/fixtures/` or `tests/candidate_outputs/` file was written.

## 4. The Negative Space (Constraints)

- **DO NOT** write fixture files; decks are inline YAML strings.
- **DO NOT** make a network call or write a file from the validator.
- **DO NOT** report an invalid or unreadable schema as a deck error; it is a validator failure naming the schema path.
- **DO NOT** assert `cards[0].sentence` for an `additionalProperties` error; the library reports the parent (`cards[0]`).
- **DO NOT** let a parser traceback or a multi-line message escape the one-line contract.
- **DO NOT** print raw control characters from a deck value.
- **DO NOT** weaken a negative test to make it pass; fix the validator.

## Proof contract

- [ ] `uv run pytest tests/test_schema.py` exits 0; the proof records the command and exit code.
- [ ] `uv run --python 3.10 pytest tests/test_schema.py` exits 0.
- [ ] `uv run ruff check .` and `uv run ruff format --check .` exit 0.
- [ ] A valid deck exits 0; each negative case exits 1 with the expected path in stderr.
- [ ] The no-`--schema` test passes (the default sibling schema path is exercised).
- [ ] The `additionalProperties` test asserts the parent path.
- [ ] The schema-completeness test passes against the handoff's field and enum lists.
- [ ] A value carrying an ESC control character is printed escaped on one line.
- [ ] The proof records the ruamel.yaml version actually resolved by `uv.lock`.

## Source material

- `missions/release-0.1.0/SPEC.md` §5.3, §5.4, §5.5
- `docs/handoff/v0.1.0.md` ("validate.py CLI Signature")
- `spec/active/RedTeam_Report.md` R-02, R-03, R-06, R-07, R-08, R-09, R-17, R-19, R-20

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- OPR.0.1.0.1
- OPR.0.1.0.4
