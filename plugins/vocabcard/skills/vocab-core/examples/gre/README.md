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
**`9156cdfc95d9947b5be6e7088e67af1decde28570f72a0b5382146913a55541a`**.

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

### Seventeen cards the dictionary cannot fix — one list is with the owner

These ship as the source gives them. Each is unfixable by **selection**: the index holds one sense with one
example, or a gloss that is the source's own text, and the only repair would be writing a sentence.

| word | the defect, as shipped | why no source fixes it |
|---|---|---|
| `pernicious` | the example is a lowercase fragment in the medical sense — "lack of intrinsic factor can result in pernicious anemia" | one sense, one example, and the sense is the medicine |
| `magnanimous` | example is "magnanimous toward his enemies" | one sense, one example, and it is a fragment |
| `banal` | example is "the characters were well drawn but the plot was banal" | one sense, one fragment |
| `impassive` | both example rows are fragments | no complete sentence for the word |
| `lucid` | all three example rows are fragments | no complete sentence for the word |
| `malleable` | the example is "malleable metals such as gold"; the other sense carries no example at all | no complete sentence anywhere |
| `ostentatious` | both example rows are fragments | no complete sentence for the word |
| `assiduous` | example is "her assiduous attempts to learn French" | one sense, one fragment |
| `benign` | both example rows are fragments | no complete sentence for the word |
| `complacent` | example is "he had become complacent after years of success" | one sense, one fragment |
| `conspicuous` | both example rows are fragments | no complete sentence for the word |
| `depict` | the example has no final full stop | one sense, one example |
| `ignominious` | the definition has no final full stop — the source's own gloss | one sense; adding a stop would be authoring |
| `fastidious` | the definition ends `; "picky"`, without a final stop | one sense: the gloss is the source's text |
| `fervent` | the definition carries the source's typo, "vert enthusiastic" | one sense: the typo is the source's |
| `laconic` | "His answer was laconic." — a complete sentence that says little; the other row is a fragment | no better sentence for the word |
| `ubiquitous` | "Health problems are ubiquitous." — the same | one example, and it is that |

The follow-up list put to the owner carries, for each, two or three swap candidates from the GRE pool run
through the chain, so the choice is between real cards.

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
| `colophon_clearance_in` | `0.2422` |
| `colophon_clearance_floor_in` | `0.2` |

No card has a `split_violations` entry. The widest card is `obfuscate` (n=28) at 112 + 99 = **211 of 278**
characters, a margin of 67.
