# Add a grade band

A grade band is a routing decision, not a layout. It decides which edition of the dictionary a word is
looked up in, whether the content floor and the tag exclusions apply, and what the intake offers as
defaults. It does **not** decide the text budget.

## The four places a band appears

1. **`schemas/deck.schema.json`** — the `grade_band` enum. The seven shipped values are `k-2`, `3-5`,
   `6-8`, `9-12`, `college`, `gre` and `custom`.
2. **`disambiguate.py`** — three constants in one block:
   - `BANDS`, the tuple the ranker accepts;
   - `SCHOOL_BANDS`, the bands the content floor and the tag exclusions apply to — currently the four
     school bands;
   - `EXPECTED_EDITION`, mapping each band to the dump edition it should route by, or `None` for a band
     that may accept either.
3. **`data/capacity.json`** — the band's row. This is where the intake's default grid and type scale come
   from, and `custom` has no row, which is why `vocab-new` defaults nothing for it and asks for both.
4. **`vocab-new/SKILL.md`** — the intake's eight questions name the legal values of question 1 and the
   defaulted `print` values. A new band with a capacity row inherits a default here for free; one without
   behaves like `custom`.

There is nothing else. `render_duplex.py` reads the band only to print it in the colophon.

## The decision that matters: is it a school band?

Membership in `SCHOOL_BANDS` is a content decision with two consequences:

- the band applies the 63-word content floor from `data/content_flags.txt`;
- the band excludes the six tags `archaic`, `dialectal`, `obsolete`, `rare`, `slang` and `vulgar`.

A band outside it — `college`, `gre`, `custom` — gets neither. That is the whole of the difference, and it
is a judgment about readers rather than a technical switch, so write down why the band sits where it does.
The floor is a floor and not a content clearance; putting a band inside it does not mean the band has been
reviewed.

## The band does not set the budget

The text budget is keyed by the deck's physical `(print.grid, print.type_scale)` pair, never by
`grade_band`. Two bands on the same layout share one number. This is deliberate — the budget expresses
"this text fits the cell", which is a fact about the sheet — and it means a new band cannot accidentally
inherit a looser or tighter guarantee by name.

What it does inherit is the *default* layout, from its capacity row, and therefore that row's budget.

## Check it

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py \
    --word plant --db .cache/index.sqlite > plant.json
uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py \
    --fetch plant.json --grade-band <new-band>
```

Three things to see in the `vocabcard.rank/v1` document: the edition the candidates came from matches
`EXPECTED_EDITION`; `content.applied` matches your `SCHOOL_BANDS` decision; and a word whose every
candidate is excluded is refused rather than given a fallback. Then confirm the schema accepts the band and
that `lint.py` reports the budget for the layout the band defaults to.

## What it does not do

A new band does not create words, a word list or a deck. The 196 shipped words are the project's own
selection and none of the third-party lists named in the handoff is usable as a source of text — three are
share-alike and Dolch has no readable licence statement. A new band's words have to be selected, and that
selection is a review, not a lookup.
