![VocabCard](media/banner-1920.webp)

<img src="media/icon-128.webp" width="72" alt="VocabCard icon">

# VocabCard

**Printable two-sided vocabulary flashcards — one duplex sheet, one week of study.**

VocabCard is a Claude Code plugin that turns a word list into print-ready, duplex
flashcards: word-only fronts, mirrored definition-and-example backs so they flip on
the long edge, dashed scissor cut lines, and a fit report for every render.

## Grade bands

| Band | Grid per sheet | Words per week |
|---|---|---|
| K-2 | 2x2 | 4 |
| 3-5 | 2x3 | 6 |
| 6-8 | 2x4 | 8 |
| 9-12 | 2x4 | 8 |
| College | 2x5 | 10 |
| GRE | 2x6 | 12 |

Custom word lists are supported too. US Letter is the default paper size; A4 is
available.

## Where the words come from

- **Wiktionary** via pre-parsed [kaikki.org](https://kaikki.org) Wiktextract dumps —
  offline, never a live bulk API call.
- **Open English WordNet** (CC-BY 4.0) and **Tatoeba** CC0 sentences as fallbacks.
- Agent-drafted, age-appropriate examples where the sources are thin, always
  flagged `example_source: agent_draft`.

Wiktionary-derived decks and the PDFs made from them carry CC-BY-SA 4.0 terms; the
software is MIT. See [THIRD_PARTY.md](THIRD_PARTY.md) and
[DATA_ATTRIBUTION.md](DATA_ATTRIBUTION.md) when they land.

## Status

Under active development. **v0.1.0** covers the repository scaffold, REUSE 3.2/3.3
licensing, the YAML deck schema and its validator. The plugin skills, starter decks
and the duplex renderer arrive in the v0.2.0–v1.0.0 roadmap, which lives in the
project's living master plan.

## The deck format

Decks are YAML, validated against a JSON schema, with per-card approval hashes and
provenance metadata. A deck records where every definition and example came from, so
a card can be traced back to its source instead of trusted on faith.

## Building

Python 3.10+ with [uv](https://docs.astral.sh/uv/). Rendering additionally needs
Pillow and Playwright.

```sh
git clone https://github.com/Mustard-Works/vocabcard.git
cd vocabcard
uv sync
```

## Licence

- Code, schemas, templates and documentation: **MIT**.
- Bundled fonts: **SIL OFL 1.1**, each with its licence file.
- Wiktionary-derived decks and rendered PDFs: **CC-BY-SA 4.0**.
- WordNet material: **CC-BY 4.0**. Tatoeba sentences: **CC0**.

Licence obligations are tracked with [REUSE](https://reuse.software/); `reuse lint`
runs over every tracked file.
