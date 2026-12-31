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

Wiktionary-derived decks and the PDFs made from them will carry CC-BY-SA 4.0 terms;
the software is MIT. Data attribution for each lexical source, and the check behind
each statement, is recorded in [DATA_ATTRIBUTION.md](DATA_ATTRIBUTION.md). Third-party
dependency licences will be recorded in `THIRD_PARTY.md`; that file does not exist yet
(it is a v1.0.0 deliverable).

## Status

Early development, nothing published yet. **v0.1.0 is built**: the repository loads
as a Claude Code plugin, the REUSE 3.2/3.3 licensing layer is in place, and
`deck.schema.json` with `validate.py` define and enforce the deck format. The release
is committed locally only; it is not tagged or pushed.

The plugin skills, starter decks and the duplex renderer follow in the v0.2.0–v1.0.0
roadmap in
[docs/handoff/VocabCard_Living_Master_Plan.md](docs/handoff/VocabCard_Living_Master_Plan.md).
Rendering described here is still the specification, not shipped behaviour.

## The deck format

Decks are YAML, validated against
[`deck.schema.json`](plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json),
with per-card approval hashes and provenance metadata. A deck records where every
definition and example came from, so a card can be traced back to its source instead
of trusted on faith.

Validate a deck with:

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/validate.py deck.yaml
```

It exits 0 on a valid deck, and exits 1 printing one `<json-path>: <message>` line per
failure.

## Building

Python 3.10+ with [uv](https://docs.astral.sh/uv/). Dependencies are declared in
`pyproject.toml` and pinned by the committed `uv.lock`; there are no `requirements*.txt`
files. Rendering additionally needs Pillow and Playwright, both pinned.

```sh
git clone https://github.com/Mustard-Works/vocabcard.git
cd vocabcard
uv sync
```

Run the gates through the locked environment:

```sh
uv run pytest tests/test_schema.py
uv run ruff check .
uv run ruff format --check .
```

## Licence

- Code, schemas, templates and documentation: **MIT** (see `LICENSE`).
- OpenRig-derived schema templates under `.agents/schemas/openrig/`: **Apache-2.0**.
- Wiktionary-derived decks and rendered PDFs: **CC-BY-SA 4.0**.
- WordNet material: **CC-BY 4.0**. Tatoeba sentences: **CC0**.
- Bundled fonts (from v1.0.0): **SIL OFL 1.1**, each with its licence file.

`LICENSES/` holds the full text of every licence used. Obligations are tracked with
[REUSE](https://reuse.software/): `REUSE.toml` annotates each path group, and every
tracked file carries both an SPDX licence and a copyright line.
