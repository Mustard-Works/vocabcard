# What was planned

The mission's §5.7 batch-sign-off paragraph, corrected at `30e3178` for the sheet, read: the deck is
signed off once, "then `validate.py` → `lint.py` → `approval_hash.py --write`".

# What forced the replan

That sequence cannot run. Plain `lint.py` on an **unsealed** deck exits 1 with one
`cards[N].approval_hash: not approved` line per card, so the paragraph as printed stopped at its second
step. The deck slices' requirement 6 had the order right throughout; the mission's own paragraph never
got the same treatment, which is why one document contradicted the other.

# What changed

Replan `48c0ed0` states where each lint belongs and that plain `lint.py` is not a step in the sequence
at all: **before** the sign-off, `lint.py --allow-draft`, so the batch is shown compliant; **after** the
seal, `validate.py` exit 0 → `approval_hash.py --write` → a verify run, and only then the sheet and its
`fit_report.json`; **at G4**, `lint.py --strict` on the sealed deck, and it must be silent.
`vocab-draft/SKILL.md:48–61`, written by slice 09 and audited, states the same order, so the mission no
longer disagrees with the skill it describes. The deck slices' requirement 6 was untouched.
