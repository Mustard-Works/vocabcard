# Card n is unique across the whole deck

**Finding:** R-07 (Medium) — "unique within the deck" left multi-week numbering undefined; the
v0.6.0 starter decks are multi-week, so per-week numbering was rejected and whether `n` is printed
was unstated.

**Decision:** `n` is unique across the whole deck (global across weeks) and need not be contiguous;
`n` is the stable identifier, not necessarily the printed number — the v0.4.0 renderer derives
per-week display ordinals from position. A negative test reuses an `n` in week 2.

**Why:** The product model is one sheet per week and the starter decks span weeks; changing this
after decks exist would force renumbering.

**Owner:** resolve (mission trade-off log R-07).
