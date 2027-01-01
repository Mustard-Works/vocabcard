# The seal is re-made by `--write --re-approve`, by `vocab-draft` only, after G3

**Decision.** The chain states two seal invocations and one owner. A first seal — no card carries a
hash — is `approval_hash.py <deck> --write`. A seal after any round that edited a card already carrying
a hash is `approval_hash.py <deck> --write --re-approve`. Only `vocab-draft` may run either, and
`--re-approve` only after the human has signed off the **new** text at G3. The record the chain keeps is
the exit code plus stderr's `card N: stamped` / `card N: re-approved <old> -> <new>` lines; stdout's
status word is the state before writing and is never read as the result.

**Why.** Measured on a three-card deck: after one definition was edited, `--write` exits 1 and writes
nothing, and `--re-approve` is the only escape that stamps. The version's own routing sends work back to
draft twice — a fit failure (G5) and a lint `hash_mismatch` — so a chain that names only `--write` is a
loop with a correct message and no exit (RedTeam v0.5.0 R-01). `--re-approve` without `--write` is a
usage error, so the flags never travel apart.

**Cost.** A re-seal re-stamps without asking anything; the flag has no gate of its own. The gate is the
skill's ordering, and the evidence that it ran is the stderr old→new pair tied to the round that signed
it off.

**Evidence.** R-01 (P0); R-10 (the stdout/stderr split and the 0-based path versus the 1-based card
number); `approval_hash.py:341–343`, `:360–367`.
