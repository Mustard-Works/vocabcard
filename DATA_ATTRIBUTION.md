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

## What this repository holds

| Material | Where | Licence |
|---|---|---|
| Derived decks built from Wiktionary | committed decks | `CC-BY-SA-4.0` |
| Derived SQLite index (`.cache/index.sqlite`) | never committed (gitignored, derived) | `CC-BY-SA-4.0`, derived from Wiktionary text |
| Source dumps (kaikki, WordNet, Tatoeba) | never committed | not distributed by this repository |
| The repository's own code, docs and assets | the tree | `MIT`, see `LICENSE` and `REUSE.toml` |
