# PROOF - OPR.0.6.0.2 v0.6.0 slice 2 — the starter inputs: the 196-word list, the licence record, and the six skill edits

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

**Start `f21f638`** on `feature/v0.6.0`, the commit at which slice 01 was audited PASS. The evidence
is `proof/02-qa.md`: one section per proof-contract item, every command with the exit code observed
from the process, the heavy runs through the host runner.

Two things to read first. **The list exists and is gated**: 196 words in six bands, every one
resolved through `fetch_word.py` and `disambiguate.py` and then put to `lint.py`'s own `split_rule`
at its band's budget — 252 candidates tried, 196 kept, 56 replaced, and five of those replacements
made by the rule itself on real index text. **And no third-party list is a source of any of it**:
the four references the handoff names were read at their licence statements only, three carry a
share-alike licence and one (Dolch) carries no usable statement at all, so the selection is
project-authored and no list text is committed.

| Proof contract item | Where it is answered |
|---|---|
| The licence table — reference, what was read, date, verdict — and the sentence saying no third-party text was copied | `proof/02-qa.md` §2, `wordlists/README.md` |
| `wordlists/vocabcard-example-decks.yaml` with 196 words in six bands; a count pasted from the file | §3: `{k-2: 20, 3-5: 24, 6-8: 32, 9-12: 32, college: 40, gre: 48} total 196`, 196 unique |
| The per-band resolution run: 20/24/32/32/40/48 passing words, pasted, after the replacements | §4: the candidate/kept table, the failure causes, and the five rule refusals named |
| A grep over the skills for **all three** wordings — "unassigned", "no length rule", "no length budget" — returning nothing the rule contradicts | §5: the grep and its empty output, plus the same over the other phrasings |
| The ten quoted edits, before and after, with file and line | §5's table: ten rows, `f21f638` line → working-tree line, including `vocab-restyle:201` |
| The starter-deck batch sign-off paragraph, quoted, and the human-edit licence reading beside it | §5, both quoted from `vocab-draft` §1 and §3 |
| `reuse lint` output showing the `wordlists/**` block and no finding | §6: 551/551/551, read last over the shipped tree; both missing lists empty, both new files `CC-BY-SA-4.0`, only the two allow-listed unused licences |
| The `starter_decks` node creation command and its ledger output | §9 |

The rule is not restated in any skill as a gate: the six files cite `lint.py` and the numbers it
holds, and each says where the failure routes. The order that makes it a gate — lint before the
sign-off, seal after the validator's exit 0, `--strict` at G4 — is written in `vocab-draft` §1, the
successor sentence, and `vocab-review` §5.1.

## Artifacts

- proof/02-qa.md - qa PASS: 196 words in six bands of register, 252 candidates resolved through fetch_word.py and disambiguate.py and gated by lint.split_rule, 196 kept with every replacement named; four licences read and recorded, none usable as a source, no third-party text committed; ten skill sentences replaced and the grep for the retired ones is empty.
- proof/02-qa-r2.md - qa PASS: Correction round: the run is 252 candidates / 196 kept / 56 replaced and the REUSE reading is 551/551/551, read last over the shipped tree; the tenth skill edit (vocab-restyle:201) is in and the three-wording grep is empty.
- proof/03-qa.md - qa PASS: Auditor's close: 551/551/551 read last over fb3e9eb with no missing section, 196/196 words comply, the ten skill edits and the three-wording grep verified, and the ledger reconciled at reuse_licensing, skill_chain and starter_decks.

## Residue / caveats

- **`cogent` is not in the list.** The handoff names it as one of three cross-band words; the staged
  index does not carry it (`disambiguate.py` exits 1, "found: false"), so it cannot become a
  complying card. `empirical` and `corroborate` are in `college`; `cogent` is named in
  `wordlists/README.md` rather than dropped silently.
- **Dolch's status is unidentified, not merely inconvenient.** `docs/handoff/v0.6.0.md` calls it
  public domain without a statement to point at, and the 1936/1948 renewal record is unconfirmed.
  Nothing here depends on it; a later version that wants to seed from it needs the person's word
  first.
- **The list is words, not text.** The gloss and example are chosen again at build time and gated
  then, so a word that has stopped complying in six months is a build-time replacement, not a
  reason to shorten a definition by hand.
- **The decks do not exist yet.** `examples/**` is the `starter_decks` node's coverage for slices
  3–8; this slice locks the vocabulary and the licence record they are built from.
- **Two docs commits landed on the branch after Start** (`d30e7ea`, `28dda69` — spec-resolve's §5.2
  correction and its error record). They are not this slice's work and are outside its touches.
- **The `executing` event of iteration 1 was recorded after the first edits**, not before them; the
  state machine is intact and the detail file says so. Iterations 2 and 3 record `executing` first.
- **Iterations 2 and 3 are correction rounds, each in its own commit.** The audit failed `a0222b3`
  on two figures in `proof/02-qa.md` — the candidate counts (258 was one per band too high; 252) and
  the REUSE denominator — and on a seventh skill file denying the rule (`vocab-restyle:201`,
  requirement 15). The counts, the tenth edit and `cogent`'s measurement are in from iteration 2; the
  denominator took a third round because each reading was taken before the artifact that quotes it
  existed, so the order is now fixed: **the licence gate runs last, over the tree that ships**, and
  **551/551/551** is what it says (§6). The artifact is corrected in place with a note per round, and
  `proof/02-qa-r2.md` freezes the corrected state under a new kept ref while the old ref still
  resolves to what it captured.
