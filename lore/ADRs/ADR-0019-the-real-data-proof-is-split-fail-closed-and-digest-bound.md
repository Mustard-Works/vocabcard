# The real-data proof is split, fail-closed and digest-bound

**Finding:** R-05 (High) - the 20-word gate skipped with exit 0, had no enforcing actor, and asserted field presence that constants satisfy, so the headline metric read as met and was not.

**Decision:** The metric is split: provenance completeness is a normal test, and the real-index run is separate. `VOCABCARD_PROOF=1` makes the gated case fail when `VOCABCARD_INDEX` is unset; `VOCABCARD_GROUND_TRUTH` asserts hand-recorded glosses; audit's proof names the dump and index sha256, the command, the output and at least three ground-truth words. A skip is never a pass.

**Evidence:** Mission OPR.0.2.0 sections 5.8, 8; Red Team R-05 and its '20-word gate: verdict'.

**Why:** A gate nobody enforces is worse than no gate, because it reads as satisfied. A failing skip and a digest-bound proof give the claim an owner and a detection path.
