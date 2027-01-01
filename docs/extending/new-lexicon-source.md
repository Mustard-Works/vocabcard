# Add a lexicon source

Three sources can supply an example sentence: the kaikki.org dump itself, Tatoeba's CC0 export, and the
Open English WordNet 2026 export. A fourth is a reader plus a licence record plus a place in the fallback
order — and the licence comes first, because a source whose licence cannot be written down is refused
rather than filled in.

## Licence first, code second

`DATA_ATTRIBUTION.md` is the record of what this project believes about each source, statement by
statement, with the check behind each one. Nothing enters the index without a row there, and the download
table's `license` field copies that document:

```python
"tatoeba": {
    "url": "https://downloads.tatoeba.org/exports/sentences_CC0.tar.bz2",
    "read_from": "https://tatoeba.org/en/downloads",
    "read_date": "2026-12-31",
    "license": TATOEBA_LICENSE,
    "filename": "sentences_CC0.tar.bz2",
    "max_bytes": 64 * MIB,
},
```

Five of those keys are load-bearing. `read_from` and `read_date` are the URL you actually read the licence
on and when — a wrong URL is a dated record, not a coincidence. `license: None` is refused. `max_bytes`
bounds the stream. And `filename` must match what the server sends, because the index records the archive
it was built from.

## The four changes

1. **`DATA_ATTRIBUTION.md`** — the source, its licence, its attribution string and how you verified it.
2. **`index_kaikki.py`** — a licence constant, a `DOWNLOAD_SOURCES` entry, and a reader. The two shipped
   readers are the pattern: the Tatoeba export is a `.tar.bz2` whose fourth `date-added` column is
   discarded and whose only `eng` lines are kept; the OEWN export is a `.zip` whose documents are
   classified **by content**, not by filename, and whose synset maps, lemma entry maps and frame table are
   counted and reported. Add `<name>` and `<name>-version` arguments to the same pattern, and require the
   version label, so no basename or file mtime can enter the index.
3. **`schemas/deck.schema.json`** — a new value in `provenance.example_source`, beside `wiktionary`,
   `tatoeba-cc0`, `oewn-2026` and `agent_draft`. A card from the new source is only valid once this exists.
4. **`fetch_word.py`** — a place in the fallback order, and a reason in the document for choosing it.

## The association rule is not yours to change

A sentence is associated with a word by **exact casefolded token**, with no stemming. That is why
`fetch_word.py` can say a card's example came from a specific row rather than from a fuzzy match, and why
a word with no sentence in any source is marked `needs_agent_draft` instead of given a plausible one. A
new reader that lemmatises or fuzzy-matches breaks the provenance story the whole deck format exists to
tell. If the new source needs a mapping, record the mapping, do not approximate it.

## What the index keeps

Each input gets a row in `sources`: its path, sha256, byte length, licence, attribution, the version label
and the resolved build parameters. That is what makes a mislabelled archive auditable after the fact, and
what makes a rebuild from the same archives reproduce the index byte for byte. A new source that skips its
`sources` row is invisible to every proof the project has.

Note the named gap: **pinning an upstream digest is a v1.0.0 gap.** The table records the URL and the
digest of what was actually downloaded, so a source that changes upstream is detectable afterwards but not
preventable beforehand.

## Check it

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py --download <name>
uv run python plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py \
    --input .cache/downloads/simple-extract.jsonl.gz --edition simple \
    --dump-date 2026-12-31 --out .cache/index.sqlite \
    --<name> .cache/downloads/<archive> --<name>-version <label>
uv run pytest tests
```

Then confirm three things: the `sources` row for the new archive carries the licence you wrote down; a word
that has a sentence only in the new source now gets one, with that source named on the card; and a rebuild
from the same archives is byte-identical. If the rebuild differs, the reader is ordering or normalising
something it should not.

## What it does not do

A new source of examples does not change the definitions, the ranker, the budget or the sheet. Definitions
come from the dump's glosses, and no supplement supplies one — a source that tried to would be a change to
what a card *is*, not an addition to it.
