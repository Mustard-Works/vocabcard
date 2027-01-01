# The chain writes text in exactly three categories, and the third is one agent-authored example

**Decision.** What a skill may write is an exhaustive list: (1) transcription — card fields copied from a
script's JSON by the nine-row mapping, plus `words.txt`; (2) the header, from the user's answers and the
stated default table; (3) one agent-authored example sentence per card, only where the fallback left
none, only when `source_policy.allow_agent_draft_examples` is true, always marked
`example_source: agent_draft`, always signed off at G3. Definitions, senses, licences and layout values
are never authored by any skill.

**Why.** The draft claimed no skill authors text and then gave `vocab-draft` a synthetic-example writer, so
the version's central invariant was false by design — and its own proof walk could include a card that
violated it (R-09). The `agent_draft` enum value exists precisely to mark invented prose, which is the
admission the absolute wording denied. The mapping, meanwhile, was described as "field-for-field" when
the fetch document has no provenance object at all, so the one transcription the invariant rests on was
stated as a copy that cannot be performed literally (R-11).

**Cost.** The invariant is weaker than "no skill authors text" and stronger for it; a reader now knows
exactly which sentence on a card is nobody's dictionary.

**Evidence.** R-09 and R-11 (P1, P2); `deck.schema.json`'s `example_source` enum; `fetch_word.py:245–266`.
