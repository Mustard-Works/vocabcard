# Edit a deck by hand

A deck is a YAML file, and the chain that produced it is finished. Sometimes the fix is one word in one
card, and re-running six skills to make it is the wrong amount of machinery. This page is the safe way
to do that, and the parts you must not touch.

## Know what is generated and what is source

| Path | Kind | Do |
| --- | --- | --- |
| `deck.yaml` | **source** | Edit it. It is the only file in a deck directory you write by hand. |
| `README.md` next to a starter deck | **source** | Edit it. It records the review and the defects that shipped. |
| `deck.pdf`, `deck.html`, `fit_report.json` | generated | Never edit. Re-render them. |
| `approval_hash` inside a card | generated | Never type one. `approval_hash.py` writes it. |
| `.cache/index.sqlite` | generated | Never edit. Rebuild it from the archives. |

If a generated file is under version control, a hand edit to it is invisible until the next render
overwrites it, and a reviewer reading the diff has been told something false. Only the six sample sheets
under `media/examples/` are committed output, and those are replaced by a render, not by an editor.

## The safe edits

These are the fields a hand edit may change, and they are the same fields `vocab-draft` offers:

- `definition` — the card's gloss.
- `example_sentence` — one sentence.
- `part_of_speech`
- `word`
- `provenance.modified` and `provenance.modifications`

Everything else — `n`, `week`, `approval_hash`, the licence and URL fields — has a script that owns it.

### An edit is a claim about provenance, so say so

The whole point of the deck is that every string was quoted from a source. The moment you reword one,
that stops being true, and the card has to say it:

```yaml
provenance:
  modified: true
  modifications: "Shortened the gloss to one sentence for the cell."
```

`lint.py` refuses `modified: true` with an empty `modifications`, and it refuses a provenance string left
blank. Setting `modified: false` after a hand edit is the one edit this page cannot make safe — it turns
a sourced card into an unsourced one that still claims a source.

## The order to re-run things

A wording change can break three gates at once: the schema, the seal and the budget. Run them in this
order and stop at the first failure — it names its own field.

```sh
D=plugins/vocabcard/skills/vocab-core/examples/k-2/deck.yaml

uv run python plugins/vocabcard/skills/vocab-core/scripts/validate.py "$D"
uv run python plugins/vocabcard/skills/vocab-core/scripts/lint.py --allow-draft "$D"
uv run python plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py "$D" --re-approve
uv run python plugins/vocabcard/skills/vocab-core/scripts/lint.py --strict "$D"
uv run python plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py "$D" --out build/
```

- **`validate.py`** is the schema. Exit 1, one `<json-path>: <message>` line per failure.
- **`lint.py --allow-draft`** asks what the schema cannot: provenance filled, licences matching their
  sources, `n` unique, each week filling its sheets, and the text budget. Use `--allow-draft` only while
  a week is still half-filled; a sealed deck should lint clean without it.
- **`approval_hash.py --re-approve`** re-stamps the cards whose text no longer hashes to their seal. Plain
  `--write` leaves an already-approved card alone, which is why an edited card needs `--re-approve`.
  It prints one line per card saying whether each matches.
- **`lint.py --strict`** is the publishable check. It must print **nothing** on a sealed deck; exit 3 is
  "publishable but untidy", and a rule line arriving here is a defect, not the expected path.
- **`render_duplex.py`** is the only proof that the card still fits. Read `fit_report.json`: `pass: true`
  and `max_overflow_px: 0`, or the edit shortened nothing and the card will be clipped at the cut line.

### What the seal actually covers

A canonical SHA-256 over ten fields: the word, part of speech, definition with its dump date, URL and
licence, and the example sentence with its source, id and licence. Normalisation is Unicode NFC and
nothing else — so an NFC-equivalent respelling does not break the seal, and any other edit does.

The seal records **what a person approved, not who wrote it**. It cannot tell a transcription from an
edit, and `vocab-review` says so rather than guessing. That is a known limit, not a bug to route around.

Two things the seal does not do, both measured rather than assumed:

- It does not enforce the text budget. `approval_hash.py --write` will seal a two-word definition and exit
  0. The order — lint, then seal — is a discipline of the chain.
- It does not validate. Sealing through `vocab-draft` requires a `validate.py` run that ran and exited 0,
  but that gate is prose in the skill; the script itself will seal what it is given.

So when you edit by hand, you are the chain. Run the lint before the seal, every time.

## When the budget refuses your edit

The per-card rule is four tests plus one shared maximum in characters on the definition and the example
together:

| Rule | Limit |
| --- | --- |
| `definition_sentences` | at most 2 |
| `definition_floor` | non-empty after `strip()` |
| `definition_min_words` | at least 4 |
| `example_floor` | at least 4 whitespace words |
| `shared_budget` | `len(definition) + len(example_sentence)` at most `B` |

`B` is keyed by the deck's `(print.grid, print.type_scale)`, not by the grade band:
**369 / 281 / 309 / 309 / 293 / 278** for the `2x2/extra-large`, `2x3/large`, `2x4/standard`,
`2x5/compact-medium` and `2x6/compact` pairs. A layout outside those five has no number and the deck
fails `budget_unmeasured`.

The rule **refuses; it never shortens**. There is no code path that truncates a string, empties a field
or moves `type_scale` to make a card fit. The three routes are a shorter gloss of the same sense, a
different word, or a restyle that changes the layout — and the third one changes the budget with it.

## Changing the sheet without touching a word

If the copy is fine and the paper is wrong, that is `vocab-restyle`, not a hand edit: it changes only the
five `print` keys, previews the worst card first, and needs no re-approval because the seal does not cover
the print block.

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py "$D" --out build/ --preview 7
```

`--preview <n>` renders card 7 as a PNG at its print cell. Check that one before committing to a full
render, because the card most likely to overflow is the longest, and the fit report is only written after
a full run.

## If the index is the problem

A definition that is wrong at the source is not a deck bug. Check the sense the card claims:

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py \
    --word apple --db .cache/index.sqlite
```

If the index has a better sense for that word, the fix is a different sense — `disambiguate.py` proposes
one and records why — and not a hand edit that leaves the card claiming a sense it no longer quotes.
