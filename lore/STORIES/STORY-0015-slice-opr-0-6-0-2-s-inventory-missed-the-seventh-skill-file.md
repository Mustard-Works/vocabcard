# What was planned

Slice `OPR.0.6.0.2` was compiled to close the seven `SKILL.md` files that still told a human no length
rule exists, and to author the 196-word list. Its requirement 3 required the three cross-band words the
handoff named — `empirical`, `cogent`, `corroborate` — to be assigned to a band.

# What forced the replan

Slice 02 failed audit iteration 1 and was open, so the correction was in place, not a successor. Three
things did not survive a check: `vocab-restyle/SKILL.md:201` still said "There is no length budget and no
per-field cap, here or anywhere in the chain", and the inventory's grep carried only "no length rule" and
"unassigned" — so the file escaped, which is R-03 recurring. `cogent` has **0 rows in `senses` and 0 in
`words`** in the staged index, so a requirement to assign it could not be satisfied. And requirement 12
routed `budget_unmeasured` as card text to `vocab-draft`, where its remedy — a measured grid or type
scale — is not text at all.

# What changed

Replan `91d389f`. §5.8 is **seven files and ten edits**; the restyle row states what its sentence must
become, and it records that lines 196–199 need nothing because they are about `capacity.json`'s rows.
Requirement 3 names `empirical` and `corroborate`, records `cogent`'s exclusion with its measurement, and
says the word is dropped once and recorded rather than substituted — a substitute is a selection
decision, not paperwork. Requirement 12 moves `budget_unmeasured` to `vocab-restyle`; the four card-text
classes stay with `vocab-draft`. Slice 02 gained requirement 15 (numbered last so audited numbers keep
their meaning), `vocab-restyle/SKILL.md` in `hacf_touches`, and two reopened proof items — the grep now
carries all three wordings, and the quoted edits are ten rather than nine.
