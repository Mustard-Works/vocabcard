# What was planned

Slice `OPR.0.4.0.3` was compiled to measure the card's text capacity field by field: the
definition rendered alone and the example rendered alone, each extended until it overflowed the
cell, and the file required to state that no definition/example *combination* had been measured.
The purpose was a measured capacity table the owner could see, with a split rule beside it.

# What forced the replan

The contract made its own next step impossible. In slice `01`'s sheet the definition and the
example are siblings in one fixed-height `.back-cell`, separated by `--def-gap`, clipped by
`overflow: hidden`, set at different type sizes and line-heights. What the two fields share is the
cell's height, and wrapping is not additive: the example re-flows at its own size as the definition
grows. Two isolated maxima therefore cannot be added into a shared budget, so the measurement the
slice specified could not derive the rule the mission wanted. The lead's replan `c91470b` corrected
the *how*, as R-16 in the mission's trade-off log.

# What changed

Item 1 became a paired measurement: one `.back-cell` holding a definition and an example together,
extended until it overflows, recording the longest example that fits at each definition length; the
`k-2` curve recorded in full and the other five bands sampled with their points named.
`definition_capacity_chars` and `example_capacity_chars` stayed only as a secondary isolated
maximum, labelled *not a budget* in the file-level field and the note. Item 2 required the note to
say the curve and the maxima measure what is physically possible and do not choose the constants.
Item 4 required one paragraph stating the **definition length is OPEN** while the example's
**4–18-token window is SETTLED**. Items 3–5 — the rule's floors, budget and refusal case — were gated
on the owner's open decision `qitem-20261231235447-9dd3070328573fd5` and were not built. The SuperPRD
carried the same correction through §1, §2, US10, §5.2, §5.7, the test table, §5.12, §5.13 (OR-1
amended, R-16 added), §5.14, §6 and §8, and the slices table was regenerated from frontmatter.

The build proved the replan's point. The `k-2` row's isolated maxima are 398 and 728 characters —
1,126 summed — while the paired curve carries at most **643** example characters beside a
definition and tops out at **677** total characters; summing the maxima overstates the paired
maximum by 75%. The measurement half was built at `77f4524` and passed audit at `aa85758`; the rule
half stayed unbuilt and was correctly gated.
