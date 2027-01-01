# Change the content floor

`data/content_flags.txt` is a 63-line list of words that make a dictionary sense unsuitable for a
school-band deck. It is the smallest, most consequential data file in the project, and the easiest to
mistake for something it is not.

## What the file is

Two tab-separated columns: the word, and the category it was flagged under.

```
anus	sexual
breast	sexual
butt	sexual
```

The shipped list is 52 `sexual` entries and 11 `sexual-violence` entries. Its header records the list id,
`vocabcard.content-flags/v1`, and the matching rule.

## How the match works

`disambiguate.py` tokenises the candidate's **first gloss** — the text the card would actually print — and
a candidate is flagged when one of its tokens **equals** an entry. The match is a whole token and never a
substring, so `class` does not match `ass`, for the same reason `bipolar` does not match `polar` in the tag
rule. Adding a shorter word therefore does not quietly catch longer ones.

The list applies only to the four school bands. `college`, `gre` and `custom` do not read it at all.

## What a change does

A flagged candidate becomes ineligible, and the ranker moves to the next candidate. If every surviving
candidate is flagged, the **word is refused** rather than given a fallback — the refusal names the word and
the reasons, on one line, and no card is written. That is the correct outcome: the list is a floor, so a
word below it has no card rather than a worse card.

The rank document records the list's sha256, every match and its category, and any operator override — so a
card produced under a changed list says which list produced it.

## The override exists and is deliberately narrow

`--allow-flagged <index>` lets an operator admit a specific candidate that the rule flagged. It refuses to
do anything else: it errors for a band outside `SCHOOL_BANDS`, errors on an index the rule did not flag, and
errors on an out-of-range or repeated index. So an override is a recorded decision about one candidate, not
a switch that turns the floor off.

## Two things the list is not

**It is not a content clearance.** A band inside the floor has not been reviewed; the list only catches the
words somebody thought to write down. A gloss that is disturbing in a way no single token reveals passes.

**It is not a reading-level signal.** The floor says "not this word at this band". It says nothing about
whether a clean gloss is appropriate or comprehensible for the reader, and no code claims otherwise —
`scoring.grade_signal` is `"none"` and the rank document says so.

## Check it

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py \
    --word breast --db .cache/index.sqlite > w.json
uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py \
    --fetch w.json --grade-band 6-8
uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py \
    --fetch w.json --grade-band college
uv run pytest tests
```

The first rank run should refuse if every candidate is flagged, or pick a clean one and record the match;
the second should admit what the first refused, because the floor does not apply there. Then confirm the
list's new sha256 appears in the rank document — if it does not, you edited a file the run did not read.

## Record the change

A change to this list changes what every future deck can use, so it belongs in `CHANGELOG.md` with the
category it was added under and why, not in a commit message alone. If an entry is removed, say which cards
that would have refused and what was decided instead — a silently shortened floor is the kind of thing a
later reader has no way to notice.
