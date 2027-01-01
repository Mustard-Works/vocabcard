# Roadmap

VocabCard is built in versioned milestones. `## Built` records what a version actually ships;
`## Planned` records what a version is meant to ship. A version moves from Planned to Built when
its work is merged, not when its draft is written.

## Built

- v0.1.0: Repo Scaffold, REUSE Licensing & Deck Schema
- v0.2.0: Kaikki.org Indexer & Fallback Ingestion
  What shipped: `index_kaikki.py` streams one kaikki.org Wiktextract dump into a local SQLite
  index of gloss-bearing senses, with optional Tatoeba CC0 and OEWN 2026 supplement readers, an
  operator denylist and an explicit `--download <kaikki|tatoeba|oewn>` mode; `fetch_word.py` opens
  that index read-only and prints one JSON document per word with definition and example
  provenance or `needs_agent_draft: true`; `tests/test_fetch_word.py` carries the contract cases
  and the fail-closed real-index gate. All seven slices are audited PASS. Released
  2026-12-31 and tagged `v0.2.0`.
- v0.3.0: Grade-Level Disambiguation, Linter & Approval Hash
  What shipped: `disambiguate.py` proposes one sense per word and records the pick, its margin,
  the tie, every exclusion and the example's match kind — a proposal engine with no grade
  signal, which refuses a word whose candidates are all non-definitions or all below the school
  bands' content floor rather than filling it; `approval_hash.py` seals the ten card fields a
  printed card is built from, and `lint.py` checks the seal, the provenance, the licences and
  each week's page arithmetic; `DATA_ATTRIBUTION.md` records the norm tables that were dropped
  for licence reasons and the one that remains unbuilt. All four slices are audited PASS.
  Released 2026-12-31 and tagged `v0.3.0`.
- v0.4.0: Duplex PDF Renderer & Fit Reporting
  What shipped: `render_duplex.py` turns one approved deck into a two-page-per-sheet duplex PDF,
  a self-contained HTML and `fit_report.json`, on the deck's own page size, grid, type scale and
  theme — fronts word-only, backs mirrored cell for cell for a long-edge flip, dashed cut lines.
  The fit gate measures every card and fails the run rather than print a clipped one, proved by
  making it fail; a dark print run is refused as a screen-only theme. The colophon wraps rather
  than ellipsizes the deck's identification, prints exactly the credits the deck's provenance
  calls for, and is gated on the measured painted ink at a stated 0.20in floor. `data/capacity.json`
  records the six band/layout rows as a paired curve: on `k-2` the summed isolated maxima (1,126)
  overstate what the pair carries (643 example characters, 677 in total) by 75%, so the file labels
  the maxima not a budget. The text-budget rule the curve would feed was **not built here**; v0.6.0
  builds it, and the schema grid prose now states the direction in numbers,
  pinned in both suites. All six slices are audited PASS. Released 2026-12-31 and tagged `v0.4.0`.
- v0.5.0: Claude Code Plugin Skills Chain
  What shipped: seven `SKILL.md` files and one ledger node, with no product code — `vocab-core` is a
  reference nothing invokes, and the six steps run intake (`vocab-new`), words to cards
  (`vocab-fetch`), the weekly human gate (`vocab-draft`), the two-script check (`vocab-review`), the
  duplex print (`vocab-render`) and a print-only restyle (`vocab-restyle`) in that fixed order. Each
  skill is a thin contract over the shipped scripts: it reads one artefact, calls named scripts,
  refuses what the product refuses and hands to exactly one successor, so nothing is decided twice
  and no script is edited. The seal records **what a person approved, not who wrote it** — it is a
  digest over ten card text and provenance values, taken only after a `validate.py` run that ran and
  exited 0 — and a card may exist in a deck that is deliberately not yet printable between fetch and
  the end of draft's round. The renderer's five refusals are classified by two facts only, whether
  `fit_report.json` exists and the stderr line, and each routes to the skill or operator that owns
  it. Three limits are stated in the skills rather than left to be found: `vocab-review` cannot tell
  a transcription from an edit and says so; the chain cannot rescue an over-long definition by
  shrinking type; and a `dark` deck is screen-only. The proof is a walk of the whole chain — three
  `k-2` words, one of them a placeholder — reaching a PDF with `pass: true`, zero overflow and the
  refusals and re-seal recorded. All eight slices are audited PASS. Released 2026-12-31 and tagged
  `v0.5.0`.
- v0.6.0: Starter Grade-Band Example Decks
  What shipped: the six starter decks and the text-budget rule that keeps their text printable.
  `lint.py` carries four tests — at most two sentences, a non-empty definition, a four-word example
  floor and a four-word definition minimum — plus one shared per-band maximum in characters on the
  definition and the example together: **369 / 281 / 309 / 309 / 293 / 278** for k-2 / 3-5 / 6-8 /
  9-12 / college / gre, keyed by the deck's `(grid, type_scale)`, the pair the capacity curve
  measured. The rule refuses 4.64–4.99% of the 18,792 buildable senses and gates **before** the seal,
  so a human approves text that already complies; a layout with no measured number is an **error**
  (`budget_unmeasured`), so no deck prints under a rule that silently did not apply. The renderer's
  split term now fails from the same function object. The six decks are **196 cards** — 20 / 24 / 32 /
  32 / 40 / 48 — every card a source text with `modified: false`, every deck sealed, `validate.py`
  exit 0, G4 silent, and each `fit_report.json` `pass: true` with `max_overflow_px: 0` and no empty
  cell. The words are the project's own: the four references the handoff named were read at their
  licence statements and none is usable as a source of text. Stated limits, not gaps to be found: the
  rule refuses and never shortens; the maximum says "this fits the cell", not "this is k-2 language";
  the guarantee is soundness, not completeness; the sentence counter misses a terminator before a
  closing quote; `split.floors` does not disclose the definition minimum; and the seal does not
  enforce the order. All nine slices are audited PASS. Released 2027-01-01 and tagged `v0.6.0`, with the
  v0.5.0 librarian report committed in that tag; after this release nothing ships until TJ says so.

## Planned

- v1.0.0: Production Release & CI Integration
