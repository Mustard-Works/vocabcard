# What was planned

Slice OPR.0.2.0.3 (`03-supplements`) was compiled with proof contract item 4 asserting that
`Plants` associates with the key `plant` and `planted` does not — the demonstration of the
supplement matching rule on real-shaped sentences.

# What forced the replan

The sentence is unsatisfiable under the rule the same slice must implement. Mini-requirement 3,
mission §5.7 and ADR-0016 define association as exact casefolded-token membership with no
stemming, so a sentence token `Plants` casefolds to `plants` and never to `plant`. The audit's
independent build confirmed the code behaves exactly so — `Plant` associates with `plant`, `Plants`
with `plants` and not `plant`, `planted` with neither — and failed the slice on that wording alone
while ruling the mini-requirements, task boxes, negative space and the other proof items met (loop
record `hacf-loop-03-supplements.md`, range `33a3ece..4896792`, row
`qitem-20261231080554-cd2049f3`).

# What changed

Commit `3f44af1` (`HACF-Replan-Of: OPR.0.2.0.3`) restated item 4 as those three outcomes and kept
its intent: a plural is not the singular, another inflection is not a match, a phrase key gets no
supplement row, and the query output is pasted. Mission §5.7's identical sentence was reworded
with it, so mission and slice cannot disagree. In the same replan, §5.4's usage line lost
`english-wordnet-2026.zip`, a container form R-14 and slice mini-requirement 6 never accepted
(streamed `.jsonl[.gz]`, whole-document `.json` behind the 256 MiB check). No product file,
mini-requirement or other proof item changed and no builder re-run was needed; the amended proof
passed audit at `115fa9d`.
