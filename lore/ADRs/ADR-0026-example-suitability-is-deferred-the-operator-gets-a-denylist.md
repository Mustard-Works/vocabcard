# Example suitability is deferred; the operator gets a denylist

**Finding:** R-13 (Medium) - shortest-sentence selection can put unsuitable text on a K-2 card, and no filter existed.

**Decision:** v0.2.0 makes no suitability judgement. An optional `--exclude-words` denylist drops supplement sentences containing a listed token, with its path and `sha256` recorded in `params_json`. Ranking and lint are v0.3.0's; the human approval round is v0.5.0's.

**Evidence:** Mission OPR.0.2.0 sections 5.4, 7; Red Team R-13.

**Why:** A classifier invented here would be an unaccountable claim about age-appropriateness, which the scope forbids; an explicit denylist gives the operator a lever without pretending to judge.
