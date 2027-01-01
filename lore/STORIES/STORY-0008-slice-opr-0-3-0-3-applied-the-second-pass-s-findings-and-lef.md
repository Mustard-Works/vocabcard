# What was planned

After replan R-31, slice OPR.0.3.0.3's contract said the filter never selects a non-definition,
counted 75 residual redirection picks from a rule the pass had used, presented the pick as
evidence-resolved, left `example_match` undefined once the length window failed, and had no
placeholder for the content question the second pass had raised.

# What forced the replan

The short third pass on the R-31 contract (report section "Pass 2 — option A (R-31)", row
`qitem-20261231194158-52f16e13`) returned three P1 and five P2 findings and a HOLD with five
required edits. The lead's replan instruction (`qitem-20261231194212-a5389210`) carried those
edits and kept the content question out as the owner's.

# What changed

Commit `1b51f9a` (`HACF-Replan-Of: OPR.0.3.0.3`) applied the five edits without reopening the
owner's A:

- the absolute "never a non-definition" claim became the three measured classes plus the residual
  redirection picks, recorded as a carry-forward;
- a named `## OPEN — owner decision: the content gate` placeholder was added with the three
  options and none implemented; the question went to the owner as
  `qitem-20261231194218-c10460d684d8fa80`;
- one validity reason per candidate by the precedence `proper_noun` > `form_of` > `stub`, which is
  what makes the partition 32,256 / 3,139 / 122 / 37,687 = 73,204 hold for the 21 dual-class
  senses, with `bibles` pinned in a test;
- the pick was stated as a proposal — 6,982 of 8,868 ties decided by the alphabetically-first part
  of speech, 1,432 at a top score of 0 and 1,255 with no example — and the tie flag required to
  reach the deck step;
- `example_match` was pinned to the token comparison so it survives a failed window and an unclean
  example, with the counts re-derived to reconcile the slice's figure with the pass's.

The pass's measured limits entered the contract with their numbers rather than as adjectives: the
`name` part of speech over-excludes, the refusal line became a scope statement rather than a
diagnosis, and the example term was recorded as unable to say which token or which use matched.
The mission's confidence moved from 10 to 9 because one owner decision was open.
