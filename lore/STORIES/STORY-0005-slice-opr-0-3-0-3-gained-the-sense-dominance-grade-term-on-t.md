# What was planned

Slice OPR.0.3.0.3 was compiled with one scoring term — whether a clean 4–18-token example
contains the headword — and `grade_signal: "edition+exclusion"`. On the real *plant* document the
example term alone recorded the top two candidates tied and the pick decided by document order,
and the document carried `selected.tie` and the stderr line so a reader could see that.

# What forced the replan

The owner answered **B** on row `qitem-20261231175626-35f48204c4aedb3e` — *"B: replan slice 03 and
add a real signal now"* — relayed by replan row `qitem-20261231175831-77f3dde0`: put a
deterministic, index-derived signal back into the selection, with a proof that reordering the
candidates does not change the pick and the margin printed. The same replan corrected mission §1
and US1, whose description of the *plant* document's example-term outcome did not match the
measured values.

# What changed

Commit `381ab76` (`HACF-Replan-Of: OPR.0.3.0.3`) added a two-part sense-dominance term built only
from fields the fetch document already carries: `sense_position` (20 when `sense_index` is 0, 10
when 1, 0 otherwise) and `pos_dominance` (10 for every part of speech tied for the most eligible
senses). `grade_signal` became `"sense_dominance"` and `band_dependent` `["edition",
"exclusion"]`. On the real *plant* document the scores became 40/30/20 with `margin: 10`,
`tie: false`, and the reversal counterfactual selected the same sense with the same score and
margin. The slice grew from twelve to fourteen test cases, and the mission's §1, §1.1, §5.3,
§5.4, §5.8, §6, §7 and §8 were amended with it. The replan also recorded the term's measured
limit — a commonness proxy, not a reading-level model — and three rejected alternatives (gloss
length, a dump-derived frequency proxy, a second length term).

The term did not survive the second red-team pass: R-31 withdrew it on the owner's later answer
**A**, after the pass measured that `sense_position` is the dump's array offset by construction.
This story records the replan as it was made; the withdrawal is STORY-0007's.
