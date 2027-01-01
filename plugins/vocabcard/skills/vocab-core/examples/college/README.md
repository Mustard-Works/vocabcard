# The college starter deck

`deck.yaml` holds the forty college cards this version ships: forty academic words, one card each, on a 2x5
sheet at `compact-medium`, eight cards a page over five weeks — ten pages, one sheet per week. It is a
**starter** deck: an example of what the chain produces at this band, not a vocabulary programme.

## Where the words come from

The forty words are the `college` band of the project's own starter list,
`../../wordlists/vocabcard-example-decks.yaml` — written by this project from the band's register, not
copied from any third-party list. The four references the v0.6.0 handoff names were read at their licence
statements only and none is a source of words; the reads, dates and verdicts are in
`../../wordlists/README.md` beside the list.

Each card's definition and example were chosen by `fetch_word.py` and `disambiguate.py` from the staged
index and copied onto the card by the nine-row mapping: definitions are Simple Wiktionary (kaikki.org
Wiktextract, `2026-12-31`, `CC-BY-SA-4.0`), and each example names its own source — Wiktionary
(`CC-BY-SA-4.0`) or Tatoeba (`CC0-1.0`). **No sentence in this deck was written by this project or its
agents**: every string is byte-identical to the source row it came from, so `modified` is `false` on all
forty.

**A sense id is the definition's, and an example's sense is matched by content** — the index's `examples`
table is keyed by `word` and has no sense column. Where an example came from a sense's own dump line
(`senses.examples_json`) rather than the word-keyed table, the card's provenance is the same nine fields;
the difference is which surface the string was read from.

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

**2027-01-01T10:52Z.** TJ answered **`a`**, verbatim, on `qitem-20270101105259-19efbd0f5fed3a91`: **fix
every card that the dictionary can fix, then one follow-up question covering whatever it cannot.** Not a
question per card.

**The batch was generated, not composed.** Its presentation is the stdout of
`~/.hacf/vocabcard-hacf/bin/present_deck.py` over this deck — forty card lines, card count 40, and the
sha256 `46629bd240092eac9ebda540faba6aee5bd07a0b1b3eeee5007154369383c4a8`. An earlier, hand-typed
presentation of this deck was wrong — forty-one lines for forty cards, one card that does not exist — and
was superseded by this one; the requirement now says a presentation that cannot be regenerated from the
deck file is a defect.

### Five cards fixed by selection

Each takes a different **source sense**, so the definition, the part of speech and the example agree, which
was the defect in each. Every string is byte-identical to its source row; `modified` stays `false`.

| word | sense id | what it says now | pair |
|---|---|---|---|
| `derivative` | **44145** (noun, not the mathematics) | "A derivative is something which is based on another." / "No derivative works are permitted." | 86 / 293 |
| `pragmatic` | **13008** | "If something is pragmatic, it is about pragmatics." / "Pragmatics can be different between groups of people that speak the same language. The rich may not have the same pragmatic rules as the poor." | 192 / 293 |
| `pedagogy` | **27420** | "Pedagogy is the activities of educating, teaching or instructing." / "Teaching everything at once is bad pedagogy." | 109 / 293 |
| `validity` | **4047** (evidence and statements, not a licence) | "The validity of evidence, a statement, a reason, etc. is the level to which it is true or reasonable." / "Due to the doubts about the validity of the evidence presented, the case cannot go forward." | 192 / 293 |
| `taxonomy` | **47050** | "Taxonomy is dividing things into categories and groups." / "What's the difference between taxonomy and ontology?" | 107 / 293 |

### Nine cards the dictionary cannot fix — one question open

These are shipped as the source gives them, and **a single follow-up question is with the owner** about
replacing them, because the only repair available in the index would be writing a sentence:

| word | the defect, as shipped | why no source fixes it |
|---|---|---|
| `underlying` | tagged `verb` against an adjectival gloss and example | every candidate the source carries for the word is tagged `verb`; the gloss is the source's own |
| `induction` | the general gloss is circular — "The act of inducting something." — over a lowercase fragment | the other senses carry no usable example, and the ceremony sense's only sentence is a fragment |
| `threshold` | the example is a lowercase fragment in a figurative sense — "on the threshold of manhood" | every example row for the word is an OEWN fragment; there is no complete sentence to select |
| `contingent` | the example is a lowercase fragment — "they had to plan for contingent expenses" | every example for the word is an OEWN fragment |
| `reciprocal` | the example is a lowercase fragment — "risk is the reciprocal of safety" | the candidates' examples are all fragments; the one complete sentence belongs to a sense the chain does not offer |
| `replication` | the example is a lowercase fragment with no final stop | the repeat-an-experiment sense carries no example at all, and the other's only sentence is that fragment |
| `caveat` | the example has the source's own grammar error and no final stop — "There are several caveats that concerns…" | one sense, one example, and the word-keyed rows are fragments |
| `substantiate` | the example is a fragment with no final stop | one sense, one example, and it is the only text the word has |
| `synthesis` | no sense pairs a gloss with an example that illustrates it | the logic gloss sits over a protein-synthesis sentence, the philosophy gloss over single crystals, the rhetoric gloss over a watercolour |

The follow-up question offers swap candidates from the college pool for each, run through the chain and
listed with their gloss, example and pair so the choice is between cards, not labels.

## What the budget means, and what it does not

**`B = 293` says "this text fits the cell". It does not say "this is college language".** The budget is a
physical measurement of the 2x5 `compact-medium` cell: the rule refuses a pair the cell cannot carry, and
that is all it claims. Whether a word belongs in a college reader's week is a judgement the person makes at
the batch sign-off, which is how the five above were fixed and the nine above were flagged.

## Printing

The rendered sheet is produced by `render_duplex.py` from this deck. **Every figure here is read out of the
shipped `fit_report.json`** at `~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.7/render/fit_report.json`:

| field (that file) | value |
|---|---|
| `pass` | `true` |
| `pages` | `10` |
| `max_overflow_px` | `0` |
| `colophon_clearance_in` | `0.2422` |
| `colophon_clearance_floor_in` | `0.2` |

No card has a `split_violations` entry. The widest card is `empirical` (n=1) at 89 + 134 = **223 of 293**
characters, a margin of 70.
