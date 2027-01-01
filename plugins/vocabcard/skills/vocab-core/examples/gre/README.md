# The GRE starter deck

`deck.yaml` holds the forty-eight GRE cards this version ships: forty-eight harder words, one card each, on a
2x6 sheet at `compact`, **twelve cards a page over four weeks** — eight pages, four duplex sheets, every cell
of a twelve-cell sheet filled. It is a **starter** deck: an example of what the chain produces at this band,
not a vocabulary programme.

## Where the words come from

The forty-eight words are the `gre` band of the project's own starter list,
`../../wordlists/vocabcard-example-decks.yaml` — written by this project from the band's register, not copied
from any third-party list. The four references the v0.6.0 handoff names were read at their licence statements
only and none is a source of words; the reads, dates and verdicts are in `../../wordlists/README.md`.

Each card's definition and example were chosen by `fetch_word.py` and `disambiguate.py` from the staged index
and copied onto the card by the nine-row mapping: definitions are Simple Wiktionary (kaikki.org Wiktextract,
`2026-12-31`, `CC-BY-SA-4.0`), and each example names its own source — Wiktionary (`CC-BY-SA-4.0`), Tatoeba
(`CC0-1.0`) or Open English WordNet 2026 (`CC-BY-4.0`). **No sentence in this deck was written by this project
or its agents**: every string is byte-identical to the source row it came from, so `modified` is `false` on
all forty-eight.

**A sense id is the definition's, and an example's sense is matched by content** — the index's `examples`
table is keyed by `word` and has no sense column.

## Licence

The deck — like everything under `examples/**` — is **`CC-BY-SA-4.0`**, and `REUSE.toml` annotates the
directory as such:

```
[[annotations]]
path = ["plugins/vocabcard/skills/vocab-core/examples/**"]
SPDX-FileCopyrightText = "2026 VocabCard contributors"
SPDX-License-Identifier = "CC-BY-SA-4.0"
```

That is not a preference: the definitions and examples are third-party text, and the deck that carries them
inherits the terms its sources allow.

## The batch sign-off

**2027-01-01, Slack ts `1798826339.225309`.** TJ answered **`1. a`**, verbatim, on
`qitem-20270101113313-e23e7351498fa0f6`: fix every card the dictionary can fix, and come back with one list
of whatever it cannot. (The second item in that message, `2. A`, re-confirmed the college nine-card swap
already executed at `31f91d1`; the college deck was not touched.)

**The presentation is generated, not composed**: the stdout of
`~/.hacf/vocabcard-hacf/bin/present_deck.py` over this deck — forty-eight card lines, card count 48, sha256
**`49d5a4313c073cd4e1eaf3071358f94558c8077b2c20233f3c0f11b71d3a361f`** for the deck as it now
stands.

### Seven cards fixed by selection

| word | sense id | what it says now | pair |
|---|---|---|---|
| `belligerent` | **34602** | "To be belligerent means to be very eager to fight; aggressive." / "Do not offend that belligerent man or else he will beat you up!" | 125 / 278 |
| `obfuscate` | **8794** | "If you obfuscate a situation or comment, you deliberately make it more confusing so that you can hide the truth." / "Before leaving the scene, the murderer set a fire to obfuscate any evidence of his or her identity." | 211 / 278 |
| `gregarious` | **35975** | "An animal is gregarious if they travel together in herds or packs." / "Spotted hyenas are gregarious because they are always with others of their species." | 149 / 278 |
| `articulate` | **22799** | "If you articulate, that means you speak clearly or effectively." / "If he would just articulate, I might be able to understand him." | 126 / 278 |
| `authentic` | **30637** | "Conforming to reality and therefore worthy of trust, reliance, or belief." / "The report was completely authentic." | 109 / 278 |
| `decisive` | **38086** | "If you are decisive, you are strong enough to quickly choose between things." / "The new mayor was a decisive leader." | 112 / 278 |
| `denounce` | 49376 (same sense) | the definition is unchanged; the example is Tatoeba `9981276`, "My sentences are original: this is why those who shamelessly plagiarize me denounce themselves." | 171 / 278 |

Every string is byte-identical to its source row and `modified` is `false`.

### Seventeen cards the dictionary could not fix — swapped, by the owner

One list carried these seventeen with their defects and with swap candidates run through the chain. **TJ
answered `A`**, verbatim, in the operator terminal at **`2027-01-01T18:08` on `qitem-20270101180247`**: swap
all seventeen. **A variant that would have kept `ignominious` and `fastidious` by punctuating their source
definitions was shown with its reasoning and declined** — so every definition in this deck remains untouched
source text, and **no card anywhere in the 196 carries `modified: true`**.

| out (defect) | in | sense | pair | example surface |
|---|---|---|---|---|
| `pernicious` (medical sense over a fragment) | **`ominous`** | 25222 | 87/278 | word-keyed |
| `magnanimous` (one fragment) | **`impartial`** | 4138 | 61/278 | sense row |
| `banal` (one fragment) | **`mundane`** | 8479 | 100/278 | word-keyed |
| `impassive` (every row a fragment) | **`solemn`** | 33075 | 109/278 | word-keyed |
| `lucid` (every row a fragment) | **`transparent`** | 4723 | 89/278 | sense row |
| `malleable` (no sentence example) | **`versatile`** | 39830 | 183/278 | sense row |
| `ostentatious` (every row a fragment) | **`elaborate`** | 33292 | 189/278 | sense row |
| `assiduous` (one fragment) | **`meticulous`** | 48419 | 134/278 | sense row |
| `benign` (every row a fragment) | **`tentative`** | 27439 | 101/278 | sense row |
| `complacent` (one fragment) | **`stagnant`** | 28105 | 81/278 | word-keyed |
| `conspicuous` (every row a fragment) | **`unique`** | 3353 | 122/278 | sense row |
| `depict` (example without a final stop) | **`embody`** | 55050 | 111/278 | word-keyed |
| `ignominious` (definition without a final stop) | **`ruthless`** | 39849 | 124/278 | word-keyed |
| `fastidious` (definition ends in a quoted gloss) | **`scrutinize`** | 39816 | 108/278 | sense row |
| `fervent` (the source typo "vert") | **`spontaneous`** | 25257 | 162/278 | sense row |
| `laconic` (a sentence that says little) | **`subtle`** | 29308 | 105/278 | sense row |
| `ubiquitous` (the same) | **`inevitable`** | 7343 | 88/278 | word-keyed |

Each new card keeps the outgoing word's `n` and `week`, so the order and the sheets do not shuffle, and
`wordlists/vocabcard-example-decks.yaml` carries the same seventeen in the same slots. Three pool words were
read and passed over — `lenient` (its gloss has no final stop), `stern` (its example is a proper name),
`evoke` (a typo in its gloss) — and `hypothesis` is already a 9-12 card.

**The seven earlier fixes are untouched**, and the re-approval restamped exactly the seventeen swapped cards:
the other thirty-one hashes are the ones the first seal wrote.

## What the budget means, and what it does not

**`B = 278` says "this text fits the cell". It does not say "this is GRE vocabulary".** The budget is a
physical measurement of the 2x6 `compact` cell: the rule refuses a pair the cell cannot carry, and that is all
it claims. Whether a word belongs in a GRE reader's week is a judgement the person makes at the batch
sign-off, which is how the seven above were fixed and the seventeen above were flagged.

## Printing

The rendered sheet is produced by `render_duplex.py` from this deck. **Every figure here is read out of the
shipped `fit_report.json`** at `~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.8/render/fit_report.json`:

| field (that file) | value |
|---|---|
| `pass` | `true` |
| `sheets` | `4` |
| `pages` | `8` |
| `max_overflow_px` | `0` |
| `colophon_clearance_in` | `0.2448` |
| `colophon_clearance_floor_in` | `0.2` |

No card has a `split_violations` entry. The widest card is `obfuscate` (n=28) at 112 + 99 = **211 of 278**
characters, a margin of 67.
