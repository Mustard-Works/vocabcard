# The k-2 starter deck

`deck.yaml` holds the twenty k-2 cards this version ships: twenty words, one card each, on a 2x2
sheet at `extra-large`, four cards a page over five weeks — ten pages, one sheet per week. It is a
**starter** deck: an example of what the chain produces at this band, not a vocabulary programme.

## Where the words come from

The twenty words are the `k-2` band of the project's own starter list,
`../../wordlists/vocabcard-example-decks.yaml` — written by this project from the band's register,
not copied from any third-party list. The four references the v0.6.0 handoff names were read at
their licence statements only and none is a source of words; the reads, dates and verdicts are in
`../../wordlists/README.md` beside the list.

Each card's definition and example were chosen by `fetch_word.py` and `disambiguate.py` from the
staged Simple Wiktionary index (kaikki.org Wiktextract, `2026-12-31`) and copied onto the card by the
nine-row mapping. Every card carries the source, the dump date, the URL and the licence for its
definition, and the source, id and licence for its example.

## Licence

The deck — like everything under `examples/**` — is **`CC-BY-SA-4.0`**, and `REUSE.toml` annotates the
directory as such:

```
[[annotations]]
path = ["plugins/vocabcard/skills/vocab-core/examples/**"]
SPDX-FileCopyrightText = "2026 VocabCard contributors"
SPDX-License-Identifier = "CC-BY-SA-4.0"
```

That is not a preference: the definitions and examples are Wiktionary text under CC BY-SA 4.0, and
the deck that carries them inherits its terms. The rendered sheet and the PDF carry the same text and
the same licence.

## The batch sign-off

**2027-01-01.** The batch went to TJ as **text only**: twenty lines of `word — definition — example`
in `qitem-20270101042809-766099e3afa14d06`. That row carried no preview and no provenance field, so
the provenance was **not reachable from the presentation** even though it existed — in this deck at
`c8c2048`, in the hand-off file
`~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.3/handoff.md` under "PROVENANCE, keyed by word", and in
the batch checkpoint row `qitem-20270101042752-b03aff74` (read with `rig queue show --full`; its
stored body is longer than `--json` returns) — and a presentation that names none of them has shown
nothing. TJ answered **option B** — the deck as presented, with `water` and
`hat` re-exampled before the seal — recorded verbatim as *"Option B"* by advisor-lead@kernel against
the same row at `2027-01-01T07:48:48Z` (Slack ts `1798789723.404419`).

**The previews were rendered and never attached.** Twenty per-card previews were written at
`2026-12-31T20:26:21-0800` (`preview-card-1..20.png`, `overflow_px=0` on each) and TJ's answer came
at `2026-12-31T23:48:48-0800` — three and a half hours later — but none was attached to the row or
named in it. They are **not attachable now either**: they were rendered from the deck *before* the two
replacements, so `preview.log` still shows `water`'s old 37-character example — they are not the batch
TJ saw, and showing them as if they were would repeat the same mistake with a different file.
Requirement 5 was amended after this deck shipped to say exactly this, in these words: *"Reachable is
not the same as transcribed, and a presentation that points at nothing has shown nothing."*

**The two replacements**, both a *different* example under the same Simple Wiktionary sense the
card's definition came from — not a punctuated repair, and not a sentence this project wrote:

| word | sense | was | now |
|---|---|---|---|
| `water` | `senses` id 373 (noun) | "The dog drank the water from his dish" — no final full stop | "Can I please have a glass of water?" |
| `hat` | `senses` id 1623 (noun) | "A poke bonnet is an old-fashioned woman's hat that covers the hair and shades the face with a rim." | "Please take off your hat when you enter the church." |

Each new example was put back through the whole rule at the pair's new total before it was written:
`water` 98 + 35 = 133 of 369, `hat` 56 + 51 = 107 of 369, both passing every rule. The nine
provenance fields are unchanged for both cards (`example_source: wiktionary`, `example_id: null`,
`example_license: CC-BY-SA-4.0`, `modified: false`), because another Simple Wiktionary sentence
inherits that source's licence and no text was altered.

The deck was then validated (`validate.py`, exit 0), sealed (`approval_hash.py --write`, twenty
cards stamped, twenty unique hashes, every one verifying), and re-run at G4 under `lint.py --strict`,
which is **silent** — a rule line there would have been a defect.

## What the budget means, and what it does not

**`B = 369` says "this text fits the cell". It does not say "this is k-2 language".** The budget is a
physical measurement of the 2x2 extra-large cell: the rule refuses a pair the cell cannot carry, and
that is all it claims. Whether a word belongs in a five-year-old's week is a judgement the person
makes at the batch sign-off, and it is the reason `hat`'s first example — accurate, and written for an
adult — was replaced.

## Printing

The rendered sheet is produced by `render_duplex.py` from this deck: `deck.pdf` and `deck.html` with a
`fit_report.json` whose `pass` is `true`, `max_overflow_px` `0`, and no card's `split_violations`
set. The widest card is `door` at 152 + 49 = **201 of 369** characters, a margin of 168.
