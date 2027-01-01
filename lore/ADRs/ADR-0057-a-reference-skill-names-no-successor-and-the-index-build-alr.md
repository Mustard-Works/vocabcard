# A reference skill names no successor, and the index build already bounds one example source

**Decision.** `vocab-core` is a reference, not a step: it names no successor, says so in plain words, and
the chain table records its handoff as the user's choice. The six step skills each name exactly one
successor. Separately, `vocab-core`'s index section carries one descriptive sentence: the index build
bounds supplement examples to 4–15 words from its own metadata while Wiktionary dump examples are
unbounded (maximum 113 tokens in the staged index), so any future length budget must name which of the
three example sources it governs. No constant changes and the definition/example budget stays
unassigned.

**Why.** `vocab-core`'s handoff was described three ways — "any", "none", and "each body names its next
skill" — inside one acceptance table, which a builder resolves the wrong way at no cost to itself
(R-12). And the budget seam was clean on paper but blind to the pipeline underneath it: the product
already drops long supplement examples before the linter can see them, so a future budget written into
`lint.py` would be the second budget with the first invisible (R-13).

**Cost.** None that is not already stated: the seam is preserved, the decision stays the owner's, and one
sentence is added to a reference rather than a rule to a script.

**Evidence.** R-12 and R-13 (P2); `index_kaikki.py:1098`, `:1129`; the staged index's
`max_example_words: 15`.
