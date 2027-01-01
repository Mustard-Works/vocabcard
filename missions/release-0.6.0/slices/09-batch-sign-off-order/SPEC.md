---
id: OPR.0.6.0.9
slice: 09-batch-sign-off-order
mission: release-0.6.0
status: active
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Rewrite vocab-draft's starter-deck batch sign-off paragraph to the order the chain has: previews and reachable provenance before the sign-off, the sheet and its fit_report.json after the seal."
depends_on: [OPR.0.6.0.2, OPR.0.6.0.3]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: compiled
node_id: skill_chain
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-draft/SKILL.md]
hacf_oracle: null
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.6.0 slice 09 — the batch sign-off paragraph, in the order the chain actually has

## Intent

Rewrite `vocab-draft`'s starter-deck batch sign-off paragraph — shipped at `a0222b3` and audited with slice 02 — so it states the order the chain has: previews and reachable provenance **before** the sign-off, the sheet and its `fit_report.json` **after** the seal.

## Covers

US9

## 1. The Confidence Mandate

**Score: 9/10.** The defect is measured, not stylistic: the shipped sentence tells a reader to present "every card with its nine provenance fields and the rendered sheet once, take one sign-off for the batch, then `validate.py` → `lint.py` → `approval_hash.py --write`", and the renderer refuses an unsealed deck (`card 1 is not approved (approval_hash is null); use --preview 1`), so the sheet it asks for cannot exist at the moment it asks for it. The withheld point is the paragraph's neighbour — the human-edit licence reading — which is correct and must not move.

## Mini-requirements

1. Rewrite the starter-deck batch sign-off paragraph in `vocab-draft/SKILL.md` (`:48–53`) to the amended order, and to nothing else: **before** the sign-off the batch carries the cards as text and as per-card previews (`render_duplex.py --preview N`, the only render an unsealed deck permits), with every card's nine provenance fields **reachable from the presentation** — the deck file and the artefact that prints them are named, not transcribed; **after** the seal (`validate.py` exit 0 → `approval_hash.py --write`) come the sheet, its `fit_report.json` and the deck README. State that **reachable is not transcribed**, because a presentation that names no artefact has shown nothing — that is how slice 03's batch was signed off with no provenance attached. State that **the sheet cannot precede the seal**, because the renderer refuses an unapproved deck. Leave the human-edit licence reading beside the edit path untouched, and do not restate the rule as prose: it lives in `lint.py`.

## 3. Implementation Plan (Task List)

- [ ] Read the shipped paragraph (`vocab-draft/SKILL.md:48–53`) and the amended requirement 5 of slices 03–08, then rewrite the paragraph to that order.
- [ ] Quote the before and after in `PROOF.md`, with the renderer's refusal line as the reason the old order was impossible.

## 4. The Negative Space (Constraints)

- **DO NOT** change the seal, `--re-approve`, or G4 anywhere: this slice rewrites one paragraph's order.
- **DO NOT** touch the human-edit licence reading, the weekly-round rules, or any other paragraph.
- **DO NOT** restate the text rule as a gate in prose; cite `lint.py`.
- **DO NOT** edit `examples/**`, `wordlists/**`, `lint.py`, `render_duplex.py` or a deck slice's SPEC.

## Proof contract

- [ ] The paragraph before and after, with file and line, and the renderer's `card 1 is not approved … use --preview 1` line quoted as the reason the paragraph's old order could not be carried out.

## Source material

- `missions/release-0.6.0/SPEC.md` §5.5 (the order) and §5.7 (batch sign-off)
- `plugins/vocabcard/skills/vocab-draft/SKILL.md` `:48–53` (as shipped at `a0222b3`)
- `plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py` (the unsealed-deck refusal)

## Intent visual

N/A — one paragraph of skill prose.

## Status

- compiled

## Dependencies

- OPR.0.6.0.2
- OPR.0.6.0.3
