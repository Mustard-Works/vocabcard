# cards_per_page is capped by the grid's capacity

**Finding:** R-02 (High) — `print.grid` already determines a page's capacity (2x2 = 4 … 2x6 = 12)
while `print.cards_per_page` is an independent 4–12 integer, so `grid: 2x2` with
`cards_per_page: 12` validated and a contradictory deck was valid for three releases.

**Decision:** `validate.py` requires `cards_per_page <= rows × columns` of `grid`. `grid` is the
physical capacity; `cards_per_page` is the requested placement count, so a deliberately partial
sheet stays expressible. The precedence is stated in the schema `description`, and two tests cover
at-capacity and over-capacity decks.

**Evidence:** Person answer row `qitem-20261231021938-3e7cc806a4df34a7`, `grid-cards: "b"`,
answered 2026-12-31T02:22Z.

**Why:** Deferring the contradiction to the v0.4.0 renderer would make v0.1.0 tell authors a deck
is valid that a later version must reject or silently reinterpret.
