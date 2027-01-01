# What was planned

The R-32 contract left the content gate as a named `## OPEN — owner decision` placeholder with
three options and none implemented: the ranker's validity filter is a definition-validity rule
and, as the second pass found, three untagged `k-2` picks carried explicit content the filter does
not and should not judge.

# What forced the replan

The owner answered the placeholder on row `qitem-20261231194218-c10460d684d8fa80` — block the
flagged senses for the school bands and keep the seal — and the lead relayed the answer in words
on `qitem-20261231234052-c8881566`, warning that the placeholder's own option letters were not the
answer's labels.

# What changed

Commit `c7b25c8` (`HACF-Replan-Of: OPR.0.3.0.3`) implemented the answer as a project-authored data
file, `plugins/vocabcard/skills/vocab-core/data/content_flags.txt` (`vocabcard.content-flags/v1`,
63 single casefolded tokens in two annotated categories, sorted by code point, SPDX MIT header,
covered by the `plugins/**` REUSE annotation), loaded on every run with its sha256 recorded in
every rank document. A whole-token, casefolded match on the candidate's first gloss makes it
ineligible for `k-2`, `3-5`, `6-8` and `9-12` and leaves `college`, `gre` and `custom` untouched;
the exclusion is recorded as `content:<category>` beside the validity reason and per word in a
top-level `content` object; a word whose surviving candidates are all flagged is refused with its
categories named rather than given a fallback; and `--allow-flagged <candidate_index>` allows one
named candidate through, announces it on stderr and records it in `content.override`. The list is
stated as a floor, not a content clearance, and the approval seal and the human review are
unchanged.

Measured: the classifier reproduces the published partition and the 3,009 refusals; the list flags
482 of 73,204 senses and 413 of 53,891 words; 37 multi-sense words are refused at the school bands
on top of the 3,009, leaving 8,831 rankable there; 162 rankable words lose at least one candidate
and still rank. The mission's confidence returned to 10 and a PROPOSED lore node (ADR-0041)
recorded the decision beside the v0.2.0 operator-denylist precedent (ADR-0026).
