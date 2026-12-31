# PROOF - OPR.0.3.0.2 v0.3.0 deck linter — provenance, licence, id pairing, hash and per-week page arithmetic

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

Re-executed on 2026-12-31 against the amended proof item 4 (replan R-30) from Start
`b933b9c7dd768c484221fa60da0667b758d3c41a`. No product file changed in this round: the build from
`381ab76..910092c` was conformant, and the audit failed only on item 4, whose wording no
schema-valid deck could satisfy. Every item below was run again in this round, so the transcripts
are this round's, not the audited range's.

| Proof item | Evidence |
|---|---|
| 1. The oracle exits 0 with every case named | Job `v030-exec-02-pytest-lint`: `uv run pytest tests/test_lint.py`, 20 passed, exit 0. |
| 2. `--write` then lint round trip | Item 2 transcript below: both commands exit 0, lint silent. |
| 3. One digest and one loader | Item 3 transcript: both `__code__` identities print `True`, exit 0. |
| 4. Zero false positives, two clauses | Clause A and clause B below: commands, decks, stdout, stderr and exit codes. |
| 5. One character edited breaks the seal | Item 5 transcript: exit 1, `cards[0].approval_hash: does not match the card text (hash_mismatch)`. |
| 6. Duplicate key and over-cap decks | Item 6 transcript: both exit 1 with validate's one line and no traceback. |
| 7. Per-week page arithmetic and exit codes | Item 7 transcript: two warnings, `--strict` exit 3, an error still exit 1. |

The oracle and the full suite, through this host's heavy-job runner. Items 2 to 7 ran directly
under `uv run` from the project root, with each stream and exit code recorded (that log is pasted
below).

```console
$ hacf-host.py job run --job v030-exec-02-pytest-lint --ram-mb 2048 -- uv run pytest tests/test_lint.py
tests/test_lint.py ....................                                  [100%]
20 passed in 1.67s
job exit: 0

$ hacf-host.py job run --job v030-exec-02-full-pytest --ram-mb 2048 --wait-s 1800 -- uv run pytest
157 passed, 1 skipped in 7.45s
job exit: 0
```

### Item 2 — cross-module round trip

A four-card week, led by the comment `# Deck under review.`, sealed with `approval_hash.py
--write` and then linted. The linter is silent because the deck is approved and its week is full.

```console
=== Item 2: cross-module round trip (approval_hash.py --write, then lint.py) ===
$ uv run python /Users/graypouponmustard/PROJECTS/VocabCard/plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/item2-roundtrip.yaml --write
--- stdout ---
card 1: bb29f65048cd30df42b5ae9de61c29ccab9bfd31e0d9b0d270606cb2982f7047 null
card 2: 4a82edf424379524dee9500ccc7fd4a5063105800cceef545511737c1b78f072 null
card 3: cb954a7e4c762b119c6e8678ed4749bfe739853b9971de4731e5f7665d2c459f null
card 4: b681298307fa9bec7fb27a1b6c016e4ed84a129e42459942e684487ff883d192 null
--- stderr ---
card 1: stamped bb29f65048cd30df42b5ae9de61c29ccab9bfd31e0d9b0d270606cb2982f7047
card 2: stamped 4a82edf424379524dee9500ccc7fd4a5063105800cceef545511737c1b78f072
card 3: stamped cb954a7e4c762b119c6e8678ed4749bfe739853b9971de4731e5f7665d2c459f
card 4: stamped b681298307fa9bec7fb27a1b6c016e4ed84a129e42459942e684487ff883d192
--- exit 0 ---

$ uv run python /Users/graypouponmustard/PROJECTS/VocabCard/plugins/vocabcard/skills/vocab-core/scripts/lint.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/item2-roundtrip.yaml
--- stdout ---
--- stderr ---
--- exit 0 ---
```

### Item 3 — one implementation each

The linter's `digest` and `load_deck` are the seal's and the validator's own code objects,
reached the way the linter reaches them, so a copy would fail both identities.

```console
=== Item 3: one digest, one loader (__code__ identity) ===
$ uv run python /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/item3-identity.py
--- stdout ---
lint.digest.__code__ is approval_hash.digest.__code__: True
lint.load_deck.__code__ is validate.load_deck.__code__: True
--- stderr ---
--- exit 0 ---
```

### Item 4 — the amended item, both clauses

Clause A and clause B were run through the host's heavy-job runner, each as job
`v030-exec-02-clause-a` and `v030-exec-02-clause-b`, with the streams captured separately by
`run-clause.sh` (pasted after clause B) so that "stdout empty" is a measurement and not an
inspection of a terminal.

**A — a short week reports only its true warning.** Two cards from `fetch_word.py --db
.cache/index.sqlite --word plant` (candidates 0 and 1, both nouns), week 1, `--allow-draft`.

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/validate.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/deck-a.yaml
stdout: empty (0 bytes)
stderr: empty (0 bytes)
exit: 0

$ uv run python plugins/vocabcard/skills/vocab-core/scripts/lint.py --allow-draft /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/deck-a.yaml
stdout: empty (0 bytes)
stderr: 79 bytes, one line:
warning: week 1: 2 cards leave 2 empty slot(s) at cards_per_page=4 (page_fill)
exit: 0
```

deck-a.yaml:

```yaml
grade_band: "k-2"
title: "Proof A - short week"
description: "Proof deck assembled from fetch_word.py output on .cache/index.sqlite."
print:
  page_size: "letter"
  grid: "2x2"
  cards_per_page: 4
  type_scale: "standard"
  theme: "mono"
source_policy:
  primary_wordlist: "proof"
  license: "CC-BY-SA-4.0"
  dictionary_source: "kaikki.org Wiktextract (simple-enwiktionary)"
  allow_agent_draft_examples: false
cards:
  - n: 1
    week: 1
    word: "plant"
    part_of_speech: "noun"
    definition: "A plant is something that lives and grows in one place. Plants usually have green leaves and roots. Flowers and trees are plants. Plants and animals are the main kinds of life."
    example_sentence: "The whole dandelion plant is edible."
    approval_hash: null
    provenance:
      definition_source: "kaikki.org Wiktextract (simple-enwiktionary)"
      definition_dump_date: "2026-12-31"
      definition_url: "https://en.wiktionary.org/wiki/plant"
      definition_license: "CC-BY-SA-4.0"
      example_source: "tatoeba-cc0"
      example_id: "11761154"
      example_license: "CC0-1.0"
      modified: false
      modifications: ""
  - n: 2
    week: 1
    word: "plant"
    part_of_speech: "noun"
    definition: "A plant is a factory."
    example_sentence: "When should we plant the pepper seeds?"
    approval_hash: null
    provenance:
      definition_source: "kaikki.org Wiktextract (simple-enwiktionary)"
      definition_dump_date: "2026-12-31"
      definition_url: "https://en.wiktionary.org/wiki/plant"
      definition_license: "CC-BY-SA-4.0"
      example_source: "tatoeba-cc0"
      example_id: "12154392"
      example_license: "CC0-1.0"
      modified: false
      modifications: ""
```

**B — a full week is silent.** The same two cards, the verb candidate (index 2) of the same
`plant` fetch, and the first candidate of a second fetched word (`water`), all in week 1.

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/validate.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/deck-b.yaml
stdout: empty (0 bytes)
stderr: empty (0 bytes)
exit: 0

$ uv run python plugins/vocabcard/skills/vocab-core/scripts/lint.py --allow-draft /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/deck-b.yaml
stdout: empty (0 bytes)
stderr: empty (0 bytes)
exit: 0
```

deck-b.yaml:

```yaml
grade_band: "k-2"
title: "Proof B - full week"
description: "Proof deck assembled from fetch_word.py output on .cache/index.sqlite."
print:
  page_size: "letter"
  grid: "2x2"
  cards_per_page: 4
  type_scale: "standard"
  theme: "mono"
source_policy:
  primary_wordlist: "proof"
  license: "CC-BY-SA-4.0"
  dictionary_source: "kaikki.org Wiktextract (simple-enwiktionary)"
  allow_agent_draft_examples: false
cards:
  - n: 1
    week: 1
    word: "plant"
    part_of_speech: "noun"
    definition: "A plant is something that lives and grows in one place. Plants usually have green leaves and roots. Flowers and trees are plants. Plants and animals are the main kinds of life."
    example_sentence: "The whole dandelion plant is edible."
    approval_hash: null
    provenance:
      definition_source: "kaikki.org Wiktextract (simple-enwiktionary)"
      definition_dump_date: "2026-12-31"
      definition_url: "https://en.wiktionary.org/wiki/plant"
      definition_license: "CC-BY-SA-4.0"
      example_source: "tatoeba-cc0"
      example_id: "11761154"
      example_license: "CC0-1.0"
      modified: false
      modifications: ""
  - n: 2
    week: 1
    word: "plant"
    part_of_speech: "noun"
    definition: "A plant is a factory."
    example_sentence: "When should we plant the pepper seeds?"
    approval_hash: null
    provenance:
      definition_source: "kaikki.org Wiktextract (simple-enwiktionary)"
      definition_dump_date: "2026-12-31"
      definition_url: "https://en.wiktionary.org/wiki/plant"
      definition_license: "CC-BY-SA-4.0"
      example_source: "tatoeba-cc0"
      example_id: "12154392"
      example_license: "CC0-1.0"
      modified: false
      modifications: ""
  - n: 3
    week: 1
    word: "plant"
    part_of_speech: "verb"
    definition: "To put a seed or plant in soil for it to grow."
    example_sentence: "I planted some flowers last week and I hope they will grow and blossom."
    approval_hash: null
    provenance:
      definition_source: "kaikki.org Wiktextract (simple-enwiktionary)"
      definition_dump_date: "2026-12-31"
      definition_url: "https://en.wiktionary.org/wiki/plant"
      definition_license: "CC-BY-SA-4.0"
      example_source: "wiktionary"
      example_id: null
      example_license: "CC-BY-SA-4.0"
      modified: false
      modifications: ""
  - n: 4
    week: 1
    word: "water"
    part_of_speech: "noun"
    definition: "Water is a clear liquid of the chemical compound H₂O that all living things need in order to live."
    example_sentence: "The dog drank the water from his dish"
    approval_hash: null
    provenance:
      definition_source: "kaikki.org Wiktextract (simple-enwiktionary)"
      definition_dump_date: "2026-12-31"
      definition_url: "https://en.wiktionary.org/wiki/water"
      definition_license: "CC-BY-SA-4.0"
      example_source: "wiktionary"
      example_id: null
      example_license: "CC-BY-SA-4.0"
      modified: false
      modifications: ""
```

The capture script, so the four streams and two exit codes above can be reproduced:

```sh
#!/bin/sh
# Run one proof clause exactly as the amended item 4 words it, capturing each stream.
# usage: run-clause.sh <deck.yaml> <output-prefix>
set -u
root=/Users/graypouponmustard/PROJECTS/VocabCard
deck=$1
prefix=$2
cd "$root" || exit 99
uv run python plugins/vocabcard/skills/vocab-core/scripts/validate.py "$deck" \
  >"$prefix.validate.out" 2>"$prefix.validate.err"
echo $? >"$prefix.validate.rc"
uv run python plugins/vocabcard/skills/vocab-core/scripts/lint.py --allow-draft "$deck" \
  >"$prefix.lint.out" 2>"$prefix.lint.err"
echo $? >"$prefix.lint.rc"
```

The decks are assembled from the fetch documents by `assemble.py` in the same directory, which
copies each candidate's definition text, example text and nine provenance values verbatim.

### Item 5 — one character edited in an approved definition

One `v` became a `u` in card 1's definition of the sealed deck above.

```console
=== Item 5: one character edited in an approved definition ===
$ uv run python /Users/graypouponmustard/PROJECTS/VocabCard/plugins/vocabcard/skills/vocab-core/scripts/lint.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/item5-mismatch.yaml
--- stdout ---
--- stderr ---
cards[0].approval_hash: does not match the card text (hash_mismatch)
--- exit 1 ---
```

### Item 6 — a duplicate YAML key and a deck over the 1 MiB cap

```console
=== Item 6: a duplicate YAML key and a deck over the 1 MiB cap ===
$ uv run python /Users/graypouponmustard/PROJECTS/VocabCard/plugins/vocabcard/skills/vocab-core/scripts/validate.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/item6-duplicate-key.yaml
--- stdout ---
--- stderr ---
(document): found duplicate key "title" with value "duplicate top-level key" (original value: "Proof items 2-7")
--- exit 1 ---

(item6-over-cap.yaml is 1051616 bytes)
$ uv run python /Users/graypouponmustard/PROJECTS/VocabCard/plugins/vocabcard/skills/vocab-core/scripts/validate.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/item6-over-cap.yaml
--- stdout ---
--- stderr ---
(document): deck /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/item6-over-cap.yaml is 1051616 bytes, over the 1048576-byte limit
--- exit 1 ---
```

### Item 7 — per-week page arithmetic, `--strict` and a real error

Ten cards, five in week 1 and five in week 2, at `cards_per_page: 4`; the last run blanks one
`definition_source` to show an error still exits 1.

```console
=== Item 7: per-week page arithmetic, --strict and a real error ===
$ uv run python /Users/graypouponmustard/PROJECTS/VocabCard/plugins/vocabcard/skills/vocab-core/scripts/lint.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/item7-per-week.yaml --allow-draft
--- stdout ---
--- stderr ---
warning: week 1: 5 cards leave 3 empty slot(s) at cards_per_page=4 (page_fill)
warning: week 2: 5 cards leave 3 empty slot(s) at cards_per_page=4 (page_fill)
--- exit 0 ---

$ uv run python /Users/graypouponmustard/PROJECTS/VocabCard/plugins/vocabcard/skills/vocab-core/scripts/lint.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/item7-per-week.yaml --allow-draft --strict
--- stdout ---
--- stderr ---
warning: week 1: 5 cards leave 3 empty slot(s) at cards_per_page=4 (page_fill)
warning: week 2: 5 cards leave 3 empty slot(s) at cards_per_page=4 (page_fill)
--- exit 3 ---

$ uv run python /Users/graypouponmustard/PROJECTS/VocabCard/plugins/vocabcard/skills/vocab-core/scripts/lint.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/item7-with-error.yaml --allow-draft --strict
--- stdout ---
--- stderr ---
cards[0].provenance.definition_source: empty (provenance_incomplete)
warning: week 1: 5 cards leave 3 empty slot(s) at cards_per_page=4 (page_fill)
warning: week 2: 5 cards leave 3 empty slot(s) at cards_per_page=4 (page_fill)
--- exit 1 ---
```

## Artifacts

None. The C1 artifacts under `proof/` are written by `/hyper-audit` with `hyper_spec.py proof`;
this file carries the builder's transcripts, which are not C1 artifacts.
- proof/02-qa.md - qa PASS: Amended item 4 holds on both clauses (short week: rc 0, stdout empty, exactly the one page_fill line; full week: rc 0, both streams empty), lint.digest/load_deck are the owners own code objects, and a sealed deck is silent while one edited character in nine of the ten sealed fields exits 1 hash_mismatch.

## Residue / caveats

- The evidence files — both decks, the stamped and edited decks of items 2 and 5, the malformed
  decks of item 6, the ten-card deck of item 7, the capture and assembly scripts and the raw logs
  — live at `~/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.2/`, outside the repository. The deck text
  is pasted here so the audit does not need them, and they are reproducible from
  `.cache/index.sqlite` with `assemble.py`.
- `.cache/index.sqlite` is the local 83 MB index; the fetch output is not committed. The
  transcripts name the words and candidates, so a rebuild from the same dump is possible but not
  byte-identical.
- Items 1, 2, 3, 5, 6 and 7 were re-run this round although no product file changed, because the
  previous build left this file at its template. They reproduced the audited behaviour exactly.
