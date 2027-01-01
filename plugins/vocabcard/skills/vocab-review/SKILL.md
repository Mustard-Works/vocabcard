---
name: vocab-review
description: The two-script gate — validate.py, then lint.py --strict, a report and a route, never a repair. Schema and lint checking with no edits, every diagnostic routed by field class to the skill that owns it, warnings presented as a G4 decision, and exit 3 read as a normal end state rather than a pass. Its one successor is `vocab-render`.
---

# vocab-review — run the verifiers, route what they refuse, never touch a card

This is step 4 of the chain and gate **G4**. It runs `validate.py`, and on exit 0 `lint.py --strict`,
reports both exit codes and every line they printed, and hands the deck on or back. It is the first step
since `vocab-fetch` that does not write the deck, and it keeps that position deliberately: **review has
no remedy.** Every fix belongs to a skill that may write, and review names that skill rather than
reaching for the file.

The scripts, their exact exit codes, the paths and the card mapping are in `../vocab-core/SKILL.md`.
This file cites it rather than restating it, and every command below is run under `python3` with the
project's `uv` environment (`.venv/bin/python` on this host).

**Its one successor is `vocab-render`.** A refusal is not a successor: it is a return to `vocab-draft`
or `vocab-fetch`, and §9 says which artefact travels with it.

---

## 1. Nothing is written here

`validate.py` and `lint.py` open the deck read-only and write nothing. Review adds nothing to that
account: no card, no `approval_hash`, no deck, no report file, no fit report, no PDF, no second deck.
The two scripts that write — `approval_hash.py` and `render_duplex.py` — are not review's to run (§10).

Review's whole product is a report: the script it ran, that run's exit code, the lines it printed, and
the skill each line routes to. A report that says "the deck is fine" without the two exit codes is not
this skill's output; a report that changes a card to make a line go away is a different skill's work and
has no place here.

## 2. The order: `validate.py`, then `lint.py --strict`, once each

```text
python3 plugins/vocabcard/skills/vocab-core/scripts/validate.py deck.yaml
python3 plugins/vocabcard/skills/vocab-core/scripts/lint.py deck.yaml --strict
```

The order is fixed, and the second command runs **only** when the first exits 0:

- `validate.py` exit **0** prints nothing at all. That is the only signal to continue.
- `validate.py` exit **1** is a refusal: report and route (§3, §4), and **do not run `lint.py`**.
- Either script exiting **2** is a wrong invocation, not a verdict (§7).

**Why the order, measured rather than asserted.** `lint.py` runs after the validator and does not
repeat it (`plugins/vocabcard/skills/vocab-core/scripts/lint.py:21`, the script's own docstring); it
only reads a deck the validator has already let through. So its number on a deck the validator refused
is not a verdict about that deck. Two runs from this slice's walk show both halves of that:

```text
# header-only.yaml — the deck vocab-new writes, before fetch fills it
$ validate.py walk/header-only.yaml
cards: [] should be non-empty                                       rc=1
$ lint.py walk/header-only.yaml --strict
(no output)                                                        rc=0

# print-over-capacity.yaml — invariant 2 is the validator's
$ validate.py walk/print-over-capacity.yaml
print.cards_per_page: 6 exceeds the 2x2 grid capacity of 4 (cards_per_page_within_grid_capacity)   rc=1
$ lint.py walk/print-over-capacity.yaml --strict
warning: week 1: 4 cards leave 2 empty slot(s) at cards_per_page=6 (page_fill)   rc=3
```

The linter is silent on the first deck and returns a warning-only verdict on the second, both of which
the validator refused first. Neither number generalises, and the chain never asks it to because it never
runs `lint.py` on a deck that failed the validator.

Three prohibitions follow from the same fact:

- **Never `lint.py` before `validate.py`**, and never in place of it.
- **Never run `lint.py --strict` twice to "confirm" a warning.** One run per review; a second identical
  run is the same fact bought twice, and a warning is not confirmed by repeating it.
- **Never pass `--allow-draft`.** That flag accepts a null `approval_hash`, which is a G3 decision about
  whether a deck may leave the draft's hands unsealed — `vocab-draft`'s, not review's. Review runs
  `--strict` and nothing else.

## 3. `validate.py` exits 1: report verbatim, then route

| Exit | What it means | What review does |
|---|---|---|
| **0** | the deck matches the schema and its four invariants | run `lint.py --strict` (§5) |
| **1** | schema or invariant errors — and, at the same exit, a deck or a schema that will not load | report every line verbatim, route each one (§4), and stop |
| **2** | usage — the invocation was wrong | quote it, and treat it as an installation fault (§7) |

**Report each line as printed.** Every diagnostic is one `<json-path>: <message>` line, sorted by
`(path, message)` and escaped so a value containing a newline cannot forge a second line. Paste the
lines in the order the script printed them, with the path and the message unchanged; do not reflow,
re-word, re-sort or merge them, and do not summarise a block of them into a sentence. A reader must be
able to grep the report against a re-run of the script.

**`cards[i]` is a 0-based path; `card N` is a 1-based position.** Both scripts print their own
convention: `validate.py` names a card by its path (`cards[2]`), while `approval_hash.py` names the same
card `card 3` (§5.5 of the mission). Report the path as printed, and give the position too when writing
to a human: `i + 1`.

## 4. Route by field class — and what review cannot know (R-05)

The rule is the red team's R-05, resolved in the mission as a decision: **route by field class, not by
history.** The path is the evidence, and it is all review has.

| The diagnostic's path | The field's class | Re-enters |
|---|---|---|
| `cards[i].provenance` or `cards[i].provenance.*` | provenance — only ever fetch's transcription | **`vocab-fetch`** |
| `cards[i].word`, `.part_of_speech`, `.definition`, `.example_sentence` | card text — fetch transcribed it; draft may have edited it | **`vocab-draft`** |
| `cards[i].n`, `.week`, `.approval_hash` | a card value that is not text: numbering, or the seal | **`vocab-draft`** |
| `(document)` | the deck will not load, so no skill can read it | **`vocab-draft`** |
| `cards` (the array itself, e.g. `cards: [] should be non-empty`) | the card array fetch fills | **`vocab-fetch`** |
| `print.*` | the print block restyle owns | **`vocab-restyle`** |
| `title`, `grade_band`, `description`, `source_policy.*`, `(root)` | the twelve header values `vocab-new` writes | **`vocab-new`** |
| `(schema)` | the plugin's own schema, not the deck | **the operator** |

Every row is decidable from the string before the colon, with nothing else known. Three of them are
not among the three classes the mission's validate row names (`provenance.*`, card text, unclassifiable
→ draft); they are deck-level paths, and routing them by owner is how the row "a route of 'the user is
told' is a dead end" is kept — a `print.*` value is not one `vocab-draft` may write, and the mission's
own `vocab-restyle` contract is "changes only the `print` block". The mission names that skill in
§5.7's renderer row; this table applies the same owner one step earlier.

**The evidence the earlier skills leave.** The chain writes exactly three categories of text, and
`missions/release-0.5.0/SPEC.md` §5.6 fixes who writes which field: transcription by `vocab-fetch`
(every card field copied from the fetch document by the nine-row mapping), the header by `vocab-new`,
and one agent-authored example sentence per card by `vocab-draft`, marked `example_source: agent_draft`
and signed off at G3. A field's path therefore tells review **which act could have written it**:

- a `provenance.*` value can only ever be fetch's transcription — no other skill may write one;
- a `definition` or an `example_sentence` can be fetch's transcription **or** draft's edit, and an
  `agent_draft` example can only be draft's text;
- `n` and `week` are positional, so they are fetch's arithmetic and a later renumbering;
- `approval_hash` is the seal's.

**What review cannot know, and must not say.** Whether a particular string was transcribed or edited is
not in the deck. `provenance.modified` and `provenance.modifications` are pinned to `false` / `""` by the
nine-row mapping on every card fetch writes, and `vocab-draft` never updates them (`../vocab-draft/SKILL.md`
§3); measured, the walk's card 2 still reads `modified: false` after its definition was edited from
`A channel of water.` to `A large natural stream of water.`. The seal does not answer it either: it
records what G3 approved, not who wrote it, and it covers ten values — `definition`, `example_sentence`,
`part_of_speech`, `word`, and the six provenance values `definition_dump_date`, `definition_license`,
`definition_url`, `example_id`, `example_license`, `example_source` — so `n`, `week`, the `modified`
flag and `approval_hash` itself are outside it. Measured: renumbering a sealed deck's cards leaves
every hash matching (`lint.py --strict` exits 3 on the `n` warning, not 1), while changing any sealed
value breaks the hash.

So review **never says "this value was transcribed" or "this value was edited."** It says which skill
owns the field, which the path answers. A report that guessed would be an inference with no artefact
behind it, and the guess would be wrong exactly where it mattered: an edited definition and a
transcribed one are the same string to these scripts.

**What would answer it, and why review does not.** The only artefact that could is the per-word fetch and
rank document kept beside the deck (`../vocab-draft/SKILL.md` §2, `fetch-W.json` / `rank-W.json`):
comparing a card's `definition` with its selected candidate's `definition.text` would show an edit. Review
does not read them. They are not part of the deck, the chain permits them to be gone ("when the rank
document is gone, say so"), and an agent-drafted example has no candidate at all — so the comparison
would be a check that works on some decks and silently not on others, which is worse than no check. An
edit record *in the deck* would be a new field: a schema change with a version and a migration, and this
version adds none.

**One measured hole, stated so it is not mistaken for a guarantee.** `definition_source` is a provenance
value but it is **not** one of the ten sealed fields, and `lint.py` checks only that it is non-empty. A
card whose `definition_source` names the wrong edition — `kaikki.org Wiktextract (enwiktionary)` on a
`simp`-edition deck — passes both scripts: `validate.py` exits 0 and `lint.py --strict` exits 0. Emptiness
is caught (`cards[0].provenance.definition_source: empty (provenance_incomplete)`, exit 1); a wrong
non-empty value is not. Neither script verifies authorship, which is the point of this section, and no
skill may repair the value in place: the fix is `vocab-fetch`'s transcription with the fetch document.

## 5. `lint.py --strict` on a deck the validator passed

```text
python3 plugins/vocabcard/skills/vocab-core/scripts/lint.py deck.yaml --strict
```

| Exit | What it means | What review does |
|---|---|---|
| **0** | no errors and no warnings | hand to `vocab-render` (§9) |
| **1** | at least one error | report every line, route each (§5.1), and stop |
| **3** | no errors, at least one warning, and `--strict` was asked | present the warnings as a decision (§6) |
| **2** | usage | installation fault (§7) |

Errors sort first and warnings after them, and **a run that exits 1 still prints its warnings**. The
edited sealed deck below prints one error and one warning, and the error is the verdict; report both,
and do not present the warning as if the deck had also been asked about.

### 5.1 The exit-1 errors, exactly as §5.7 lists them

| Class | A measured line | Re-enters |
|---|---|---|
| **seal — `not approved`** | `cards[3].approval_hash: not approved` | **`vocab-draft`**: the deck reached review unsealed; G3 must run its rounds and its seal |
| **seal — `hash_mismatch`** | `cards[1].approval_hash: does not match the card text (hash_mismatch)` | **`vocab-draft`**: a sealed card's text changed after the stamp; show the new text, take the sign-off, then `--write --re-approve` (`../vocab-draft/SKILL.md` §6) |
| **provenance** | `cards[0].provenance.definition_source: empty (provenance_incomplete)` | **`vocab-fetch`** |
| **licence** | `cards[0].provenance.definition_license: expected CC-BY-SA-4.0 (SPDX form), found CC BY-SA 4.0` | **`vocab-draft`** (§5.7's licence row; see the note below) |
| **duplicate `n`** | `cards[1].n: duplicate 1 (n_unique)` | **`vocab-draft`** (§5.7's `n` row) |
| **text budget — sentences** | `cards[0].definition: 3 sentences, over the 2-sentence maximum (definition_sentences)` | **`vocab-draft`**: card text — a different word, another gloss of the sense, or the human's edit |
| **text budget — floor** | `cards[0].definition: empty: no character other than whitespace (definition_floor)` | **`vocab-draft`** |
| **text budget — the owner's minimum** | `cards[0].definition: 2 words, under the 4-word minimum (definition_min_words)` | **`vocab-draft`**: the minimum is a constant, not a suggestion, and it is never met by shortening type |
| **text budget — example floor** | `cards[0].example_sentence: 3 words, under the 4-word minimum (example_floor)` | **`vocab-draft`** |
| **text budget — the shared maximum** | `cards[0]: 370 characters, over the 369-character budget for 2x2/extra-large (shared_budget)` | **`vocab-draft`**: quote the number and the layout; the pair is over its band's `B` |
| **an unmeasured layout** | `print: no text budget measured for 2x3/standard; the measured pairs are 2x2/extra-large, 2x3/large, 2x4/standard, 2x5/compact-medium, 2x6/compact (budget_unmeasured)` | **`vocab-restyle`**: `grid` and `type_scale` are the print block's, and a pair the table never measured is not renderable in this version |
| **a document that will not load** | `(document): found duplicate key "word" with value "forest" (original value: "forest")` | **`vocab-draft`**: the loader refused it, so no skill can read it; the repair is the human's, in the round where the deck is in front of them, and the deck is validated again afterwards |

`budget_page_unmeasured` is the one rule line that is a **warning**: a deck on a page other than the
measured Letter keeps its number, so it routes nowhere and is presented as the G4 decision (§6).

**A rule line at G4 on a sealed deck is a defect, not a warning to live with.** The rule gates before
the seal (`../vocab-draft/SKILL.md` §1, `../vocab-core/SKILL.md` §7), so a sealed deck that fails it
means the text changed after the sign-off, or the rule moved under an older seal. Either way the
remedy is a new G3 on the changed text — show the card, take the sign-off — then `validate.py` exit 0,
then `approval_hash.py --write --re-approve`, which re-stamps only the cards whose text changed. Never
re-seal unshown text to make G4 quiet.

The licence row is the one place where routing by field class and §5.7's lint row disagree:
`definition_license` is a `provenance.*` path, which §4 calls fetch's, but §5.7 gives licence its own
class and hands it to `vocab-draft`, and this skill follows the row for the lint script. Review reports
which script it was and which rule it applied, every time, so the route is never ambiguous. Because
`vocab-draft` may not write a licence (`../vocab-draft/SKILL.md` §3), its round shows the card and hands
the value to `vocab-fetch` — a second hop rather than a dead end.

Two more facts about this table, both measured:

- **`lint.py` can be blind where `validate.py` is not.** A card whose `provenance` object is missing a
  required key is refused by the validator:

  ```text
  cards[0].provenance: 'definition_source' is a required property
  ```

  and passes the linter silently, because lint's provenance rule reads the values it finds and does not
  require the keys. A card whose `example_source` is outside the enum is refused by the validator and
  passed by the linter too. So "lint exited 0" is never evidence that the validator would.
- **A duplicate `n` is caught by the validator first in the chain.** The same deck gives
  `cards[1].n: duplicate n 1, first used by cards[0] (n_unique_across_deck)` at `validate.py` exit 1 and
  `cards[1].n: duplicate 1 (n_unique)` at `lint.py` exit 1. Review reports the validator's line and
  routes it; it never reaches the linter on that deck.

## 6. Exit 3 is a decision, not a pass and not a failure

`lint.py --strict` exits **3** when it found no errors and at least one warning. The three warning
shapes, each measured:

```text
warning: week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4 (page_fill)
warning: cards[1].n: 1 does not ascend after 2 (n_ascending)
warning: cards[2].provenance.example_source: agent_draft, not yet approved
```

**The third one does not reach review alone on a deck the chain produces.** `lint.py` emits it only when
the card's `approval_hash` is null, and that same null is an exit-1 `not approved` error on the same card
unless `--allow-draft` is passed. Measured on the walk's unsealed deck: `lint.py --strict` exits **1**
with four `not approved` errors and the warning beside them; the identical deck under
`--allow-draft --strict` exits **3** with the warning alone. Review never passes `--allow-draft` (§2), so
on a sealed-and-current deck the warning is absent by construction and on an unsealed one the run is a
refusal. Report the warning whenever it appears; never count it as the reason a run is publishable.

**Exit 3 is the normal end state, and the page fill is why.** Any deck whose card count is not an exact
multiple of `print.cards_per_page` in a week leaves orphan slots, and one week is one sheet, so the
walk's own three-card week at `cards_per_page: 4` warns every time. The shape of the line is

```text
week W: N cards leave M empty slot(s) at cards_per_page=P
```

with `W` the teaching week, `N` that week's card count, `M` the slots it leaves and `P` the per-page
count. Say that plainly: this is expected, it is not a defect, and it is not a reason to change a card.

**Present it as G4 — a decision the human makes.** For each warning line, give the human the two
outcomes, named with the skill each one re-enters:

- **Fix** — re-enter the skill that owns what must change: `vocab-draft` for a card's text or its `n`,
  `vocab-fetch` for a word (and so for a week's card count), `vocab-restyle` for the grid or
  `cards_per_page` that the arithmetic follows from. The warning line is the artefact that travels.
- **Accept** — re-run the same command **without `--strict`**. Measured on the walk's deck: the re-run
  prints the same warning again and exits **0**. Accepting does not silence the warning; it changes the
  exit code, and the warning stays on the record — which is the right shape, because the slots really
  are empty.

**What "recorded" means.** The acceptance is the human's word and this run's output: the warning as
printed, the re-run's exit 0, and the fact that a human decided. It is **not a field**. The deck has no
acceptance field, and this version adds none — a field would be a schema change with a version and a
migration, for a decision that belongs to one run. Within one session, `vocab-restyle` need not re-ask a
warning it saw accepted unless it changed the grid or `cards_per_page`; in a fresh session it must ask
again, and it says why (mission §5.5).

## 7. Exit 2, or a script that cannot run, is an installation fault

Either script exiting **2** means the invocation was wrong, not that the deck is wrong: argparse's own
line states what it wanted. Measured:

```text
$ validate.py
usage: validate.py [-h] [--schema SCHEMA] deck
validate.py: error: the following arguments are required: deck     rc=2

$ lint.py
usage: lint.py [-h] [--allow-draft] [--strict] deck
lint.py: error: the following arguments are required: deck         rc=2
```

Quote it and send it to the operator. The same fault, at validate's exit **1** rather than 2, covers the
plugin's own schema: a `(schema):` line is not a statement about the deck.

```text
(schema): cannot read schema /nonexistent/schema.json: No such file or directory   rc=1
```

Review never retries with a guessed flag, never substitutes a hand check, and never reports an
installation fault as a deck failure.

## 8. The walk: four runs, pasted

The walk's deck is the chain's own three-card `k-2` deck — `apple`, `river`, `beaver`, all in week 1 at
`cards_per_page: 4` (`../vocab-fetch/SKILL.md` §7). A clean run needs a week that fills its sheet, so the
first transcript below is that deck with a fourth card, `forest`, transcribed from its own fetch and rank
documents and sealed; the second is the walk's own three-card deck; the third is a sealed deck whose card
2 was edited after the seal; the fourth is the clean deck with two `n` values exchanged. Every line below
was printed by the run above it, and all four exits were observed.

### 8.1 A clean deck — both exits 0

```text
$ validate.py walk/clean-deck.yaml
(no output)                                                        rc=0
$ lint.py walk/clean-deck.yaml --strict
(no output)                                                        rc=0
→ clean. Review hands the deck to vocab-render.
```

### 8.2 The walk's short last week — exit 3, the decision, the re-run

```text
$ validate.py walk/walk-sealed.yaml
(no output)                                                        rc=0
$ lint.py walk/walk-sealed.yaml --strict
warning: week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4 (page_fill)   rc=3
→ G4: fix (vocab-fetch for a fourth word, then vocab-draft's round and seal;
  or vocab-restyle to a grid whose capacity the three cards fill) or accept.
  Accepted: re-run without --strict.
$ lint.py walk/walk-sealed.yaml
warning: week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4 (page_fill)   rc=0
→ accepted: the human's word, this output, and exit 0. The warning still prints,
  because the slots are still empty. Hand to vocab-render.
```

### 8.3 A sealed card edited after the seal — exit 1

Card 2's definition was `A channel of water.` when the deck was sealed; it now reads `A large natural
stream of water.`

```text
$ validate.py walk/edited-sealed.yaml
(no output)                                                        rc=0
$ lint.py walk/edited-sealed.yaml --strict
cards[1].approval_hash: does not match the card text (hash_mismatch)
warning: week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4 (page_fill)   rc=1
→ the error is the verdict, and it routes to vocab-draft: a sealed card's text
  changed, so G3 shows the new text, takes the sign-off, and re-runs
  approval_hash.py --write --re-approve. The warning is reported, not decided here.
  The validator passed this deck — text is not the schema's business until it is
  missing — which is why the seal is the only record that the text moved.
```

### 8.4 `n` out of order — a warning, not an error

The clean deck with cards 1 and 2's `n` exchanged; every `approval_hash` still matches, because `n` is
not one of the ten sealed values.

```text
$ validate.py walk/n-order.yaml
(no output)                                                        rc=0
$ lint.py walk/n-order.yaml --strict
warning: cards[1].n: 1 does not ascend after 2 (n_ascending)       rc=3
→ a warning: present it as G4 like the page fill. It is not an error, the deck is
  publishable as it stands, and the missing renumbering is real: n and week are
  positional, and the seal does not cover them.
```

### 8.5 The two diagnostic classes, routed from their paths alone

```text
$ validate.py walk/prov-date-error.yaml
cards[0].provenance.definition_dump_date: 2026-02-30 is not a real calendar date (definition_dump_date_is_real_date)   rc=1
→ provenance.* → vocab-fetch.

$ validate.py walk/text-error.yaml
cards[0].part_of_speech: '' should be non-empty                     rc=1
→ card text → vocab-draft.
```

Both were one exact text edit of the clean deck: the first replaced card 1's dump date with
`'2026-02-30'`, the second emptied card 1's `part_of_speech`. Nothing else in either deck changed, so
the two routes differ only in the class of the path, which is all review had to go on.

## 9. Handoff

- **A clean run** — `validate.py` exit 0 **and** `lint.py --strict` exit 0 — hands the deck to
  **`vocab-render`**, which reports the sheet count, the page size and the print instructions.
- **An accepted exit 3** — re-run without `--strict`, exit 0 — hands the deck to **`vocab-render`** in the
  same way, and the report carries the warning line and the acceptance with it (§6).
- **A refusal** stops the chain where it is and hands the deck to the routed skill
  (`vocab-draft`, `vocab-fetch`, `vocab-restyle` or `vocab-new`) with the diagnostic lines that refused
  it, verbatim. The deck does not go on to render.

Report, in every case: the deck path; the two invocations and their exit codes; every line they printed,
or that they printed nothing; each diagnostic's route and the class that decided it; each warning and the
decision the human made, if they made one; and, on a refusal, that the deck did not reach render.

## 10. What this skill never does

- **Never edits a card, a hash, a header value or a file.** No text field, no seal, no `n`, no `print`
  block, no second deck, no report file.
- **Never runs `approval_hash.py`**, `render_duplex.py`, or any script that writes.
- **Never runs `lint.py` before `validate.py`**, on a deck the validator refused, or with
  `--allow-draft`; and never runs `lint.py --strict` twice to confirm a warning.
- **Never infers whether a value was transcribed or edited**, and never calls a value one or the other.
  It routes by field class and says so (§4).
- **Never re-implements a check** `validate.py` or `lint.py` already performs — no schema read, no hash
  recomputation, no page arithmetic of its own. The scripts are the verdict; review is the carrier.
- **Never presents exit 3 as a pass or as a failure**, and never claims an acceptance is recorded in the
  deck; it is the human's word and the run's output (§6).
- **Never routes a refusal to "the user is told."** Every refusal names a skill and the artefact that
  travels with it.
