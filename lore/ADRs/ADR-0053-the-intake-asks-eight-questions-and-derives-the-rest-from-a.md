# The intake asks eight questions and derives the rest from a stated header table

**Decision.** `vocab-new` asks grade band, title, words, page size, grid, theme, type scale and one
permission question — may this deck carry agent-drafted example sentences? It derives
`print.cards_per_page` from the grid's capacity (2 × N), defaults grid and type scale to the band's row
in `data/capacity.json`, writes `description: ""` unless the user offers one, and states
`source_policy.primary_wordlist`, `license` and `dictionary_source` as named defaults. Every default is
quoted back at the end so the user can change it.

**Why.** Six answers cannot produce the schema's twelve required header values; seven were being left to
be invented, two of them load-bearing — `cards_per_page` sets the week arithmetic and must not exceed the
grid's capacity, and `allow_agent_draft_examples` gates the only path by which a no-example card can ever
be completed (R-03). A default nobody chose is what a builder fills with taste, and this version exists
to stop that. `title` is the value v0.4.0's colophon prints, so defaulting it to the band would make every
sheet indistinguishable.

**Cost.** The intake is longer than six questions, and a deck's licence is assumed rather than discussed.
The permission question has no default by design: `false` turns an exampleless word into a dropped word.

**Evidence.** R-03 (P1); `deck.schema.json` header requirements and invariants 2 and 3; `data/capacity.json`
band rows.
