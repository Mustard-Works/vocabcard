# What was planned

Slice OPR.0.3.0.2 (`02-deck-linter`) was compiled with proof contract item 4 asserting that a
two-card deck "lints with exit 0 and prints nothing", as the demonstration that the linter
produces no false positives on a fetch-shaped deck.

# What forced the replan

The item is unsatisfiable for any schema-valid deck. `deck.schema.json` requires `print`, whose
`cards_per_page` has a minimum of 4, and a `week` on every card, so a two-card week leaves two of
the four slots empty and the linter's per-week arithmetic draws exactly one true-positive
`page_fill` warning. The failed build `381ab76..910092c` (loop file
`~/.hacf/vocabcard-hacf/loops/hacf-loop-02-deck-linter.md`, iteration 1 of 5, FAIL) met every
mini-requirement and every other proof item; the audit ruled the defect to be the proof's wording,
not the build, because the linter's answer was correct.

# What changed

Commit `b933b9c` (`HACF-Replan-Of: OPR.0.3.0.2`) split item 4 into two clauses: the two-card deck
must exit 0 with stdout empty and **exactly** the one `page_fill` warning naming the two empty
slots, and a four-card week (the same two cards plus the verb candidate and the first candidate of
a second fetched word) must exit 0 with stdout and stderr both empty — so zero false positives is
proven on a deck that can legitimately be silent. The Confidence Mandate sentence that said the
proof "requires silence" was corrected the same way. Both decks were re-measured on
`.cache/index.sqlite`: `validate.py` and `lint.py --allow-draft` each exit 0, the warning appears
only on the short week. No mini-requirement, code, touch, oracle or other proof item changed, and
the slice passed audit afterwards.
