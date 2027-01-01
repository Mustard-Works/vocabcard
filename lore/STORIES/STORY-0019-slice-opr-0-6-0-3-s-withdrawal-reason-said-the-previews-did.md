# What was planned

Replan `b91fac8` withdrew slice 03's two reopened boxes and wrote the reason for the withdrawal onto
them.

# What forced the replan

The reason was wrong, and iteration 2 of the audit caught it on `SPEC.md:76`. It said the previews did
not exist. They did: twenty per-card previews were rendered at `2026-12-31T20:26:21-0800`, ahead of the
owner's `23:48:48` answer. What the amendment added was the **requirement to attach** them, not the
previews themselves — a distinction the record cannot afford to lose, because it is the difference
between "the evidence was never produced" and "the evidence existed and was not shown".

# What changed

Replan `fcd5bb5` corrected the line to say exactly that, in the same words the builder uses at
`PROOF.md:47`, so the two documents stay checkable against each other by eye. Nothing else changed: the
item stays struck through and unticked, keeps the sign-off's own evidence pointer, and keeps "binding
from slice 04".
