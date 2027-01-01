# What was planned

Slice 02 shipped requirement 11, which writes the starter-deck batch-sign-off paragraph into
`vocab-draft/SKILL.md`, and it was audited and closed at `e791fb6`. The requirement-5 correction
(`30e3178`) then amended that paragraph through requirement 11.

# What forced the replan

The amendment landed inside a **closed** slice, so the audited artifact disagreed with its own SPEC: the
requirement described the corrected order while the sentence it had written — `vocab-draft/SKILL.md:48–53`,
shipped at `a0222b3` — still told a reader to present a sheet the renderer refuses on an unsealed deck.
A closed slice cannot be amended in place without falsifying the record of what was audited.

# What changed

Replan `0773e20`. Slice 02's requirement 11 is **reverted to exactly the text that was audited**. The
correction moves to a successor — `OPR.0.6.0.9`, `09-batch-sign-off-order`, depending on slices 02 and
03 and touching one file — whose whole subject is that paragraph: previews and reachable provenance
before the sign-off, the sheet and `fit_report.json` after the seal, reachable stated as not transcribed,
and the sheet stated as unable to precede the seal because the renderer refuses an unapproved deck. One
requirement, one proof item. The mission keeps its own corrected §5.7 paragraph and gains a §5.10 bullet
saying why slice 9 exists and that the lead sequences it.
