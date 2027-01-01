# What was planned

Slice 03's batch was presented, signed off and sealed before the requirement-5 amendment (`30e3178`)
landed, and the amendment reopened two of its boxes.

# What forced the replan

An audited slice cannot close with open boxes, and a box ticked against work that did not happen is
worse than an open one. Slice 03's presentation had already happened under the old requirement: cards as
text, no previews attached, no provenance reachable from the row.

# What changed

Replan `b91fac8` recorded the **presentation waiver** on the requirement rather than tick-tacking a box:
the amended text stays, and a waiver paragraph states that the slice was presented and signed off before
the amendment, that the presentation carried no previews and no reachable provenance, that the omission
is recorded in `examples/k-2/README.md` and `proof/03-qa.md` §4 rather than repaired — re-presenting a
sealed deck whose text the owner can no longer change would be theatre, not evidence — and that the
amended requirement binds slices 04–08 and is first put right in the skill by slice 09. The two reopened
boxes are struck through and marked withdrawn for this slice, with the reason on the line and a pointer
to the sign-off in `PROOF.md`. Only the slice's SPEC changed; the builder's README and proof were left
alone.
