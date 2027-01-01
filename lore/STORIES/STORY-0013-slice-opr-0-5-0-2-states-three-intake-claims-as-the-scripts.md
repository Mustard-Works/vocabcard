# What was planned

Slice `OPR.0.5.0.2` was compiled to write `vocab-new`, the intake skill: eight answers plus a stated
default table produce a deck header carrying all twelve required values and a `words.txt`, with every
default the product supplied quoted back. Its prose stated three things as measured fact — that a
header-only deck is not admissible to `validate.py` **or** `lint.py`, that the skill quotes back
"exactly seven" values, and that its own ten-word example was the walk's answers.

# What forced the replan

The build was faithful and the audit that passed it (`263a053`, `proof/02-qa.md`) measured three of
its sentences false, by running the scripts each sentence named:

- `validate.py` exits 1 on the header-only deck (`cards: [] should be non-empty`), but `lint.py` exits
  **0** there, printing nothing, with and without `--strict` — it runs after the validator and does not
  repeat it (`lint.py:21`). The skill's claim that "the linter refuses it for the same reason" was a
  division of labour read as a second refusal.
- `data/capacity.json` has six rows and no `custom` row, so a `custom` deck has the user typing `grid`
  and `type_scale` and leaves **five** defaults quoted back, not seven. "Exactly seven" was the
  default path's count stated as every deck's.
- The mission's walk (§5.10 check 6, slice `08`) is a **three-word** deck; the skill's ten-word example
  was labelled "the walk's `k-2` answers", which no run in this mission produced.

# What changed

Replan `0ba0f8d` recorded R-14 and corrected the prose, its slice copy and the mission's four
restatements of it — §5.3 step 1, §5.4's `vocab-new` paragraph, US1's acceptance and the G1 row — and
nothing else. The skill now says `validate.py` refuses the deck and `lint.py` only reads a deck the
validator accepted, and why that division exists; that the count is path-dependent (seven on the
default path, five on `custom`, and lower again when the user supplies a word list or a description);
and that its example is a `k-2` intake whose list length changes only `words.txt`. No ruling was
weakened: `custom` still asks for and requires both values, and a default is still distinct from a
constant. Prose only — no script, schema, template or ledger write; slice `02` only, slices `01` and
`03`–`08` untouched.
