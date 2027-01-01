# The 6-8 starter deck

`deck.yaml` holds the thirty-two 6-8 cards this version ships: thirty-two words, one card each, on a 2x4
sheet at `standard`, eight cards a page over four weeks — eight pages, one sheet per week. It is a
**starter** deck: an example of what the chain produces at this band, not a vocabulary programme.

## Where the words come from

The thirty-two words are the `6-8` band of the project's own starter list,
`../../wordlists/vocabcard-example-decks.yaml` — written by this project from the band's register, not
copied from any third-party list. The four references the v0.6.0 handoff names were read at their licence
statements only and none is a source of words; the reads, dates and verdicts are in
`../../wordlists/README.md` beside the list.

Each card's definition and example were chosen by `fetch_word.py` and `disambiguate.py` from the staged
index and copied onto the card by the nine-row mapping: definitions are Simple Wiktionary (kaikki.org
Wiktextract, `2026-12-31`, `CC-BY-SA-4.0`), and each example names its own source — Wiktionary
(`CC-BY-SA-4.0`), Tatoeba (`CC0-1.0`) or Open English WordNet 2026 (`CC-BY-4.0`). **No sentence in this
deck was written by this project or its agents**: every string is byte-identical to the source row it came
from, which is why `modified` is `false` on all thirty-two.

**A sense id is the definition's, and an example's sense is matched by content.** The index's `examples`
table is keyed by `word` and has no sense column, so an example cannot be *stored* against a sense; where a
card keeps its sense and takes a different example, the id below is the definition's and the example is
the source's text for the word, chosen for that definition by what it says. Reading it the other way would
believe a provenance that is not recorded.

## Licence

The deck — like everything under `examples/**` — is **`CC-BY-SA-4.0`**, and `REUSE.toml` annotates the
directory as such:

```
[[annotations]]
path = ["plugins/vocabcard/skills/vocab-core/examples/**"]
SPDX-FileCopyrightText = "2026 VocabCard contributors"
SPDX-License-Identifier = "CC-BY-SA-4.0"
```

That is not a preference: the definitions and examples are third-party text under CC BY-SA 4.0, CC0 1.0
and CC BY 4.0, and the deck that carries them inherits the terms its sources allow. The rendered sheet and
the PDF carry the same text and the same licence.

## The batch sign-off

**2027-01-01T10:24:22Z.** TJ answered both open questions in the operator terminal, recorded verbatim on
`qitem-20270101102428-30a7edce3e920715`:

> 1. A
> 2. alloy

**A** meant: fix the five cards flagged at the batch before sealing. **`alloy`** meant: swap `latitude`
out for `alloy`, sense **30618**. (An "A" typed at `10:12:40Z` had no durable record and is **superseded
by this row**; nothing here or in the proof cites it as an owner answer.)

### The five, and where each came from

| word | kind of fix | sense id | what it says now |
|---|---|---|---|
| `orbit` | **different sense** — the astronomical one, in place of the political sense | **10544** | "An orbit is a circular path achieved by an object that goes around another that is generally bigger." / "The Earth's orbit around the sun is completed in nearly three hundred sixty-five days and a quarter of day." |
| `whisper` | **different sense** — the verb, so the definition and the example are one part of speech | **3401** | "When you whisper to someone, you talk very quietly; to talk with breath but no voice, with a quiet sound like the wind, so only people very near can hear what you say." / "Some people at the back of the room were whispering secrets." |
| `compass` | same sense, **different example** | **34690** | definition unchanged — it still carries no final full stop, which is the source's own shape and cannot be added without authoring; the example is Tatoeba `12775755`, "She checked her compass for direction.", `CC0-1.0` |
| `habitat` | same sense, **different example** | **35729** | example is Tatoeba `10723428`, "Koala populations are declining, largely due to habitat loss and fragmentation.", `CC0-1.0` |
| `latitude` | **left the deck** — see below | 28464 (departed) | `alloy`, sense **30618**, took its slot |

### `latitude` left, and `alloy` arrived

**Why `latitude` left.** It could not be fixed by selection at all: the staged index carries **one** sense
for it, id **28464**, whose gloss is ungrammatical in the source (*"Latitude refers to the angular from the
equator to the north or south pole of the earth"*); that sense's `examples_json` is empty; and the word's
only example row is the figurative fragment *"allowed his children considerable latitude in how they spent
their money"* (OEWN `14018633-n:0`). The owner chose the swap.

**What arrived.** `alloy`, through the same chain — `fetch_word.py` → `disambiguate.py --grade-band 6-8` →
`lint.split_rule` at B=309 — sense **30618**, *"An alloy is made by mixing one metal with another metal or
a metalloid."*, example *"Steel is an alloy made by mixing iron and carbon together."*, **pair 129 of
309**. The card keeps `latitude`'s position: `n` 30, week 4, so the order and the sheets do not shuffle.

**The list moved with it.** `../../wordlists/vocabcard-example-decks.yaml`'s 6-8 band carries `alloy` in
`latitude`'s slot, and `../../wordlists/README.md` records the swap with the same row and time.

**The pool, both ways.** `alloy` **leaves** the unused 6-8 candidates (it is a card now), and `latitude`
**rejoins** them as an unused candidate — not deleted, and not swappable back without another owner
decision, because the reason it left is a property of the source rather than of the card.

## What the budget means, and what it does not

**`B = 309` says "this text fits the cell". It does not say "this is 6-8 language".** The budget is a
physical measurement of the 2x4 `standard` cell: the rule refuses a pair the cell cannot carry, and that is
all it claims. Whether a word belongs in an eleven-year-old's week is a judgement the person makes at the
batch sign-off — which is how the five cards above came to be fixed and one word replaced.

## Printing

The rendered sheet is produced by `render_duplex.py` from this deck. **Every figure here is read out of the
shipped `fit_report.json`** at `~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.5/render/fit_report.json`, not
from memory or from another round's report:

| field (that file) | value |
|---|---|
| `pass` | `true` |
| `pages` | `8` |
| `max_overflow_px` | `0` |
| `colophon_clearance_in` | `0.2448` |
| `colophon_clearance_floor_in` | `0.2` |

No card has a `split_violations` entry. The widest card is `vaccine` (n=32) at 161 + 69 = **230 of 309**
characters, a margin of 79.
