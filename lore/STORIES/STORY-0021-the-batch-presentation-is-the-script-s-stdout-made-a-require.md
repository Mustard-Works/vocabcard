# What was planned

Slice 07's requirement 5 asked for a batch presentation of forty cards for the owner's sign-off.

# What forced the replan

The presentation went to TJ **hand-typed**: 41 lines for 40 cards, a card (`robustness`) that does not
exist, and 43 field mismatches across 24 lines — while the flags above it, read from the deck, were
accurate. A rule held in a seat's head did not prevent that, so it had to become a requirement a check
can fail. The guard belongs in the contract of the slice that needed it, not only in the slice that
follows.

# What changed

Replan `72343f5`: slice 07's requirement 5 now says the batch is the stdout of
`~/.hacf/vocabcard-hacf/bin/present_deck.py <deck.yaml>` with its card count and `sha256`, **never text
composed by a seat**; that the hand-typed presentation was superseded by a generated one; that the
auditor re-runs the script over the committed deck and compares the hash; and that a presentation which
cannot be regenerated from the deck is a defect. Nothing else in slice 07 changed — TJ had chosen A and
the fix round was running.
