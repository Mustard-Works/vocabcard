---
name: vocab-new
description: The intake that opens a deck — eight answers plus the stated header table, written as a deck.yaml header carrying all twelve required values and a words.txt. It runs no script, and its one successor is vocab-fetch.
---

# vocab-new — the intake: eight answers, a stated header table, one deck header

This is gate **G1** of the chain, and the only step that runs before any word is looked up. It asks eight
questions, writes `deck.yaml` and `words.txt` from a table in which every header value has a named source,
and quotes the derived or defaulted values back so the user can change any of them.

**No script runs in this skill.** Nothing here reads the index, validates, lints, seals or renders;
`vocab-new` writes two text files and stops. Scripts, paths, exit codes, the card mapping and the refusals
are in `../vocab-core/SKILL.md`, and this file cites it rather than restating it.

**Its one successor is `vocab-fetch`.** Nothing else follows this skill.

---

## 1. The eight questions

Ask them one at a time, in this order, in plain language. Take the answer the user gives; where a default
exists, offer it as the default rather than making the user type it out.

| # | Question | Accepted answers | Default |
|---|---|---|---|
| 1 | Which grade band is the deck for? | `k-2`, `3-5`, `6-8`, `9-12`, `college`, `gre`, `custom` | none — asked |
| 2 | What is the deck's title? | free text, printed as given | none — asked |
| 3 | Which words? | a pasted list, or the name of a list the user points at | none — asked |
| 4 | Which paper size? | `letter`, `a4` | `letter` |
| 5 | Which grid? | `2x2`, `2x3`, `2x4`, `2x5`, `2x6` | the band's row in `data/capacity.json` |
| 6 | Which theme? | `color`, `mono`, `dark` | `color` |
| 7 | Which type scale? | `extra-large`, `large`, `standard`, `compact-medium`, `compact` | the band's row in `data/capacity.json` |
| 8 | May this deck carry agent-drafted example sentences? | `yes`, `no` | **none — a permission question, never defaulted** |

**Question 3, the words.** Accept either a pasted list or the name of a list that already exists (this
version ships no seed list; a band seed list lands in v0.6.0 and drops into this same question without a
change here). Write the words into `words.txt` either way, one word per line, in the order given — do not
sort them, because `vocab-fetch` numbers cards `1…N` in `words.txt` order. Record the name as
`source_policy.primary_wordlist`, which defaults to `user-supplied` when the words were pasted rather than
named.

**Question 5 and 7, the band rows.** Read the band's row out of `data/capacity.json` (its `grid` and
`type_scale` fields) and offer those two values as that band's defaults; the table's own rows are `k-2`
`2x2` / `extra-large`, `3-5` `2x3` / `large`, `6-8` and `9-12` `2x4` / `standard`, `college` `2x5` /
`compact-medium`, `gre` `2x6` / `compact`. The band `custom` is not one of those rows, so there is nothing
to default to: say **"`custom` has no measured row, so you choose the grid and type scale; nothing is
defaulted because nothing was measured for it"**, and require both answers. A value the product never
measured is a value the user supplies — the same discipline as §9. If a `custom` deck ever needs its own
capacity, that is a measurement in a future version, not a fallback here. The measurements in
`data/capacity.json` were taken at page size `letter`; choosing `a4` changes the paper, not those
measurements (`../vocab-core/SKILL.md` §2).

**Question 8 is a permission, not a setting.** It gates the only path by which a card with no example can
ever be completed: `example_source: agent_draft` is legal only when
`source_policy.allow_agent_draft_examples` is `true`, and when it is `false` a word the fallback leaves
exampleless is dropped at G2 rather than given a placeholder. There is no default, because either answer
is a decision the human has to make — an unstated one would decide whether such a card is completable at
all.

## 2. The header default table

Every header value, and where its value comes from. Write this table as it stands; a value that is not
covered here is a fault in this table, and the intake stops rather than inventing one.

| Header value | Source |
|---|---|
| `grade_band` | asked |
| `title` | asked |
| `description` | `""` unless the user offers one (the schema allows empty) |
| `print.page_size` | asked, default `letter` |
| `print.grid` | asked, default the band's row in `data/capacity.json` (`k-2` `2x2` … `gre` `2x6`) |
| `print.type_scale` | asked, default the band's row in `data/capacity.json` (`extra-large` … `compact`) |
| `print.theme` | asked, default `color` |
| `print.cards_per_page` | **derived**: the grid's capacity, 2 × N (invariant 2 holds by construction); the user may lower it and that is the only value that changes the week arithmetic |
| `source_policy.primary_wordlist` | the name the user gives, default `user-supplied` |
| `source_policy.license` | `CC-BY-SA-4.0` — the deck republishes Wiktionary text, so it inherits the share-alike |
| `source_policy.dictionary_source` | `Wiktionary (kaikki.org Wiktextract)` |
| `source_policy.allow_agent_draft_examples` | asked — no default; `false` means a word the fallback leaves exampleless is a G2 drop, not a placeholder |

That is twelve values: seven asked (`grade_band`, `title`, `page_size`, `grid`, `theme`, `type_scale`,
`allow_agent_draft_examples`), and five this table supplies.

## 3. `cards_per_page` is derived, and it is the only value that moves the weeks

`print.grid` is the physical capacity of a sheet: `2xN` means 2 columns by N rows, so `2x2` is 4 slots
and `2x6` is 12. `print.cards_per_page` is the requested placement count, and the validator's invariant 2
requires it to be at most that capacity. Write it as the capacity — 2 × N — so the invariant holds by
construction and nothing has to be checked afterwards.

It is the only header value that changes a later week's arithmetic: `vocab-fetch` puts
`floor((i-1) / cards_per_page) + 1` on each card, so one week's cards fill one sheet. A user may lower it
below the capacity — put fewer cards on a sheet, more weeks — and when they do, re-state the derivation
("grid `2x4` holds 8; you asked for 6, so each week is 6 cards and the last sheet is partial") instead of
leaving the number unexplained. Never raise it above the capacity: the validator refuses that deck.

## 4. What it writes

Two files, and nothing else. `deck.yaml` is the header block with `cards: []`; `words.txt` is the words,
one per line, in the order given — the format `index_kaikki.py --words` accepts
(`../vocab-core/SKILL.md` §3). For a `k-2` intake — title "Spring Words — Grade 1", ten pasted words,
and every default accepted, with the permission answered `yes` — the intake writes exactly this:

```yaml
grade_band: k-2
title: "Spring Words — Grade 1"
description: ""
print:
  page_size: letter
  grid: 2x2
  cards_per_page: 4
  type_scale: extra-large
  theme: color
source_policy:
  primary_wordlist: user-supplied
  license: CC-BY-SA-4.0
  dictionary_source: Wiktionary (kaikki.org Wiktextract)
  allow_agent_draft_examples: true
cards: []
```

```text
meadow
brave
forest
curious
apple
quiet
gentle
journey
harvest
patient
```

`cards_per_page: 4` is `grid: 2x2`'s capacity, 2 × 2 — derived, not chosen. This example is an
illustration of the format, not a record of the chain's walk: a ten-word list and a three-word one
produce the same header and differ only in `words.txt`, which keeps the order it is given. The deck a
user gets carries their title, their words and their answers.

## 5. Quote the defaults back

Before handoff, quote back every value the user did not type. On the default path there are seven, but
the count is a property of the path, not of the product: a `custom` deck has five, because the user
types `grid` and `type_scale`, and offering a description or naming a word list lowers it again. The
table below names every value that can be defaulted, each with the source of its value, so none of them
is invisible:

| Value written | Where it came from |
|---|---|
| `description: ""` | not offered, so empty |
| `print.page_size` | your default, `letter` |
| `print.grid` | the band's row in `data/capacity.json` |
| `print.type_scale` | the band's row in `data/capacity.json` |
| `print.theme` | your default, `color` |
| `print.cards_per_page` | derived from the grid: 2 × N |
| `source_policy.primary_wordlist` | `user-supplied`, because the words were pasted |

Offer to change any of them, and re-state the deck if one changes.

**A default is a choice the product makes for the user, and the user may override it.** Those are
defaults, which is why they are quoted back with an offer to change them.

**A constant is not a choice at all.** Two further header values follow from the source the deck is built
on and are fixed by it: `source_policy.license: CC-BY-SA-4.0` (the deck republishes Wiktionary text, so the
share-alike travels with it) and `source_policy.dictionary_source: Wiktionary (kaikki.org Wiktextract)`.
Say both out loud as well, and say why they are fixed — a reader who cannot tell a default from a constant
will think the licence is negotiable, and it is not: it changes only if what the deck republishes changes.

## 6. A dark deck does not print

If the answer to question 6 is `dark`, say this once, here, before writing anything:

> A `dark` deck previews on screen and cannot be printed: the renderer refuses it at exit 2, writing the
> HTML but no PDF. Choose `color` or `mono` if you want paper.

The refusal belongs at intake, not only at the renderer — this is the cheapest moment to change it.

## 7. The deck it writes is not admissible yet, and that is expected

A header-only deck is **not admissible** to `validate.py`: the schema requires at least one card, so the
validator exits **1** with `cards: [] should be non-empty`. `lint.py` stays silent and exits **0** on the
same deck — not because it accepts it, but because it runs *after* the validator and does not repeat it,
so it only reads a deck the validator has already let through. The division is deliberate: the validator
owns the schema and its four invariants, and the linter owns the questions a schema cannot express
(provenance, the seal, `n` order, a week's page fill). Say this plainly when the files are written, so
the first refusal is not a surprise and the linter's silence is not read as a bug: `vocab-fetch` fills
`cards` from the index, and only then does the deck become admissible to the rest of the chain. Until
then the deck carries no seal, no fit report and no PDF, and the chain produces none of them from it.

## 8. Handoff

Write the two files, quote the defaults back, and hand to **`vocab-fetch`**, which is this skill's
only successor. It refuses to start without `.cache/index.sqlite` and names the path it looked for.

## 9. What this skill never does

- **Never invents a header value.** If a value is missing from the table in §2, the table is wrong and the
  intake stops rather than filling the gap with a plausible default.
- **Never defaults `allow_agent_draft_examples`.** It is a permission question and it must be answered.
- **Never runs a script** — not `validate.py`, not `lint.py`, not `fetch_word.py`, not `index_kaikki.py`.
  It writes two text files. The refusal quoted in §7 was observed by running the validator outside this
  skill; the skill itself does not run it.
- **Never writes a card**, an `n`, a `week` or an `approval_hash`, and never writes a seed word list — the
  words are the user's.
- **Never asks for a definition or example length.** The budget is `lint.py`'s and it is already
  assigned (`../vocab-core/SKILL.md` §7); asking here would invite a limit the scripts do not read.
- **Never lets the user believe a `dark` deck will print.**
