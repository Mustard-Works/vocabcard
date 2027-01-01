# What was planned

After replan R-29, slice OPR.0.3.0.3 carried a sense-dominance grade term: `sense_position` and
`pos_dominance` scored beside the example term, `grade_signal` was `"sense_dominance"`, and the
proof assumed a strict top on the real *plant* document (40/30/20, `margin: 10`, `tie: false`).

# What forced the replan

The second red-team pass measured the term and it did not hold. `sense_position` is
`index_kaikki.py`'s array offset by construction and `dump_sense_index` is NULL for all 73,204
rows, so the term measures storage order rather than meaning; `pos_dominance` is constant on
71.8% of multi-POS words; reversing the `candidates` array flipped the pick on 39.1% of
multi-sense words; and 22.7% of the picks were not definitions at all. The owner answered **A** —
*"A: honest record, drop the grade claim"* — on row `qitem-human-answer-910c6d3ffb9bcd1c60b8`,
answering the question row `qitem-20261231181104-fb7c98a3a65daacf` that carried the pass, and
relayed as `qitem-20261231192928-7b571f63`.

# What changed

Commit `85bf500` (`HACF-Replan-Of: OPR.0.3.0.3`) withdrew the grade term and replaced it with a
definition-validity filter plus one card-readiness score. A candidate whose first gloss is a
grammatical-form redirection, a stub, or whose part of speech is `name` becomes ineligible and is
recorded with its reason; a document none of whose candidates is outside those three classes is
refused with one named line rather than filled. Measured: 32,256 form-of, 3,139 `name` and 122
stub senses of 73,204; 3,009 of 11,877 multi-sense words (25.3%) refused; 8,868 rankable, of which
1,886 (21.3%) have a unique top and 6,982 (78.7%) tie. `grade_signal` became `"none"`,
`band_dependent` became `[]` with `band_effects`, and the tie-break was documented as
`input_order`. The invariant was restated as the weak one that holds — score and margin are
permutation-invariant, the pick only when the top is unique — and the proof carries both a strict
(*abide*, 10 vs 0) and a tied (*plant*, reversal flips) case. US10 and a new refusal path entered
the mission, and the terms' measured limits (residual redirections, the example term's inability
to say which sense an example illustrates) were carried forward rather than hidden.
