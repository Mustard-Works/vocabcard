# A gloss-less sense is not indexed

**Finding:** R-07 (Medium) - an empty gloss became `definition.text: ""`, which cannot become a card because `definition` is `minLength: 1`, so the failure surfaced only at deck validation time.

**Decision:** The builder skips a sense with no non-empty gloss, counts it as `skipped_no_gloss`, and reports the count. `definition.text` therefore can never be empty. A word whose only sense is skipped fetches as `found: false`.

**Evidence:** Mission OPR.0.2.0 sections 5.3, 5.8 case 9; Red Team R-07.

**Why:** The index should hold only what can become a card; failing at build time is cheap and visible, while failing at review time has already written the content.
