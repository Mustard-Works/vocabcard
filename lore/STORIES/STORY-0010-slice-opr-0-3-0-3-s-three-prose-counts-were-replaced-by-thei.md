# What was planned

Slice OPR.0.3.0.3 was compiled and then passed by audit with three population counts in its own
prose: a refusal split of 2,633 "inflected" and 10 "base-form" words, a wider-redirection residual
of 75 picks — 19 of them the only eligible candidate — and 15,746 `exact` matches over eligible
candidates.

# What forced the replan

The audit that passed the slice (close-out `aa03405`, proof `03-qa.md`, findings F1–F3) found that
the shipped code follows mini-requirements 5 and 11 exactly while the three numbers above it do
not reproduce. No faithful reading of the tree produced 75/19: the audit's own three readings gave
57/10, 80/20 and 81/20. The refusal split's labels describe a gloss the filter does not recognise,
and the `exact` count was three low. These are prose defects, not build defects, and the audit
routed them to a replan rather than failing the build.

# What changed

Commit `f4034c1` (`HACF-Replan-Of: OPR.0.3.0.3`) replaced the three counts with their measured
values: the 3,009 refused multi-sense words are 366 all-`name`, 2,553 all-`form_of` and 90 mixed by
candidate class; the redirection residual is 57 picks, 10 of them sole-eligible, and the family
rule is now written into the contract as one case-insensitive search pattern so a later reader can
re-derive the count; and the match census is 15,749 `exact` and 2,818 `inflected`, the three above
the old figure being exactly the unclean examples mini-requirement 11 requires the match to survive.
The same numbers in the mission's §1, §1.1, §2, US10, §5.3, §5.13, §6 and §8 were brought into
agreement. One of the ten words the old split called unrecognised was checked back into its class:
seven are all-`form_of` and three are `proper_noun` beside a `form_of` candidate, so a later
widening has no target list here — it has the 57 redirection picks. No mini-requirement, code,
test, touch, oracle or owner decision changed, and two proof items stayed unticked until a builder
re-ran them against the corrected prose.
