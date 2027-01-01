# The six starter word lists

`vocabcard-example-decks.yaml` holds the 196 words the six starter decks are built from —
20 / 24 / 32 / 32 / 40 / 48 across `k-2`, `3-5`, `6-8`, `9-12`, `college` and `gre`. This file
records where they came from, what was read before a word was written, and how the list was
locked.

## Licence reads, recorded before the first word

The four references the v0.6.0 handoff names were read at their **licence statement or landing
page only**. No list file was opened, downloaded or copied, so nothing in this directory carries
third-party list text. Read on **2027-01-01** (UTC).

| Reference | What was read | Verdict |
|---|---|---|
| **Dolch** (Dolch sight words) | `sightwords.com/sight-words/dolch/` — a site-wide copyright notice in the footer naming Sight Words: Teach Your Child to Read (2027), and one permission line, quoted: "You are free to use and download any of our resources on this website." | **Unidentified.** The page states neither public domain nor a licence for the list itself. The "Dolch PD" claim in `docs/handoff/v0.6.0.md` is **unsupported by any licence statement we could read**, and the 1936/1948 books' U.S. renewal status is unconfirmed. Treated as **not usable as a source of text**; no text taken. |
| **NGSL** (New General Service List) | `newgeneralservicelist.com/new-general-service-list/` — "New General Service List by Browne, C., Culligan, B., and Phillips, J. is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License." | **CC BY-SA 4.0** — a **share-alike** licence. Safe to read and cite, but not a source of committed text under this project's licence rule (share-alike text stays out of the repository). No text taken. |
| **NAWL** (New Academic Word List) | the same site and page, which names NAWL only as "Academic English (NAWL 1.2)"; the family footer reads "Word lists released under Creative Commons", and the site home page says "Free under Creative Commons, including commercial use" without naming a variant. | **No NAWL-specific statement found**; the family terms read from the NGSL page are CC BY-SA 4.0. Share-alike and, for NAWL itself, unconfirmed — **not a source of text**. No text taken. |
| **Octanove Vocabulary Profile** | `github.com/openlanguageprofiles/olp-en-cefrj` — the Octanove Vocabulary Profile C1/C2 (v1.0) is released under the "Creative Commons Attribution-ShareAlike 4.0 International License"; the CEFR-J A1–B2 profile beside it carries Tono Laboratory, TUFS's own citation terms and no formal licence. | **CC BY-SA 4.0** — share-alike; the CEFR-J list is separately **not openly licensed**. Neither is a source of text. No text taken. |

**None of the four is on the project's safe list**, so none was used as a source of words, and no
text from any of them is committed. That is a property of the references, not a compromise of the
list: the selection below is the project's own.

If a later version wants to seed from one of these lists, that is a person's decision with the
readings above in front of them — **Dolch needs that decision first**, because its status is
unidentified rather than merely inconvenient.

## How the selection was made

The words are **project-authored**: each band's list was written from that band's register —
concrete nouns and everyday verbs for `k-2`, the common world for `3-5`, school-and-nature
vocabulary for `6-8`, the analytical and civic vocabulary of `9-12`, academic prose for `college`,
and the harder literary and formal register for `gre` — and then put through the chain the project
ships:

1. `fetch_word.py --word <word> --db .cache/index.sqlite` looks the word up;
2. `disambiguate.py --fetch - --grade-band <band>` selects one sense for the band;
3. the selected definition and example are checked with **`lint.py`'s own `split_rule`** at that
   band's measured budget (`BUDGET_CHARS`: 369 / 281 / 309 / 309 / 293 / 278).

A candidate that did not resolve in the index, carried no example, or failed the rule was
**replaced** by the next candidate and the replacement re-run. Nothing was dropped silently: every
replacement is named in the slice's proof.

**The band does not change the gloss.** `disambiguate.py` reports `grade_signal: none` in its rank
document and its `scoring.band_effects` are `edition_warning`, `exclusion_eligibility` and
`content_eligibility` only — the definition a word receives is the same for every band. What the
band scopes is the **budget** the pair is measured against, which is why the list records the
layout and `budget_chars` per band beside the words.

## What the lock means

**A second word has moved, on the 6-8 band.** At `2027-01-01T10:24:22Z` TJ answered two questions in the
operator terminal, recorded verbatim on `qitem-20270101102428-30a7edce3e920715` — *"1. A"* and
*"2. alloy"*. The 6-8 band now carries **`alloy`** in `latitude`'s slot (staged-index sense id **30618**:
"An alloy is made by mixing one metal with another metal or a metalloid."), and the deck at
`../../examples/6-8/deck.yaml` carries the same word.

**Why `latitude` left** — a property of the source, not a preference: the index has **one** sense for it,
id **28464**, whose gloss is ungrammatical (*"Latitude refers to the angular from the equator to the north
or south pole of the earth"*); its `examples_json` is empty; and the word's only example row is the
figurative fragment *"allowed his children considerable latitude in how they spent their money"*. There was
nothing to select.

**The pool, both ways.** `alloy` **leaves** the unused 6-8 candidates (it is a card now); `latitude`
**rejoins** them as an unused candidate — not deleted, and a swap back is another owner decision.
`monsoon` stays out even though its sense 39190 would comply: the ranker selects 39189, whose only example
is the fragment "Count on the monsoon", and overriding the ranker is a behaviour change no slice has made.

**The college band has moved nine words, by the owner's choice, and the deck moved with it.** At
`2027-01-01T10:58Z` TJ answered **`A`**, verbatim, on `qitem-20270101105816-d4a766fc3670df69`: swap the nine
defective college words for the package of replacements, word list and deck in one commit. `underlying` →
`attribute`, `induction` → `deduction`, `threshold` → `reliability`, `contingent` → `theoretical`,
`reciprocal` → `coherence`, `replication` → `methodology`, `caveat` → `assess`, `substantiate` →
`qualitative`, `synthesis` → `analogy`. Each replacement sits in its predecessor's slot in
`vocabcard-example-decks.yaml`, and `../../examples/college/deck.yaml` carries the same nine.

**This was an editorial decision, not a lookup.** The nine words were chosen deliberately and their only
dictionary entries are defective — fragments with no final stop, a circular gloss, a part of speech the
source itself contradicts, or a gloss with no example that illustrates it. Nine words left the band and nine
entered it; the old nine are **not** rejoinable as unused candidates in the ordinary sense, because the
reason they left is what they are, not where they sat. Two pool words were passed over on the evidence:
`correlate` (a noun gloss over a verb example) and `statistical` (a fragment), and `hypothesis` because it is
already a 9-12 card.

**The GRE band has moved seventeen words, by the owner's choice, and the deck moved with it.** At
`2027-01-01T18:08` TJ answered **`A`**, verbatim, on `qitem-20270101180247`: swap the seventeen the dictionary
cannot fix, word list and deck in one commit. `pernicious` → `ominous`, `magnanimous` → `impartial`, `banal` →
`mundane`, `impassive` → `solemn`, `lucid` → `transparent`, `malleable` → `versatile`, `ostentatious` →
`elaborate`, `assiduous` → `meticulous`, `benign` → `tentative`, `complacent` → `stagnant`, `conspicuous` →
`unique`, `depict` → `embody`, `ignominious` → `ruthless`, `fastidious` → `scrutinize`, `fervent` →
`spontaneous`, `laconic` → `subtle`, `ubiquitous` → `inevitable`.

**Why a swap and not a repair:** a variant that would have kept `ignominious` and `fastidious` by adding
punctuation to their source definitions was put to the owner with its reasoning and declined. Every definition
in all six decks therefore stays untouched source text, and the uniform `modified: false` holds across all 196
cards. The seventeen left because their entries offer a fragment where a sentence is needed, or a gloss that is
the source's own broken text.

**One word has since moved, by the owner's choice.** On 2027-01-01T09:51:40Z TJ chose **D** on
`qitem-20270101095147-cef82eaebe028875` — swap `ladder` for another 3-5 pool word, `thunder` ranked
first — recorded verbatim as **"D"** in the operator terminal. The 3-5 band now carries **`thunder`** in
`ladder`'s slot (staged-index sense id **1049**: "Thunder is the sound made by lightning."), and the
deck at `../../examples/3-5/deck.yaml` carries the same word. The reason `ladder` left is a finding, not
a preference: **the index has no complete-sentence example for `ladder` in any sense** — sense 26228's
`examples_json` is empty and every word-keyed row is a lowercase Open English WordNet clause.

**The unused pool, both ways.** `thunder` **leaves** the unused 3-5 candidates (it is a card now) and
`ladder` **rejoins** them as an unused candidate — named here so a later slice sees the exchange rather
than only the arrival. A swap back is an owner decision, not a build one. `curiosity` stays out of any
swap: it repeats the deck's own `curious` and its examples are the wrong register. `blanket` stays out as
a card for the ranker's selected sense, whose definition is three words and fails `definition_min_words`.

The counts are locked and every word passed the chain on 2027-01-01. The same scripts run again at
build time and choose the gloss and example again; the rule gates them then, and a word that has
stopped complying is a build-time replacement, not a licence to shorten a definition by hand.

The three words the handoff names as cross-band overlaps are assigned once:

| word | band |
|---|---|
| `empirical` | `college` |
| `corroborate` | `college` |
| `cogent` | **not in the list, and not replaced.** The staged index does not carry the word at all: `disambiguate.py` exits 1 with "document carries `found: false`", and the measurement behind that is **0 rows in `senses` and 0 in `words`** for `cogent`. It cannot become a complying card, so it is dropped **once**, here and in the slice's proof, rather than silently replaced — choosing a substitute is a selection decision, not a paperwork one. |
