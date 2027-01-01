---
id: OPR.0.5.0.6
slice: 06-render-and-fit
mission: release-0.5.0
status: active
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Write the render skill: run the renderer, classify all five exit-1 causes by their artefact and line, read the fit report only when it exists, and state the dark refusal with the HTML it leaves."
depends_on: [OPR.0.5.0.5]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: compiled
node_id: skill_chain
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-render/SKILL.md]
hacf_oracle: null
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.5.0 `vocab-render` — five refusals, five artefacts, five next steps

## Intent

Write the render skill: run the renderer, classify all five exit-1 causes by the artefact each leaves and the line each prints, surface the fit report only when it exists, and state the dark refusal with the HTML it leaves behind.

## Covers

US6

## 1. The Confidence Mandate

**Score: 9/10.** The five exit-1 causes are read from `render_duplex.py`'s `main`, `require_approved`, `read_layout`, `resolve_browser` and `check_fonts`, and each has a distinct artefact or line; `vocab-core` carries the five lines verbatim, so this skill classifies by transcription. The withheld point is the end-to-end render, which no earlier pass has run on a dark deck and a print-block error both — the proof walks all three refusal paths rather than one.

## Mini-requirements

1. YAML frontmatter: `name: vocab-render`, a `description` naming the duplex PDF, the fit report and the print instructions.
2. Run `render_duplex.py <deck> --out build/` — nothing else, and never with a guessed flag.
3. On exit 0, report the sheet count, the page size and the print instructions: double-sided, flip on long edge, 100% / actual size, cut on the dashed lines. State that the renderer writes `<deck>.pdf`, `<deck>.html` and `fit_report.json`.
4. On exit 1, classify by two facts only: whether `fit_report.json` exists, and the stderr line. Write the five rows: a card whose `approval_hash` is null → `vocab-draft`, naming `card N` from the line; a print block that cannot be laid out → `vocab-restyle`; no Chromium → the operator; a face that did not load → the operator; `pass: false` → `vocab-draft` with the report's `n` and `overflow_px` per card. Read the report **only** when the file exists; otherwise the stderr line is the artefact.
5. Quote the five stderr lines exactly as `vocab-core` records them, and state that a line matching none of them is reported verbatim and sent to the operator rather than guessed at.
6. On exit 2 with a dark deck, repeat the renderer's one-line refusal, state that `<deck>.html` was written before the refusal and is viewable, and offer `--preview`.
7. State that `--preview N` exits 0 on an overflow by design, so it informs and never gates, and that it is the only path that renders a dark card.
8. Never suggest shrinking type, editing the deck or changing the theme of a print run; the renderer will not resize text and the theme is a restyle decision.
9. Hand to the user to print on success, and to the skill named by the classification on a refusal.
10. No other file changes.

## 3. Implementation Plan (Task List)

- [ ] Write the frontmatter and the single invocation.
- [ ] Write the exit-0 report with the print instructions.
- [ ] Write the classification rule and the five rows, matching `vocab-core`'s quoted lines.
- [ ] Write the exit-2 dark refusal with the written HTML.
- [ ] Write the preview rule and the refusal to suggest resizing.
- [ ] Run the renderer on the walk's deck and paste the exit 0 output and the report.
- [ ] Exercise the print-block refusal, the fit failure and the dark refusal, and paste each transcript.

## 4. The Negative Space (Constraints)

- **DO NOT** read `fit_report.json` without checking that it exists.
- **DO NOT** suggest shrinking type, trimming the deck, or switching theme to make a print succeed.
- **DO NOT** run the renderer with `--chromium` pointed at a path the operator did not give.
- **DO NOT** treat an exit-2 usage error as a dark-deck refusal without the renderer's own line.
- **DO NOT** claim the preview gates anything.
- **DO NOT** edit the deck or the print block.

## Proof contract

- [ ] The frontmatter parses, `name` matches the directory, `description` is non-empty — pasted.
- [ ] The walk's render exits 0 and the output is pasted with the sheet count, page size and print instructions.
- [ ] The five exit-1 lines in the skill match `vocab-core`'s quotes and the script's source, each with its `file:line` — pasted.
- [ ] A fit failure is pasted: exit 1, `fit_report.json` present, the failing cards named with `n` and `overflow_px`, routed to `vocab-draft`.
- [ ] A print-block error (a restyle to `2x2` with `cards_per_page: 8`) is pasted: exit 1, no `fit_report.json`, routed to `vocab-restyle`.
- [ ] The dark deck is pasted: exit 2, the one-line refusal, `<deck>.html` shown to exist, and `--preview` offered.
- [ ] `--preview` on an over-long card is pasted: exit 0, with the overflow reported and no gate.

## Source material

- `spec/active/Draft_PRD.md` §§5.4, 5.5, 5.7
- `spec/active/RedTeam_Report_v0.5.0.md` R-06
- `plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py`
- `missions/release-0.5.0/SPEC.md` §5.7

## Intent visual

N/A — a CLI contract.

## Status

- compiled

## Dependencies

- OPR.0.5.0.5
