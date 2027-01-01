# The college starter deck

`deck.yaml` holds the forty college cards this version ships: forty academic words, one card each, on a 2x5
sheet at `compact-medium`, **ten cards a page over four weeks** — eight pages, one sheet per week (the
contract's division: 40 = 4 × 10 on a 2x5 grid, whose ten cells a sheet fills exactly). It is a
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

**The batch was generated, not composed, and each hash belongs to one deck state.** All three are the
stdout of `~/.hacf/vocabcard-hacf/bin/present_deck.py`, forty card lines and card count 40 each:

| deck state | what it was | sha256 |
|---|---|---|
| `c87cf0a` | the batch as presented to TJ | `cd341dfb60a00baf4201d808941c4330186921270080b3d0784feac1bcd12980` |
| `21943b5` | after the five fixes, sealed | `46629bd240092eac9ebda540faba6aee5bd07a0b1b3eeee5007154369383c4a8` |
| `31f91d1` | after the nine swaps, sealed — **this deck** | `eaf6c99ee1b1630107f778a07ef768f0e2e9ed07241cbb406083e1edf8c72d97` | An earlier, hand-typed presentation of this deck was wrong — forty-one lines for forty cards, one
card that does not exist — and was superseded by a generated one; the requirement now says a presentation
that cannot be regenerated from the deck file is a defect.

### Five cards fixed by selection

Each takes a different **source sense**, so the definition, the part of speech and the example agree, which
was the defect in each. Every string is byte-identical to its source row; `modified` stays `false`.

| word | sense id | what it says now | pair |
|---|---|---|---|
| `derivative` | **44145** (noun, not the mathematics) | "A derivative is something which is based on another." / "No derivative works are permitted." | 86 / 293 |
| `pragmatic` | **13008** | "If something is pragmatic, it is about pragmatics." / "Pragmatics can be different between groups of people that speak the same language. The rich may not have the same pragmatic rules as the poor." | 192 / 293 |
| `pedagogy` | **63609** | "Pedagogy is the activities of educating, teaching or instructing." / "Teaching everything at once is bad pedagogy." | 109 / 293 |
| `validity` | **4047** (evidence and statements, not a licence) | "The validity of evidence, a statement, a reason, etc. is the level to which it is true or reasonable." / "Due to the doubts about the validity of the evidence presented, the case cannot go forward." | 192 / 293 |
| `taxonomy` | **31776** | "Taxonomy is dividing things into categories and groups." / "What's the difference between taxonomy and ontology?" | 107 / 293 |

### Nine cards the dictionary could not fix — swapped, by the owner

A single follow-up question carried these nine, each with its defect and with swap candidates run through
the chain. **TJ answered `A`**, verbatim, at **`2027-01-01T10:58Z`** on
`qitem-20270101105816-d4a766fc3670df69`: swap all nine for the package, and move the word list in the same
commit. The nine replacements are **editorial decisions about what the deck teaches**, taken by TJ — the
old words were chosen words whose only dictionary entries are defective.

| out | in | sense | the new card | example surface |
|---|---|---|---|---|
| `underlying` | **`attribute`** | 4372 | "An attribute is a part, feature, or characteristic." / "A good sense of humour is an essential attribute for a doctor to have." | sense row |
| `induction` | **`deduction`** | 3375 | "Deduction is the process or result of thinking about information to find an answer or opinion." / "A detective must uncover the murderer by logical deduction from facts." | sense row |
| `threshold` | **`reliability`** | 52058 | "Reliability is the quality of being reliable." / "Trust is built on honesty and reliability." | word-keyed (Tatoeba) |
| `contingent` | **`theoretical`** | 30350 | "Theoretical is about theory rather than its practical application." / "Entanglement is important but difficult to study, both in terms of a theoretical understanding and doing experiments." | sense row |
| `reciprocal` | **`coherence`** | 6220 | "Coherence is the property of being connected, especially of ideas." / "Even if the story lacks logical coherence, it is still a fun film to watch." | sense row |
| `replication` | **`methodology`** | 44346 | "Methodology is the study of methods used in a particular field or activity." / "Do you understand the methodology?" | word-keyed (Tatoeba) |
| `caveat` | **`assess`** | 2073 | "If you assess a person, idea, skill, process, etc., you judge or measure them." / "In today's test, we will be assessing your ability to write clearly." | sense row |
| `substantiate` | **`qualitative`** | 5927 | "A reason, idea or writing is qualitative if it is about the way something is, or about the thing's qualities, but not about amounts." / "I have a qualitative idea of what his work is like, but I don't know how much work he's done." | sense row |
| `synthesis` | **`analogy`** | 28331 | "An analogy is a likeness or a comparison between two things that have some features that are the same and others which are different." / "Several quite obvious analogies between the two authors can be made." | sense row |

Each new card keeps the outgoing word's `n` and `week`, so the order and the sheets do not shuffle, and
`wordlists/vocabcard-example-decks.yaml` carries the same nine in the same slots. Seven examples came from
the definition's own sense row; `reliability` and `methodology` came from the word-keyed Tatoeba table.
`correlate` was excluded from the candidates (a noun gloss over a verb example — the `derivative` defect),
`statistical` (a fragment) and `hypothesis` (already a 9-12 card).

**The five earlier fixes are untouched**, and the re-approval restamped exactly the nine swapped cards: the
other thirty-one hashes are the ones the first seal wrote.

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
| `pages` | `8` |
| `max_overflow_px` | `0` |
| `sheets` | `4` |
| `colophon_clearance_in` | `0.2448` |
| `colophon_clearance_floor_in` | `0.2` |

No card has a `split_violations` entry. The widest card is `qualitative` (n=28) at 132 + 93 = **225 of 293**
characters, a margin of 68.
