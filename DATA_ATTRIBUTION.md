# Data attribution

VocabCard derives vocabulary decks from third-party lexical resources. This file states the
attribution each source requires and records the check behind each statement (mission R-14).
No licence is asserted here without a source read on the date given — the one exception is the
kaikki.org extract, where the determination recorded is the repository owner's decision by
provenance, and the section says so in those words rather than claiming a read that did not happen.

**The source dumps are never committed to this repository.** The kaikki / Wiktionary extracts,
the WordNet database files and the Tatoeba sentence exports stay outside version control. Only
decks derived from them are committed, and those decks are `CC-BY-SA-4.0`, never MIT.

## Wiktionary (Wiktionary text)

- **Licence:** CC BY-SA 4.0, dual-licensed with the GFDL.
- **Check:** <https://en.wiktionary.org/wiki/Wiktionary:Copyrights> read on 2026-12-31; the page
  states "Creative Commons Attribution-ShareAlike 4.0 International License" and names the GNU
  Free Documentation License as the second licence.
- **Obligation:** attribute Wiktionary and its contributors to every derived deck, and license
  that deck CC BY-SA 4.0.

## Open English WordNet

- **Licence:** CC BY 4.0, itself derived from Princeton WordNet under the WordNet License.
- **Check:** <https://raw.githubusercontent.com/globalwordnet/english-wordnet/main/LICENSE.md>
  read on 2026-12-31; the file states the resource "is derived from Princeton WordNet under the
  WordNet License and further developed under the Creative Commons Attribution 4.0 International
  License", and requires attribution to both Princeton WordNet and the Open English WordNet
  team.
- **Obligation:** attribute both the Open English WordNet team and Princeton University WordNet,
  and keep the WordNet License terms attached to the underlying data.

## Tatoeba

- **Licence:** CC0 1.0, for the "Sentences (CC0)" export.
- **Check:** <https://tatoeba.org/en/downloads> read on 2026-12-31; the page labels the CC0
  sentence export "CC0 1.0."
- **Obligation:** none beyond courtesy attribution; CC0 waives the copyright interest.

## kaikki.org / Wiktextract

- **Licence:** `CC-BY-SA-4.0`, **by provenance with attribution**. The extract is machine-read
  Wiktionary text, so it carries Wiktionary's licence; the deck obligation is the same.
- **Check:** **no licence statement was read from kaikki.org for this determination.** This is a
  recorded decision, not a source read: the repository owner decided it on queue row
  `qitem-20261231070722-e98b036d505d83f7` (`kaikki-licence: "a"`). The Simple English dump was
  chosen on the same decision.
- **Obligation:** attribute Wiktionary and its contributors on every derived deck, credit
  kaikki.org's extraction, and license the derived deck `CC-BY-SA-4.0` — never MIT.

## Norm tables (considered and not adopted)

- **Dropped:** Brysbaert 2014 (concreteness norms) and SUBTLEX-US (dominance norms) are dropped
  from the VocabCard roadmap and out of the accepted signal set, because their licence could not
  be established.
- **Check:** **no licence statement was read for either source before the drop.** The reason for
  the drop is that the licence could not be established, not that a read found it unsuitable.
- **Remaining signal:** Kuperman 2012 age-of-acquisition (NoRaRe, CC-BY 4.0 by the recorded
  check) is the single optional norm table. It is opt-in, unbuilt, and not read or shipped by
  v0.3.0; no table file is committed. That licence is a recorded determination, not a read
  performed for this file: when the table is built, its licence statement is read first and the
  data second.
- **Decision:** the repository owner's standing decision of 2026-12-31, carried to the resolve
  seat by `orch-lead@vocabcard-hacf`, recorded in `missions/release-0.3.0/SPEC.md` — §1 (owner
  standing decisions, item 2) and §5.6.

## Fonts (bundled)

Both faces are third-party font software under **SIL OFL 1.1**, not project code, and each family
keeps its own licence text beside its binaries. The version of each was read from the binary's own
name table (nameID 5), not from a page.

### Atkinson Hyperlegible — version 1.006

- **Copyright:** Copyright 2020 Braille Institute of America, Inc.
- **Licence:** SIL Open Font License 1.1 (`fonts/atkinson-hyperlegible/OFL.txt`).
- **Check:** the OFL text was read on 2026-12-31 **before** the binaries were fetched; it states
  "SIL Open Font License, Version 1.1", and each binary's name table carries the same statement
  (nameID 13). The fetched files are static instances, not a variable font.
- **Source:** <https://github.com/google/fonts/tree/main/ofl/atkinsonhyperlegible>, fetched
  2026-12-31 from `https://raw.githubusercontent.com/google/fonts/main/ofl/atkinsonhyperlegible/`.
- **Files** (`plugins/vocabcard/skills/vocab-core/fonts/atkinson-hyperlegible/`):

  | File | Bytes | SHA-256 |
  |---|---|---|
  | `AtkinsonHyperlegible-Regular.ttf` | 54,348 | `7fb917c89019896d0b52ee84b7cbb3304c18cb90b19a62f5e32712bd23e97669` |
  | `AtkinsonHyperlegible-Bold.ttf` | 55,256 | `5a3b0c8cc8ca545155150b4512a1fa248298df121c50d6557e651e61fbdab92f` |
  | `AtkinsonHyperlegible-Italic.ttf` | 54,892 | `021beda4d3c6edfc78872e436d74009f9a1bcb294331908fe5747c61d3dcc514` |
  | `AtkinsonHyperlegible-BoldItalic.ttf` | 55,288 | `7a46f1b0ef2f64b61065c1a6b5a11fcb9b019b44062d88ba121a083cc39e86bf` |

- **Used on:** the card front (the headword) and the colophon.

### Source Serif 4 — version 4.004

- **Copyright:** Copyright 2014 The Source Serif 4 Project Authors
  (<https://github.com/adobe-fonts/source-serif>), with Reserved Font Name "Source".
- **Licence:** SIL Open Font License 1.1 (`fonts/source-serif-4/OFL.txt`).
- **Check:** the OFL text was read on 2026-12-31 before the binaries were fetched; it states "SIL
  Open Font License, Version 1.1", and each binary's name table carries the same statement. Both
  files are **variable** fonts: axes `wght 200–900` (default 400) and `opsz 8–60` (default 20).
- **Source:** <https://github.com/google/fonts/tree/main/ofl/sourceserif4>, fetched 2026-12-31 from
  `https://raw.githubusercontent.com/google/fonts/main/ofl/sourceserif4/`.
- **Files** (`plugins/vocabcard/skills/vocab-core/fonts/source-serif-4/`). The upstream names carry
  the axis list in square brackets; they are stored without it so a CSS `url()` needs no escaping:

  | Stored file | Upstream name | Bytes | SHA-256 |
  |---|---|---|---|
  | `SourceSerif4-VF.ttf` | `SourceSerif4[opsz,wght].ttf` | 1,209,508 | `97b2d4da6e3cb494b5a1e66ae176914d852ccabef49e0c02c0df25f3e39aca0b` |
  | `SourceSerif4-Italic-VF.ttf` | `SourceSerif4-Italic[opsz,wght].ttf` | 855,432 | `15fbc7e4679489a501998c3669272637a6646388ef7e4bd77eebb5bf967a1f42` |

- **Used on:** the card back (definition and example sentence).

### What the OFL obliges here

The licence must travel with the font, which is why each family directory holds its `OFL.txt`; both
faces are redistributed **unmodified**, so the Reserved Font Name clause restricts nothing this
project does. `REUSE.toml` annotates each family `OFL-1.1` under its own copyright holder, and
`LICENSES/OFL-1.1.txt` holds the canonical licence body. No font is downloaded at build or render
time; the files are committed.

## What this repository holds

| Material | Where | Licence |
|---|---|---|
| Derived decks built from Wiktionary | committed decks | `CC-BY-SA-4.0` |
| Derived SQLite index (`.cache/index.sqlite`) | never committed (gitignored, derived) | `CC-BY-SA-4.0`, derived from Wiktionary text |
| Source dumps (kaikki, WordNet, Tatoeba) | never committed | not distributed by this repository |
| Bundled typefaces (Atkinson Hyperlegible, Source Serif 4) | `plugins/vocabcard/skills/vocab-core/fonts/` | `OFL-1.1`, each with its own `OFL.txt` |
| The repository's own code, docs and assets | the tree | `MIT`, see `LICENSE` and `REUSE.toml` |
