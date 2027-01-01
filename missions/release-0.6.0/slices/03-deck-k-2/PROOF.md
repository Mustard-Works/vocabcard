# PROOF - OPR.0.6.0.3 v0.6.0 slice 3 — the k-2 starter deck

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

**Start `e791fb6`**, on `feature/v0.6.0` (slice 02 audited PASS there). This file is written at the
**sign-off boundary**: requirements 1–5 of the slice are this round's scope, and requirement 5 ends
with the owner's batch sign-off, which is the person's act, not a seat's. **Nothing is sealed**, no
C1 artifact is written yet, and the items after the sign-off (seal, G4, the printed sheet's fit
report, the README) are open.

### Requirements 1–4: the deck, built through the chain

`plugins/vocabcard/skills/vocab-core/examples/k-2/deck.yaml` — 20 cards, one per k-2 word of the
locked list, in the list's order, `week = (n-1)//4 + 1` so five weeks of four fill five sheets:

```
 1 w1 apple      noun   pair  75/369  def 10w/1s  ex 6w      11 w3 bird       noun   pair 161/369  def 18w/2s  ex 15w
 2 w1 dog        noun   pair 114/369  def 18w/1s  ex 6w      12 w3 shoe       noun   pair 105/369  def 17w/2s  ex 4w
 3 w1 house      noun   pair 116/369  def 10w/1s  ex 12w     13 w4 hat        noun   pair 154/369  def 13w/1s  ex 19w
 4 w1 water      noun   pair 135/369  def 19w/1s  ex 8w      14 w4 bed        noun   pair  55/369  def  7w/1s  ex 6w
 5 w2 tree       noun   pair  57/369  def  8w/1s  ex 6w      15 w4 door       noun   pair 201/369  def 30w/2s  ex 10w
 6 w2 rabbit     noun   pair  80/369  def  5w/1s  ex 10w     16 w4 star       noun   pair 124/369  def 18w/2s  ex 10w
 7 w2 chair      noun   pair  94/369  def 13w/1s  ex 8w      17 w5 egg        noun   pair 152/369  def 25w/1s  ex 7w
 8 w2 window     noun   pair  81/369  def 13w/1s  ex 5w      18 w5 cake       noun   pair  77/369  def  7w/1s  ex 9w
 9 w3 bread      noun   pair  99/369  def 10w/1s  ex 7w      19 w5 farm       noun   pair 155/369  def 23w/2s  ex 8w
10 w3 milk       noun   pair 131/369  def 18w/2s  ex 7w      20 w5 river      noun   pair  47/369  def  4w/1s  ex 6w
```

Built by `~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.3/build_deck.py`: `fetch_word.py` then
`disambiguate.py --grade-band k-2` per word, the nine-row mapping for every field, `approval_hash`
null on all 20. The rule was applied twice — `lint.split_rule` inside the builder as the text was
assembled, then the shipped linter on the written file:

```
$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/validate.py \
      plugins/vocabcard/skills/vocab-core/examples/k-2/deck.yaml
(no output)
validate rc=0

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/lint.py \
      plugins/vocabcard/skills/vocab-core/examples/k-2/deck.yaml --allow-draft
(no output)
lint --allow-draft rc=0
```

Plain `lint.py` (no `--allow-draft`) prints 20 `cards[i].approval_hash: not approved` errors and
nothing else — the proof that the deck is complete and **unsealed**.

### Requirement 5: the batch, presented

The batch is in the hand-back body (the lead relays what the seat sends) and, verbatim, in
`~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.3/presentation.txt`: 20 lines of
`word — definition — example`, then the nine provenance fields per card keyed by word. Every card
also has a rendered preview of its print cell — twenty PNGs at
`~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.3/render-preview/preview-card-<n>.png`, each
`overflow_px=0` and `split_violations: []` — generated with the shipped renderer's `--preview` path,
the one rendering route that does not require a seal. **The images are kept outside the repository on
purpose**: a rendered card carries Wiktionary text under `CC-BY-SA-4.0`, and `REUSE.toml` would give
a file under `missions/**` the project's MIT licence — the wrong licence on the wrong content. Which
licence the rendered sheets ship under is the owner's decision, queued with the batch; it is not
this slice's to settle, and requirement 10 forbids the `REUSE.toml` edit that would fix it.

**The sheet itself cannot be rendered before the sign-off.** `render_duplex.py` refuses an unsealed
deck at `require_approved` (`card 1 is not approved (approval_hash is null); use --preview 1 to
render it`, exit 1, no output directory), and the slice's requirement 10 forbids changing the
script. So `fit_report.json`, `pass: true` and the printed sheet belong **after** the seal, in the
chain's own order (mission §5.5: lint → sign-off → validate → seal → G4 → render). The widest card is
`door` at **201 of 369** characters, margin **168**; the previews say each card fits its cell with
`overflow_px=0`. This is escalated in the hand-back rather than worked around.

### Outstanding (after the sign-off)

`validate.py` (already 0 above, to be re-run on the sealed text) → `approval_hash.py --write` →
verify 20 non-null hashes; `lint.py --strict` at G4 silent; the printed sheet with
`fit_report.json pass: true`; `examples/k-2/README.md` with the licence line and the sign-off date.

## Artifacts

_None yet._ A C1 artifact is a verdict on a finished slice; this one stops at a gate the person has
not yet passed, so the artifact is written with the seal, the G4 run and the fit report.

## Residue / caveats

- **`water`'s example has no final full stop** ("The dog drank the water from his dish"). It is the
  source's text, transcribed verbatim by the nine-row mapping; correcting it would be a human edit
  with `modified: true`, which is the sign-off's business, not this seat's. Flagged here so the batch
  review sees it before it prints.
- **The batch carries the rule's line, not k-2 language judgement** (requirement 9's sentence will go
  in the deck README): `B = 369` says "this text fits the cell", not "this is a k-2 word".
- **No file outside this slice's touches changed** (requirement 10). `examples/**` is already
  annotated `CC-BY-SA-4.0` in `REUSE.toml` (line 62), so the deck needed no licence edit — confirmed
  with `reuse lint`, not assumed. The rendered previews stay out of the repository for the licence
  reason above.
