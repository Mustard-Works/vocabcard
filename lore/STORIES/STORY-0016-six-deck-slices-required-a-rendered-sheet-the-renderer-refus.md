# What was planned

Each of the six deck slices required its batch to be presented for sign-off carrying "the rendered
sheet" — the PDF and its `fit_report.json` — as the evidence the owner approves.

# What forced the replan

The renderer refuses an unapproved deck: `render_duplex.py` exits 1 with `card 1 is not approved
(approval_hash is null); use --preview 1`, and the seal must follow the sign-off. So requirement 5 asked
for an artefact the chain's own order forbids it from producing, and slices 04–08 had copied it. Worse,
the failure was not theoretical: slice 03's batch carried twenty cards as text with **no previews and no
provenance**, and the deck's README said otherwise.

# What changed

Replan `30e3178`, applied to requirement 5 in all six deck slices: **before** the sign-off the batch is
the cards as text plus per-card previews (`render_duplex.py --preview N`, the only render an unsealed
deck permits); **after** the seal come the sheet, its `fit_report.json` and the README. The nine
provenance fields must be **reachable** from the presentation — the deck file and the artefact that
prints them are named — not transcribed inline, and the requirement says why: "reachable is not
transcribed, and a presentation that points at nothing has shown nothing." Task 3 and the sign-off proof
item moved with it, and the mission's §5.7 paragraph, its G3 risk row and slice 02's requirement 11 were
aligned so no two documents disagree.
