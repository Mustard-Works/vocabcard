---
id: OPR.0.3.0.1
slice: 01-approval-hash
mission: release-0.3.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Seal an approved card with a canonical SHA-256 over the ten fields that decide what it prints and credits, and stamp or re-stamp a deck only after the written bytes have been verified through the canonical loader."
depends_on: []
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: approval_hash
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py, tests/test_approval_hash.py]
hacf_oracle: [[uv, run, pytest, tests/test_approval_hash.py]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.3.0 approval seal — ten-field canonical SHA-256 and verified stamping

## Intent

Seal an approved card with a canonical SHA-256 over the ten fields that decide what it prints and credits, and stamp or re-stamp a deck only after the written bytes have been verified through the canonical loader.

## Covers

US4

## 1. The Confidence Mandate

**Score: 10/10.** The canonical form is fixed key by key in mission §5.5, the loader is named (`validate.load_deck`), and every failure class has a named exit. The one thing this slice cannot self-verify is whether ruamel's round-trip writer re-emits an authored deck byte-for-byte; that is measured in the proof (a CRLF deck's byte diff) rather than promised, and a re-emitted diff is a recorded risk (R-23), not a defect.

## Mini-requirements

1. `approval_hash.py <deck.yaml> [--write] [--re-approve]` computes the canonical digest over exactly ten keys — `definition`, `definition_dump_date`, `definition_license`, `definition_url`, `example_id`, `example_license`, `example_sentence`, `example_source`, `part_of_speech`, `word` — serialised with `json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)`, encoded UTF-8, hashed with `hashlib.sha256`, rendered as 64 lowercase hex characters. `example_id` is a string or JSON `null` and its null is part of the form.
2. Normalisation is Unicode NFC and nothing else — no strip, no whitespace collapse — so an NFC-equivalent respelling of the same text seals identically and any edit that survives NFC does not.
3. Default mode prints one line per card in deck order to stdout, `card <n>: <hex> null|match|MISMATCH`, and exits 1 if any card is `MISMATCH`, else 0.
4. `--write` stamps cards whose `approval_hash` is null through ruamel's round-trip loader (`typ="rt"`) so comments and key order survive; it writes a sibling temporary file, `flush`es and `fsync`s it, copies the original deck's mode onto it, re-reads the written bytes with `validate.load_deck`, confirms every stamp, and only then publishes with `os.replace` followed by a directory `fsync`. A failed verification exits 1, leaves the deck untouched and removes the temporary file. When nothing needs stamping, no temporary file is created and the deck is not replaced. Each stamp is announced on stderr as `card N: stamped <hex>`.
5. `--re-approve` is required to re-stamp a non-null mismatch, announces each as `card N: re-approved <old> -> <new>`, and without it a mismatch exits 1 with nothing written. `--re-approve` without `--write` exits 2.
6. A card missing any of the ten fields, a field that is not a string (except `example_id`), an `example_source` outside `{wiktionary, tatoeba-cc0, oewn-2026, agent_draft}`, or a string that cannot encode to UTF-8 (a lone surrogate) exits 1 naming the card and the field, with nothing written and no traceback.
7. `validate.py`'s `load_deck` is imported from the script's own directory with `importlib.util.spec_from_file_location` — one loader implementation shared with the validator, not a copy. The module runs no JSON Schema pass and asserts no semantic invariant.
8. `tests/test_approval_hash.py` covers the eleven cases of mission §5.8, each with its input built inline in `tmp_path` or as a literal string, and the suite reads no fixture directory.
9. No other product file changes; no dependency is added.

## 3. Implementation Plan (Task List)

- [x] Write the canonical form and the digest function; document the ten keys and where each value is read from in the module docstring.
- [x] Add default (print) mode with the per-card line and the mismatch exit rule.
- [x] Add `--write` with the round-trip loader, the temporary file, fsync, mode preservation, canonical verification and `os.replace`.
- [x] Add `--re-approve`, its announcements and the usage exit.
- [x] Add the malformed-card and unencodable-value refusals, each naming card and field.
- [x] Write the eleven test cases and run `uv run pytest tests/test_approval_hash.py`.
- [x] Run the proof commands and paste their output.

## 4. The Negative Space (Constraints)

- **DO NOT** hash a value read through a loader other than `validate.load_deck`; `--write` may *write* through `rt` but must *verify* through the canonical loader.
- **DO NOT** strip, fold or collapse whitespace as part of normalisation; NFC is the whole rule.
- **DO NOT** validate the deck, run JSON Schema, or assert a semantic invariant here — `validate.py` and `lint.py` own those.
- **DO NOT** re-stamp a non-null hash without `--re-approve`, and never write a deck whose verification failed.
- **DO NOT** leave a temporary file behind on any failure path.
- **DO NOT** add a lock: this is a single-file, human-edited artefact and v0.3.0 states single-writer instead (mission R-15).

## Proof contract

- [x] `uv run pytest tests/test_approval_hash.py` exits 0 with every case named in the output.
- [x] A known-answer vector: the test builds the ten-key canonical JSON itself, hashes it with `hashlib`, and the tool's digest equals it; both digests pasted.
- [x] `--write` over a commented deck with null hashes stamps every card, comments and key order survive, the parsed document is otherwise equal, the file mode is unchanged before and after (`stat` output pasted), and a second run reports `match` for every card.
- [x] The same deck stamped, then re-verified through `validate.load_deck`, shows no digest disagreement; `approval_hash.load_deck.__code__ is validate.load_deck.__code__` is asserted and the assertion's output pasted.
- [x] A read-only directory leaves the original deck byte-identical (sha256 before and after pasted) with no temporary file left in the directory listing.
- [x] `definition: 2024`, a lone surrogate and `example_source: invented` each exit 1 naming the card and the field, write nothing, and raise no traceback (transcript pasted).
- [x] A real-shaped card assembled from `fetch_word.py --db .cache/index.sqlite --word plant` candidate 0 is sealed; the exact command, the card's ten canonical values and the digest are pasted, with the source document's provenance noted.
- [x] The CRLF byte-diff measurement: `--write` on a CRLF deck, the byte difference before and after recorded (R-23).

## Source material

- `missions/release-0.3.0/SPEC.md` §5.5, §5.8, §5.12 (R-04, R-06, R-12, R-13, R-14, R-15, R-23, R-24), §6
- `plugins/vocabcard/skills/vocab-core/scripts/validate.py` (`_new_yaml`, `load_deck`, `MAX_DECK_BYTES`, `MAX_ALIAS_TOKENS`)
- `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json` (`approval_hash`, `provenance`)
- `spec/active/RedTeam_Report.md` §9, §13

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- none
