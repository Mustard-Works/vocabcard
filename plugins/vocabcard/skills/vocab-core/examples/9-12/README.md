# The 9-12 starter deck

`deck.yaml` holds the thirty-two 9-12 cards this version ships: thirty-two words, one card each, on a 2x4
sheet at `standard`, eight cards a page over four weeks — eight pages, one sheet per week. It is a
**starter** deck: an example of what the chain produces at this band, not a vocabulary programme.

## Where the words come from

The thirty-two words are the `9-12` band of the project's own starter list,
`../../wordlists/vocabcard-example-decks.yaml` — written by this project from the band's register, not
copied from any third-party list. The four references the v0.6.0 handoff names were read at their licence
statements only and none is a source of words; the reads, dates and verdicts are in
`../../wordlists/README.md` beside the list.

Each card's definition and example were chosen by `fetch_word.py` and `disambiguate.py` from the staged
index and copied onto the card by the nine-row mapping: definitions are Simple Wiktionary (kaikki.org
Wiktextract, `2026-12-31`, `CC-BY-SA-4.0`), and each example names its own source — Wiktionary
(`CC-BY-SA-4.0`) or Tatoeba (`CC0-1.0`). **No sentence in this deck was written by this project or its
agents**: every string is byte-identical to the source row it came from, which is why `modified` is `false`
on all thirty-two.

**A sense id is the definition's, and an example's sense is matched by content.** The index's `examples`
table is keyed by `word` and has no sense column, so an example cannot be *stored* against a sense. Where a
card keeps its sense and takes a different example, the id below is the definition's and the example is the
source's text for that word, chosen by what it says.

## Licence

The deck — like everything under `examples/**` — is **`CC-BY-SA-4.0`**, and `REUSE.toml` annotates the
directory as such:

```
[[annotations]]
path = ["plugins/vocabcard/skills/vocab-core/examples/**"]
SPDX-FileCopyrightText = "2026 VocabCard contributors"
SPDX-License-Identifier = "CC-BY-SA-4.0"
```

That is not a preference: the definitions and examples are third-party text under CC BY-SA 4.0 and CC0 1.0,
and the deck that carries them inherits the terms its sources allow.

## The batch sign-off

**2027-01-01T10:44:17Z.** TJ answered with the fourth option — not a letter — in the operator terminal,
recorded verbatim on `qitem-20270101104423-8224c78f70453d9b`:

> Fix the five, seal the four as they stand

Which meant: fix `bias`, `motive`, `stimulus`, `context` and `resilient` by selection, and ship `paradox`,
`inherit`, `prevalent` and `scarce` with their source defects named rather than lose the words.

### The five that were fixed

| word | sense id | what it says now | pair |
|---|---|---|---|
| `stimulus` | **37711** (a different sense — the old definition was technical and its example economic) | "A stimulus is something that is noticed by the senses." / "The mice responded with fear to the painful stimulus." | 107 / 309 |
| `motive` | **3459**, example #2 of that sense's own dump line | "A motive is a reason to do something." / "What are the motives behind this change?" | 77 / 309 |
| `context` | **2185**, example #2 of that sense's own dump line | "Something's context is the situation that it happens in." / "The actions of a business cannot be fully understood except in the context of a particular organisation." — no typo, and shorter than the 28-word sentence it replaces | 160 / 309 |
| `resilient` | sense **73029** carries no example of its own; a word-keyed Tatoeba sentence | "A resilient person is someone who is able to recover quickly from difficulties or challenges." / "The Kabyle people are resilient; when they want, they harden more than granite." (Tatoeba `9988290`, `CC0-1.0`) | 172 / 309 |
| `bias` | **6132**, example #2 of that sense's own dump line — see the constraint below | "A bias is a preference in one direction that makes things unequal." / "They had plans for an international centre, with a strong political bias." | 139 / 309 |

**`bias` is a choice under a constraint, not a clean result.** Every source sentence this word carries is
political: the two under sense 6132 are the death-penalty-and-race sentence it used to carry and the
international-centre sentence it now carries, and the verb sense's examples are about sexism in language.
The international-centre sentence is the mildest of them. **The card therefore still carries a political
register, which the owner chose not to remove** — there was nothing apolitical to select.

### The four that ship with their defects named

TJ chose to keep these words rather than drop them. Each is a defect **the rule cannot fix**, because the
only fix would be writing a new sentence:

| word | the defect, as shipped |
|---|---|
| `paradox` | the example is a two-speaker argument about the word — *'"That's a tautology." "No it's not. It's a paradox."'* — rather than a use of it. One sense carries only this sentence, and the definition is the source's own text |
| `inherit` | the definition is a fragment, not a sentence: *"Getting the characteristics of its parents."* — the source's own gloss, and rewriting it would be authoring |
| `prevalent` | the gloss reads *"widespread at a certain area and time"* — "at" where English wants "in". The source's grammar; the card's example is what the source pairs with it |
| `scarce` | the gloss reads *"there is almost nothing to very little left"* — clumsy in the source, and the only gloss the index carries |

## What the budget means, and what it does not

**`B = 309` says "this text fits the cell". It does not say "this is 9-12 language".** The budget is a
physical measurement of the 2x4 `standard` cell: the rule refuses a pair the cell cannot carry, and that is
all it claims. Whether a word belongs in a seventeen-year-old's week — and whether a political sentence
belongs on a card — is a judgement the person makes at the batch sign-off, which is how the five above were
fixed and the four above were kept.

## Printing

The rendered sheet is produced by `render_duplex.py` from this deck. **Every figure here is read out of the
shipped `fit_report.json`** at `~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.6/render/fit_report.json`:

| field (that file) | value |
|---|---|
| `pass` | `true` |
| `pages` | `8` |
| `max_overflow_px` | `0` |
| `colophon_clearance_in` | `0.2448` |
| `colophon_clearance_floor_in` | `0.2` |

No card has a `split_violations` entry. The widest card is `cite` (n=21) at 119 + 103 = **222 of 309**
characters, a margin of 87.
