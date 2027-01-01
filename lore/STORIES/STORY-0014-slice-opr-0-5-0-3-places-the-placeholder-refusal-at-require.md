# What was planned

Slice `OPR.0.5.0.3` was compiled to write `vocab-fetch`: one card per resolved word transcribed by the
nine-row mapping, the fetch document's provenance carried onto each card, two refusal classes each with
its own remedy, and a bounded placeholder for a word the fallback left exampleless. The placeholder's
gate was described across the mission and the skill: which script refuses that deck, and at which check.

# What forced the replan

The build was faithful and the audit that passed it (`8096b51`, `proof/03-qa.md`) measured the
placeholder line rather than restating it. On the walk's own deck `render_duplex.py` refuses at
**`require_cards`**, with `card 3 has an empty example_sentence` — one check *before* `require_approved`,
which is the line a deck whose text is complete but unsealed gets. The mission's `verified` note had
named only the seal, lint and validate runs, so the corrected claim had never itself been run. The same
audit found four pointers that did not carry what they cited: the skill's §8 credited `vocab-core` §1
with the ordering sentence (that section holds exit codes, not the sentence), and its §2 printed an
`edition mismatch` line beside the walk's tie line as though the block were one transcript, where the
`k-2` walk's `apple` printed only the tie line.

# What changed

Replan `c4187f6` recorded R-15. Mission §5.6 and §5.10 check 7 now say `require_cards`, check 7 records
the four measured outcomes with their exits — `validate.py` 1 naming the field; `lint.py` 1 plainly and
0 under `--allow-draft`, never naming the field; `render_duplex.py` 1 at `require_cards`;
`approval_hash.py --write` 0, stamped — and the `verified` line names the renderer among what was run.
The intake's "lint exits 0" stays scoped to its own subject, the header-only deck; §5.3 now also states
that the placeholder deck's plain `lint.py` exits 1, so the two numbers are each true of the deck they
were measured on and neither generalises. The fetch skill's §8 pointer is now `lint.py:21`, the script's
own docstring, and §2 says the three lines are shapes from different bands' runs and names each band's
expected edition. `measure.py` check 5c's label was relabelled outside the repository and re-run (52
PASS, 0 FAIL). Prose only — no product script, schema, template or ledger write; slice `03`'s skill and
a `## Replan (R-15)` section only, slices `01`, `02` and `04`–`08` untouched.
