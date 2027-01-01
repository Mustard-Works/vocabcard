# Refusals route by artefact and field class, never by history

**Decision.** A gate failure re-enters the skill that owns the artefact, and ownership is read from the
artefact rather than guessed. `vocab-review` routes every `cards[i].provenance.*` diagnostic to
`vocab-fetch` (fetch is the only skill that writes provenance), every card text diagnostic to
`vocab-draft` (draft owns the text after G3), and anything unattributable to `vocab-draft`, because that
is where a human can see and fix it. `vocab-fetch`'s refusal branch carries the script's refusal line plus
the fetch document's candidate list with indices — the rank document does not exist on a refusal — offers
an override only for a content refusal, and treats `disambiguate.py` exit 2 as a re-ask.

**Why.** "The owner of the artefact" needs evidence no artefact carries: the deck cannot say whether a
field was transcribed or edited, the seal hashes whatever text is present, and the version forbids a new
file format that could record it (R-05). The refusal branch meanwhile named a rank document that is never
produced and an override index nothing supplies (R-04). Field class is decidable from the path alone,
which is all review has; the refusal line plus the candidate list is what the script actually emits.

**Cost.** A provenance field a human edited is still routed to fetch. That is accepted: fetch owns the
field, and a misroute to fetch is cheaper than a review that guesses at history.

**Evidence.** R-04 and R-05 (P1); `disambiguate.py:486`, `:604–632`, `:648–655`; `lint.py`'s and
`validate.py`'s path shapes.
