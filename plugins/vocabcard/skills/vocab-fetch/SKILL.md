---
name: vocab-fetch
description: The word-to-card build — one card per resolved word transcribed by the nine-row mapping, with the fetch document's provenance carried onto the card, a bounded placeholder for a word the fallback left exampleless, and two refusal classes each with its own remedy. Its one successor is vocab-draft.
---

# vocab-fetch — words into cards, transcribed by the nine-row mapping

This is step 2 of the chain and gate **G2**: it reads `words.txt` and the deck header, turns each word
into a card the index supplies, writes the deck once at the end, and stops. It authors no card text:
every field on a card is copied from a script's document by the mapping in §3, with `n` and `week`
counted rather than written (§6) and `approval_hash` left to the seal, which no skill runs (§3).

The scripts, their exact exit codes, the paths, the index build and the refusals are in
`../vocab-core/SKILL.md`. This file cites it rather than restating it, and every command below is run
under `python3` with the project's `uv` environment (`uv run python …`).

**Its one successor is `vocab-draft`.** Fetch never validates, lints, seals or renders, and it hands
the deck on in a state that is deliberately not yet printable; §8 says what that costs and why it is
correct.

---

## 1. Refuse to start without the index

Before the first word, look for `.cache/index.sqlite` at the project root. If it is not there, **stop**:
name the path you looked for, `.cache/index.sqlite`, and point at `../vocab-core/SKILL.md` §3, which
says how the index is built and where it goes. The same refusal comes back from the script if you press
on, as one line and exit **1**:

```text
fetch_word.py: .cache/nope.sqlite: no such index file
```

**Never run the indexer.** `index_kaikki.py` is the operator's tool (`../vocab-core/SKILL.md` §3); a
skill that builds an index is a skill that fetches from the network and picks an edition for the user.

## 2. The per-word sequence

Process the words in `words.txt` order, one word at a time, and write nothing until every word is
resolved or dropped (§7). For each word `W` the sequence is exactly two scripts and one card:

1. **Fetch** — `python3 plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py --word W --db
   .cache/index.sqlite` → one `vocabcard.fetch/v1` document on stdout, exit 0 whether or not the word
   was found (`found: false` is an exit-0 answer, §5). The document carries every candidate sense the
   index holds, with `pos`, `definition.*`, `example.*` and `needs_agent_draft`, in document order; it
   ranks nothing.
2. **Rank** — `python3 plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch - --grade-band B`
   → one `vocabcard.rank/v1` document, where `B` is the deck's `grade_band`. Its `selected` is the
   candidate this card is built from; its `excluded[]` carries every candidate that was not.
3. **One card** — transcribed from that one candidate by §3, numbered by §6.

`--fetch -` reads the fetch document from stdin, so **capture it to a per-word file and pass the path**
(`--fetch fetch-W.json`): on a refusal there is no rank document, and the fetch document is the only
artefact that still carries the candidate list §5 has to show the human.

Three things `disambiguate.py` prints on stderr while succeeding — all exit **0**, none a refusal.
They come from separate runs, not one deck's transcript: the `k-2` walk's `apple`, for one, printed
only the tie line. The three shapes, in order:

```text
apple: edition mismatch (expected enwiktionary, got simple-enwiktionary); continuing
apple: top score 10 ties candidates 0, 1
sex: content override allowed candidate 0 (content:sexual)
```

The first is the index's edition differing from the band's expected edition — `6-8` upward expect
`enwiktionary`, `k-2` and `3-5` expect `simple-enwiktionary`; the second is a tie, in which the pick
fell to document order; the third is an override the human chose in §5. A tie means
`selected` is a **proposal**: fetch writes it, and `vocab-draft` shows `selected.tie` and
`selected.margin` at G3 so the human sees the proposal rather than a verdict. The deck carries neither
value (§6).

## 3. The nine-row mapping

Every card field is copied from the fetch candidate, field for field. This table is the only copy rule
in the chain (`../vocab-core/SKILL.md` §5): a second wording would be a second fact, and the card is a
transcription rather than an interpretation.

| Deck field | Fetch candidate field |
|---|---|
| `definition` | `definition.text` |
| `part_of_speech` | `pos` |
| `example_sentence` | `example.text`, or `""` for the placeholder |
| `provenance.definition_source` | `definition.source` |
| `provenance.definition_dump_date` | `definition.dump_date` |
| `provenance.definition_url` | `definition.url` |
| `provenance.definition_license` | `definition.license` |
| `provenance.example_source` | `example.source`, or `agent_draft` for the placeholder |
| `provenance.example_id` | `example.id`, or `null` for the placeholder |
| `provenance.example_license` | `example.license`, or the deck's `source_policy.license` for the placeholder |
| `provenance.modified` / `.modifications` | pinned to `false` / `""` |

`word` is not one of the table's rows because no source field maps to a different name: it is the
candidate's `word_display`, the index's spelling of the headword — the same string the user gave for
every word in a normal list.

`n`, `week` and `approval_hash` are the only fields no candidate supplies; the first two are positional
(§6) and the seal is `approval_hash.py`'s alone, never a skill's.

## 4. The placeholder, for a word the fallback left exampleless

A resolved word whose selected candidate carries `needs_agent_draft: true` has no example from any
source. It becomes a card with the definition and `pos` copied as usual and exactly four values
substituted:

```yaml
example_sentence: ""
example_source: agent_draft
example_id: null
example_license: CC-BY-SA-4.0   # the deck's own source_policy.license
```

**That card is legal only when the deck's `source_policy.allow_agent_draft_examples` is `true`.** When
it is `false`, say so and make the word a **G2 drop** with its reason ("the index has no example for
this word and this deck may not carry an agent-drafted one") — the word is dropped, not given an empty
example.

**The placeholder makes the deck deliberately schema-invalid, and nothing may be printed from it.**
The schema requires `example_sentence` to be at least one character, so the validator refuses the deck
until `vocab-draft` fills that sentence and the human signs it off. This is the ordinary shape of the
chain between fetch and the end of draft's rounds, not a defect: the deck carries no seal, no fit
report and no PDF, and the chain produces none of them from it. Say this plainly when the deck is
written, so a later refusal at review or render is not read as a surprise.

## 5. A refusal is a refusal, and it carries its own artefact

`disambiguate.py` exits **1** when no candidate is eligible, printing **one bare line** to stderr with
no `disambiguate.py: ` prefix — that line is the whole record of the word, and it is quoted verbatim,
never paraphrased. On this path stdout is empty: **there is no rank document, so do not report one.**

Then list the **fetch document's candidates with their indices**, one line each — index, `pos`, the
first gloss, and whether the candidate carries an example. The indices are 0-based positions in the
fetch document's `candidates` array, which are the numbers `--allow-flagged` takes. Branch by class,
which the refusal line itself names:

| Class | The line | Remedy |
|---|---|---|
| **Validity** — no candidate carries a definition | `feet: no candidate carries a definition (form_of 1); this entry is out of scope for a base-form common-word list` | **No override exists.** The word is dropped and named; nothing is retried |
| **Content** — no candidate carries an unflagged definition | `sex: no candidate carries an unflagged definition (content:sexual 2); this entry is out of scope for a school-band deck` | Ask the human **one candidate index** to force; re-run `disambiguate.py --fetch fetch-W.json --grade-band B --allow-flagged <chosen>` |

Only a content refusal has an override, and only one index at a time. **Never tell the human which
candidate is safe**: the flags are the script's, the list is not in the refusal, and a skill that
guesses is a skill that clears content it never read. Present the candidates and let the human choose.
The re-run either succeeds (its stderr adds `<word>: content override allowed candidate <i>
(content:<category>)`, and the card is built from the candidate at that index) or fails, and a failure
goes back to the table above.

**A chosen index that does not fit is misuse, not a refusal** — `disambiguate.py` exits **2** and its
line does carry the prefix:

```text
disambiguate.py: --allow-flagged 2: index out of range
disambiguate.py: --allow-flagged 0: the content rule did not flag it
```

Quote the message, re-ask for one index from the list, and **never retry with a guessed index** — a
forced candidate is a content decision and it belongs to the human. The same exit 2 is returned for an
index named twice and for `--allow-flagged` on a band that does not apply the content list.

**`found: false` is not a refusal.** `fetch_word.py` exits **0** and its document says
`"found": false` with no candidates: the index holds no such word, so there is nothing to rank and no
card can be built. Record the word as **not found**, ask the human to replace it or drop it, and write
no card. Do not pass that document to the ranker — it has no candidates, and `disambiguate.py` answers
with exit 1 and `disambiguate.py: zzzznotaword: document carries found: false`, an input failure rather
than a refusal with a remedy.

## 6. `n` and `week` are positional

Number the cards `1…N` in `words.txt` order, counting only the cards actually written — a dropped word
takes no number — and set each card's week to

```text
week = floor((i - 1) / cards_per_page) + 1
```

where `i` is the card's own number and `cards_per_page` is the deck header's, so one week's cards fill
one sheet. For a three-word `k-2` deck at `cards_per_page: 4`:

| card | `i` | `floor((i-1)/4)` | `week` |
|---|---|---|---|
| apple | 1 | 0 | 1 |
| river | 2 | 0 | 1 |
| beaver | 3 | 0 | 1 |

**Both are positional, so a later removal renumbers the deck.** Dropping the second card of a deck
moves every card after it down one, and the seal does not notice: it covers the ten text and provenance
fields, not `n` or `week` (`../vocab-core/SKILL.md` §5). Say so when a word is dropped, because the
renumbering is real and silent.

## 7. What it writes

`deck.yaml` **once**, at the end, after the human has resolved or dropped every blocked word: the
header `vocab-new` wrote, unchanged, and `cards:` filled. Nothing else in the project changes — no
`words.txt` edit, no second file, no script run that §2 does not name.

For the proof's `k-2` walk — three words (`apple`, `river`, `beaver`), the intake's defaults accepted and
the agent-draft permission answered `yes` — the sequence writes this deck, with card 3 the placeholder:

```yaml
grade_band: k-2
title: "River and Forest Words"
description: ""
print:
  page_size: letter
  grid: 2x2
  cards_per_page: 4
  type_scale: extra-large
  theme: color
source_policy:
  primary_wordlist: user-supplied
  license: CC-BY-SA-4.0
  dictionary_source: Wiktionary (kaikki.org Wiktextract)
  allow_agent_draft_examples: true
cards:
  - n: 1
    week: 1
    word: apple
    part_of_speech: noun
    definition: An apple is a sweet, red, yellow or green fruit.
    example_sentence: I gave my teacher an apple.
    approval_hash: null
    provenance:
      definition_source: kaikki.org Wiktextract (simple-enwiktionary)
      definition_dump_date: "2026-12-31"
      definition_url: https://en.wiktionary.org/wiki/apple
      definition_license: CC-BY-SA-4.0
      example_source: wiktionary
      example_id: null
      example_license: CC-BY-SA-4.0
      modified: false
      modifications: ""
  - n: 2
    week: 1
    word: river
    part_of_speech: noun
    definition: A channel of water.
    example_sentence: We go swimming in the river.
    approval_hash: null
    provenance:
      definition_source: kaikki.org Wiktextract (simple-enwiktionary)
      definition_dump_date: "2026-12-31"
      definition_url: https://en.wiktionary.org/wiki/river
      definition_license: CC-BY-SA-4.0
      example_source: wiktionary
      example_id: null
      example_license: CC-BY-SA-4.0
      modified: false
      modifications: ""
  - n: 3
    week: 1
    word: beaver
    part_of_speech: noun
    definition: A beaver is an animal that lives near water and has a wide flat tail and webbed feet.
    example_sentence: ""
    approval_hash: null
    provenance:
      definition_source: kaikki.org Wiktextract (simple-enwiktionary)
      definition_dump_date: "2026-12-31"
      definition_url: https://en.wiktionary.org/wiki/beaver
      definition_license: CC-BY-SA-4.0
      example_source: agent_draft
      example_id: null
      example_license: CC-BY-SA-4.0
      modified: false
      modifications: ""
```

Every value on the three cards is read out of that word's fetch candidate by §3, and the two examples
`wiktionary` sourced are the dump's own sentences — fetch wrote no sentence. `beaver`'s selected
candidate is the only one of the three with `needs_agent_draft: true`, and its second candidate
("A beaver is…" / "A vagina.") was excluded by the content floor before ranking, which is why the
candidate the deck copies is the animal.

## 8. The deck is not admissible yet, and each verifier stops for its own reason

The written deck is **deliberately not yet printable**, and every verifier that touches it stops for a
reason of its own. Only the validator stops for the placeholder itself. Say which, and never merge
them into one.

- **`validate.py` refuses it for the placeholder.** Exit **1**, one line naming the field, and nothing
  else — every other value on the deck, the nine provenance fields included, validates:

  ```text
  cards[2].example_sentence: '' should be non-empty
  ```

- **`lint.py` never sees this deck in the chain.** It runs *after* the validator and does not repeat it,
  so it only reads a deck the validator has already let through (`../vocab-core/scripts/lint.py:21`,
  the script's own docstring). Run by hand on this deck it exits 1 for the absent seal and only
  *warns* about the agent-draft example; it does not mention the empty `example_sentence` at all. It is
  not a second gate on the placeholder, and fetch does not run it.
- **`render_duplex.py` refuses it at the card, before it ever reaches the seal.** Exit **1**, from
  `require_cards`:

  ```text
  render_duplex.py: card 3 has an empty example_sentence
  ```

  A deck whose text is complete but which carries no seal is refused one check later, at
  `require_approved`, with `render_duplex.py: card N is not approved (approval_hash is null); use
  --preview N to render it`. Both are the same exit 1 from the same script; the line says which.

**Fetch runs none of the three.** The refusals above were observed by running them outside this skill,
and `vocab-draft` is the step that runs the validator and is refused or permitted the seal by it.
**The seal itself does not check the schema** — `approval_hash.py` would stamp this deck and exit 0
(`../vocab-core/SKILL.md` §7) — so the placeholder is kept off paper by the chain's gate, which is
prose, and by nothing in the script. That gap is owed and named, not hidden; it is not a route around
the validator, and no skill seals a deck the validator refuses.

## 9. Handoff

Write the deck once, report every word that did not become a card with its class and the script's own
line, and hand to **`vocab-draft`**, this skill's only successor. In the report, name:

- each **dropped** word: the refusal class (validity or content), the script's line verbatim, and the
  candidate indices that were offered and what the human decided;
- each **not found** word, and what the human did with it;
- each **placeholder** card by `n`, its word, and that its example is still empty and agent-draft
  pending;
- the deck path, the `n`/`week` assignment, and that the deck is not admissible until draft's rounds
  fill the example and the validator exits 0.

## 10. What this skill never does

- **Never authors card text.** Definition, `pos`, example and the nine provenance fields are copied by
  §3; a field that is not in the mapping is not written by this skill.
- **Never writes a placeholder when `allow_agent_draft_examples` is `false`** — such a word is a G2 drop.
- **Never decides which candidate is flagged, or offers an override on a validity refusal.** The flags
  are `disambiguate.py`'s and a validity refusal has none.
- **Never retries a misuse with a guessed index**, and never classifies the flags itself.
- **Never writes a definition or example from scratch**, and never runs `validate.py`, `lint.py`,
  `approval_hash.py` or `index_kaikki.py`.
- **Never reports the rank document on a refusal path**, because it does not exist there.
- **Never asks for a definition or example length, and never discards a word for the length of its
  gloss.** The budget is `lint.py`'s and it is already assigned (`../vocab-core/SKILL.md` §7); a gloss
  the rule refuses is a fact to report, not a reason to drop the word here.
- **Never claims the deck is printable.** Between this skill and the end of draft's rounds it is not,
  and §8 says which verifier refuses it and why.
