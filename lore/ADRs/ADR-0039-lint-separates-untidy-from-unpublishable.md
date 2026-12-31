**Decision.** Lint distinguishes **"not publishable" from "publishable but untidy" by exit code** — 0 clean or warnings, 1 any error, 2 usage, 3 no errors with a warning under `--strict` — and `n` ascending is a **warning**, not an error. Page arithmetic is computed per teaching week, naming the week.

**Why.** `--strict` collapsed a warning and an error into exit 1, so a caller could not tell a deck that must not print from one that prints untidily. The `n`-ordering rule was a fifth authoring constraint the schema does not name, and whether an out-of-order `n` prints wrongly depends on v0.4.0 rendering `n` or position, so v0.3.0 flags it without failing; uniqueness stays an error because a duplicate changes what every later diagnostic means. Deck-global page arithmetic is wrong whenever a deck spans weeks, which `week` says it does.

**Consequence.** Each week reports its own orphan slots, and a caller can gate on 1 while ignoring 3.
