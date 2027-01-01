---
id: OPR.0.5.0.7
slice: 07-restyle
mission: release-0.5.0
status: active
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Write the restyle skill: the print block is the only thing it may change, a preview comes first, and it re-enters review and render without re-approving text."
depends_on: [OPR.0.5.0.6]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: compiled
node_id: skill_chain
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-restyle/SKILL.md]
hacf_oracle: null
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.5.0 `vocab-restyle` — the print block only, preview first

## Intent

Write the restyle skill: the `print` block is the only thing it may change, a single-card preview comes before any full render, and it re-enters review and render without re-approving text.

## Covers

US7

## 1. The Confidence Mandate

**Score: 9/10.** The ten sealed fields and the five print fields are disjoint by construction — the seal covers text and provenance, the print block is untouched by it — so "no re-approval needed" is a fact about the schema rather than a promise, and the red team measured that `--preview` exits 0 on an overflow. The withheld point is the page-fill warning, which restyle can trigger again by changing the grid; the skill must say when it re-asks and when it does not.

## Mini-requirements

1. YAML frontmatter: `name: vocab-restyle`, a `description` naming print-only changes with a preview first.
2. The only editable keys are `print.page_size`, `print.grid`, `print.cards_per_page`, `print.type_scale`, `print.theme` — and `type_scale` may also change on the deck. State that a card, its text, its provenance and its hash are out of reach.
3. After any change, preview the worst-looking card with `render_duplex.py <deck> --out build/ --preview N` and show it. State that `--preview` exits 0 on an overflow by design, so it informs and never gates, and that it is the only way to see a `dark` card.
4. Re-enter `vocab-review` and then `vocab-render`, because a new grid changes the fit and the per-week page arithmetic. Never hand straight to render.
5. State that a restyle needs no re-approval, and why: the seal covers ten text and provenance fields, none of which this skill touches.
6. Handle the renderer's print-block refusal: when `render_duplex.py` exits 1 with no `fit_report.json` and a print-block line, the deck returns here — the skill that made the change fixes it, not `vocab-draft`, which owns no print field.
7. On a `cards_per_page` or `grid` change, say whether the previous G4 page-fill acceptance still applies: within the same session it does not need re-asking unless the page arithmetic changed; in a fresh session it is asked again, because no field records it.
8. Hand to `vocab-review` on a completed restyle, and say the chain continues to render from there.
9. No other file changes.

## 3. Implementation Plan (Task List)

- [ ] Write the frontmatter and the five editable keys.
- [ ] Write the preview-first rule with its exit-0 note.
- [ ] Write the re-entry path through review and render.
- [ ] Write the no-re-approval statement and its reason.
- [ ] Write the print-block refusal's return path.
- [ ] Write the page-fill re-ask rule.
- [ ] Exercise a size change and a grid change on the walk's deck, and paste both transcripts.

## 4. The Negative Space (Constraints)

- **DO NOT** edit a card, a definition, an example, a provenance field or an `approval_hash`.
- **DO NOT** re-run the seal; a restyle has nothing to seal.
- **DO NOT** offer a full render before the preview.
- **DO NOT** treat `--preview`'s exit 0 as evidence the deck fits.
- **DO NOT** send a print-block refusal to `vocab-draft`.
- **DO NOT** claim the renderer will resize text to make a grid work.

## Proof contract

- [ ] The frontmatter parses, `name` matches the directory, `description` is non-empty — pasted.
- [ ] A page-size change is applied to the walk's deck, the preview is pasted with its exit code, and the `print` block is shown before and after with every card field unchanged — pasted.
- [ ] A grid change that breaks `cards_per_page` is pasted: the renderer's exit 1 with no `fit_report.json`, the return to this skill, the corrected print block, and the successful re-render.
- [ ] The preview on an over-long card is shown exiting 0, proving it did not gate — pasted.
- [ ] A `git diff` over the deck shows changes confined to the `print` block — pasted.
- [ ] The review re-entry is pasted with its exit code.

## Source material

- `spec/active/Draft_PRD.md` §§5.3, 5.4, 5.5
- `spec/active/RedTeam_Report_v0.5.0.md` R-06, R-08
- `plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py`
- `missions/release-0.5.0/SPEC.md` §5.4, §5.5

## Intent visual

N/A — a print-settings contract.

## Status

- compiled

## Dependencies

- OPR.0.5.0.6
