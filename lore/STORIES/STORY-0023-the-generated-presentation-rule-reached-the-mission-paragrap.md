# What was planned

Slice 08's requirement 5 asked for the batch presentation as text with the cards' provenance, and it
carried the rule from `9862b33` that the presentation is the script's stdout.

# What forced the replan

The guard was stated for the slice that follows the failure but not for the mission paragraph that binds
all of them, and the failure it answers was concrete: the college batch's first presentation was
hand-typed, with a card that does not exist and 43 field mismatches across 24 lines.

# What changed

Replan `9862b33` added the same rule to the mission's §5.7 batch paragraph in one sentence, so the
mission and the slices cannot drift on it, and gave slice 08's requirement 5 its generated-presentation
paragraph: the batch is `present_deck.py`'s stdout, never a seat's prose; the presentation records the
card count and the `sha256` the script prints; the auditor re-runs the script over the committed deck and
compares the hash; and a presentation that cannot be regenerated is a defect. The script was read before
the rule was written: it exists at that path, is executable, fails closed on an unreadable file, an empty
deck or a card missing word, definition or example, and its exits are as described.
