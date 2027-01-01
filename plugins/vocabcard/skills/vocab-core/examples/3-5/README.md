# The 3-5 starter deck

`deck.yaml` holds the twenty-four 3-5 cards this version ships: twenty-four words, one card each, on a
2x3 sheet at `large`, six cards a page over four weeks — eight pages, one sheet per week. It is a
**starter** deck: an example of what the chain produces at this band, not a vocabulary programme.

## Where the words come from

The twenty-four words are the `3-5` band of the project's own starter list,
`../../wordlists/vocabcard-example-decks.yaml` — written by this project from the band's register, not
copied from any third-party list. The four references the v0.6.0 handoff names were read at their
licence statements only and none is a source of words; the reads, dates and verdicts are in
`../../wordlists/README.md` beside the list.

Each card's definition and example were chosen by `fetch_word.py` and `disambiguate.py` from the staged
index and copied onto the card by the nine-row mapping: definitions are Simple Wiktionary
(kaikki.org Wiktextract, `2026-12-31`, `CC-BY-SA-4.0`), and the examples come from the source each card
names — Wiktionary (`CC-BY-SA-4.0`), Tatoeba (`CC0-1.0`) or Open English WordNet 2026 (`CC-BY-4.0`).
**No sentence in this deck was written by this project or its agents**: every string is byte-identical
to the source row it came from, which is why `modified` is `false` on all twenty-four.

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
and CC BY 4.0, and the deck that carries them inherits the terms its sources allow. The rendered sheet
and the PDF carry the same text and the same licence.

## The batch sign-off

**2027-01-01.** TJ answered **A**, verbatim, on `qitem-20270101081147-7b58e00e7f68022c` — transition
**4232** at `2027-01-01T09:26:09Z`, recorded by operator-agent@kernel as TJ's own answer in the
operator terminal. A meant: the deck is signed off as compliant **and the five cards flagged at the
batch are fixed before the seal**.

**The five, and where each replacement came from.** Every one is a *selection*, and none is authored
text. **Two things are stated separately below, because the index does not join them:** a sense id is
the id of the **definition's** sense, and an example is the source's own text for the **word**, chosen
for that definition by its **content**. The index keeps no recorded example→sense link — its `examples`
table is keyed by `word` and has no sense column, and for this deck's words the sense rows carry
`examples_json: []` — so reading a sense id as the example's would believe a provenance that is not
stored. For `shadow` and `travel` the definition *and* the example come from the same sense's dump
line; for `bucket`, `ladder` and `curious` the definition is the sense's and the example is the word's,
matched by content.

| word | was | now | where it came from |
|---|---|---|---|
| `shadow` | "A shadow politician is someone who is the counterpart of minister or a ministry." / "He moves like a shadow." | "A shadow is the dark area that is made when something blocks light, and that is shaped like the thing blocking the light." / "I saw your shadow against the wall." | a **different sense**, definition *and* example from it: sense id **8810** (noun), `https://en.wiktionary.org/wiki/shadow`, Simple Wiktionary |
| `travel` | "The act of traveling." / "Astronauts do space travel." | "When you travel, you visit some place; you go on a journey or adventure." / "I traveled to Mexico for a vacation and to visit my cousin." | a **different sense**, definition *and* example from it: sense id **7173** (verb — the part of speech follows the sense), `https://en.wiktionary.org/wiki/travel`, Simple Wiktionary |
| `bucket` | … / "Tom has just kicked the bucket." | … / "Tom brought a bucket of fried chicken to the potluck." | the **definition's sense** is id **1898**; the example is a different source text for the word, matched by content: Tatoeba `12381035`, `CC0-1.0` |
| `ladder` | … / "go up a ladder" | … / "he was halfway down the ladder when he fell" | the **definition's sense** is id **26228**; the example is a different source text for the word, matched by content: Open English WordNet 2026 `00256895-r:0`, `CC-BY-4.0` |
| `curious` | … / "Money is a curious thing." | … / "He encourages others to be curious." | the **definition's sense** is id **23411** (the *asking questions* sense); the example is a different source text for the word, matched by content: Tatoeba `12776190`, `CC0-1.0` |

Each new pair was put back through the whole rule at its new total — `shadow` 156 of 281, `travel` 131,
`bucket` 121, `ladder` 181, `curious` 114 — and each passed every rule. `ladder`'s new example is the
source's own clause, lowercase and without a final full stop, because that is how Open English WordNet
writes its examples; it is quoted as it is rather than punctuated by hand.

The deck was then validated (`validate.py`, exit 0), sealed (`approval_hash.py --write`, twenty-four
cards stamped, twenty-four unique hashes, all verifying), and re-run at G4 under `lint.py --strict`,
which is **silent** — a rule line there would have been a defect.

## What the budget means, and what it does not

**`B = 281` says "this text fits the cell". It does not say "this is 3-5 language".** The budget is a
physical measurement of the 2x3 `large` cell: the rule refuses a pair the cell cannot carry, and that
is all it claims. Whether a word belongs in an eight-year-old's week is a judgement the person makes at
the batch sign-off — which is how the five cards above got replaced rather than kept.

## Printing

The rendered sheet is produced by `render_duplex.py` from this deck: `deck.pdf` and `deck.html` with a
`fit_report.json` whose `pass` is `true`, `max_overflow_px` `0`, colophon clearance `0.2422in` against
the `0.18in` floor, and no card's `split_violations` set. The widest card is `weather` at 109 + 91 =
**200 of 281** characters, a margin of 81.
