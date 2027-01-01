---
name: vocab-draft
description: The human gate — weekly approval rounds that present each card with its nine provenance fields and the ranker's tie, edits to the definition and the example sentence only, one agent-drafted sentence written over a placeholder, and a seal permitted only by a validate.py run that ran and exited 0. Its one successor is vocab-review.
---

# vocab-draft — the weekly round, and a seal a run must earn

This is step 3 of the chain and gate **G3**: the human gate, and the only skill that may write a card's
text or a seal. It walks one week per round, shows each card as a proposal with its provenance and the
ranker's tie, takes the human's edits and sign-offs, writes an agent-drafted example over a card whose
example is still empty, and at the end of the last round runs `validate.py` — a run that **ran and
exited 0** is the only thing that permits `approval_hash.py` to seal the deck. Every other outcome
refuses the seal, and §5 lists them.

The scripts, their exact exit codes, the paths and the card mapping are in `../vocab-core/SKILL.md`.
This file cites it rather than restating it, and every command below is run under `python3` with the
project's `uv` environment (`.venv/bin/python` on this host).

**Its one successor is `vocab-review`.** Draft never renders or restyles; it **does lint**, running
`lint.py --allow-draft` before each sign-off so no human is asked to approve text the rule refuses, and
it hands the deck on sealed, with the validator's exit and that silent linter run behind the seal (§1,
§5, §11).

---

## 1. A round is one week

A deck's cards carry `week = floor((i - 1) / cards_per_page) + 1` (`../vocab-fetch/SKILL.md` §6), so a
week is one sheet. Walk the weeks in order, one round each:

- a round presents **only that week's cards**, in `n` order;
- the round does not end until every card it presented is signed off — by `n`, one at a time;
- an edit keeps the round open: the revised card is shown again, and signed off again, in the same
  round; a round never advances on an edit alone;
- the next round opens only when the current one is complete.

The last round of the last week is followed by the seal (§5), which is the last act of this skill. Do
not open a round for a week the deck does not have: a three-card deck at `cards_per_page: 4` has one
week, and offering "week 2" would ask the human to approve cards that do not exist.

**Run the linter before the sign-off, never after the seal.** Before a round presents its cards, run
`lint.py --allow-draft` on the deck (the deck is unsealed at that point, so the seal rule is the one
error it must not report) and show a card's failing lines **with the card**: the human is being asked
to approve text, and the rule is about that text. A rule line is not a licence to shorten anything by
hand (§3) — it is the reason a card goes back for a different word, another gloss, or the human's own
edit. Never run `--strict` here; that is G4's (`../vocab-review/SKILL.md` §5).

**Starter decks are signed off as one batch.** For a starter deck built from
`../vocab-core/wordlists/` — and only for one — the round is the whole deck rather than a week.
**Before** the sign-off the batch carries the cards **as text** and **as per-card previews**
(`render_duplex.py --preview N`, the only render an unsealed deck permits), and every card's nine
provenance fields must be **reachable from the presentation**: name the deck file and whatever prints
the fields — the deck itself, the fetch document, or a hand-off that quotes them — rather than
transcribing all nine inline. **Reachable is not transcribed**: a presentation that names no artefact
has shown nothing, and a batch has been signed off that way with the provenance existing in the deck
and out of the owner's reach. Take **one** sign-off for the batch. **After** it: `validate.py` exit 0
→ `approval_hash.py --write`, and only then the rendered sheet with its `fit_report.json`, and the deck
README. **The sheet cannot precede the seal**, because the renderer refuses an unapproved deck — `card
1 is not approved (approval_hash is null); use --preview 1 to render it`. A personal deck keeps the
weekly rounds above: its cards are the person's own reading, and a week is the unit they review. An
edit inside a batch reopens the batch for that card, exactly as an edit reopens a week.

## 2. The presentation: a proposal, not a verdict

For each card, show these, and nothing invented:

| Shown | Read from |
|---|---|
| `n`, `word`, `part_of_speech` | the card |
| `definition` | the card |
| `example_sentence` | the card, and say plainly when it is `""` |
| the nine provenance fields | `card.provenance`, all of them |
| `selected.tie` and `selected.margin` | the rank document, **only where it recorded a tie** |

The nine provenance fields are `definition_source`, `definition_dump_date`, `definition_url`,
`definition_license`, `example_source`, `example_id`, `example_license`, `modified`,
`modifications`. The human sees them because they are what the card will credit and what the seal will
cover (§7). Do not summarise them into a sentence.

**The rank document is `vocab-fetch`'s `rank-W.json`**, kept beside the per-word fetch document. It is
the only place `selected.tie` and `selected.margin` exist — the deck carries neither
(`../vocab-fetch/SKILL.md` §2), and the seal does not cover them. Where the ranker recorded a tie,
show both values and, from the fetch document if it is still at hand, the first gloss of the sense the
pick tied with, so the human sees **the proposal** rather than a verdict:

```text
card 1 of 3 — apple
  definition        An apple is a sweet, red, yellow or green fruit.
  example_sentence  I gave my teacher an apple.
  provenance
    definition_source      kaikki.org Wiktextract (simple-enwiktionary)
    definition_dump_date   2026-12-31
    definition_url         https://en.wiktionary.org/wiki/apple
    definition_license     CC-BY-SA-4.0
    example_source         wiktionary
    example_id             null
    example_license        CC-BY-SA-4.0
    modified               false
    modifications          ""
  ranker            selected.candidate_index 0; selected.tie true; selected.margin 0
                    tied with candidate 1: "Big Apple is a name for New York City."
```

**When the rank document is gone, say so and present the card without the two values.** Never
recompute them, never reconstruct them from stderr, and never present a tie the rank document did not
record. The card is still approvable; what is lost is the evidence that the card is a proposal, and
saying so is the honest report.

**A tie is shown here, not resolved here.** The deck carries the candidate the ranker picked — by
document order, on a tie — and the two values tell the human that pick is a proposal. If the human
wants the other sense, this skill cannot supply it: a card's `definition` and provenance are fetch's
transcription, and editing a definition into a different sense would leave its `definition_source`,
`definition_url` and licence describing the sense that was replaced. The chain has no alternative-index
route for a tie (fetch's `--allow-flagged` is for a content refusal, `../vocab-fetch/SKILL.md` §5), so
report the card back rather than hand-edit it: the replacement is a card fetch has to write, and a
provenance that lies about its own definition is worse than a week that waits.

## 3. Two fields, and only two

This skill writes card text by hand in exactly two fields:

- `definition`
- `example_sentence`

That is the whole list. Every other value on the card is someone else's: `word`, `part_of_speech`,
the nine provenance fields, `n` and `week` are **transcription** from the fetch document by the
nine-row mapping (`../vocab-core/SKILL.md` §5), and `approval_hash` is the **seal's** — written by
`approval_hash.py` and never by a skill. This skill writes none of them, not even to "fix" a value it
can see is wrong: a wrong provenance value is `vocab-fetch`'s, and the route is back to fetch, not a
hand edit here.

Take the human's words verbatim. Do not reword an edit, and do not lengthen an example "for balance".
**A definition can be too long or too short for the rule, and the rule is `lint.py`'s**: at most two
sentences, at least one non-whitespace character and at least four whitespace words in the definition,
at least four whitespace words in the example, and definition plus example within the band's `B`
(`../vocab-core/SKILL.md` §7). Do not shorten a definition by hand to make it fit, and never touch the
type. Quote the linter's line, then take the next route in cost order: **a different word** — usually
the only one available — **another gloss of the same sense** (92 of 73,204 senses carry two), or **the
human's own edit**, taken verbatim and shown again for the sign-off.

**The human-edit licence reading.** A human's rewritten definition is carried verbatim and keeps
`definition_license: CC-BY-SA-4.0`. The field records the *source* of the definition text, and an edit
of a Wiktionary-derived gloss is an edit of that text under the same licence — the seal then covers the
new string. An **agent-authored** definition is a different matter: this chain has no category that
produces definition text at all, which is why it is refused. The gap — no `definition_license` value
says "human-authored" — is carried as debt, not papered over by the edit path.

**`provenance.modified` and `provenance.modifications` are not this skill's**, and they stay pinned to
`false` / `""` on every card fetch wrote, edited or not: the nine-row mapping pins them. Say so when a
human edits a definition, because the deck will still say `modified: false` — an edited value is
carried by the seal over the new text, not by that flag.

## 4. The one agent-drafted sentence

A card may carry an empty `example_sentence` between fetch's write and the end of this skill's rounds
(`../vocab-fetch/SKILL.md` §4). Write a sentence into it only when **all three** hold:

1. `example_sentence` is empty;
2. `provenance.example_source` is `agent_draft`;
3. the deck's `source_policy.allow_agent_draft_examples` is `true`.

Then write exactly one field: `example_sentence`. The other three values stay as fetch wrote them —
`example_source: agent_draft`, `example_id: null`, and `example_license` = the deck's
`source_policy.license`. They are not re-stated by this skill and must not drift.

**Show the sentence before you write it, and write it only after the human signs it off**, as for any
other text: a drafted sentence is card text, it goes into the seal, and G3 is where the human owns it.
It uses the headword naturally and states nothing the definition does not.

**When the permission is `false`, there is no placeholder to fill** — fetch drops such a word at G2
instead of writing one (`../vocab-fetch/SKILL.md` §4). If a deck still carries an empty example with
`agent_draft` under a `false` permission, that is a fetch defect: say so, name the card, and **do not
fill it here**, because filling it would write the one text this version forbids without the
permission. Never write a sentence over a card that already has one.

## 5. The seal gate: a validate that ran and exited 0

At the end of the **last** round, when every card is signed off, run the validator once, before any
seal:

```text
python3 plugins/vocabcard/skills/vocab-core/scripts/validate.py deck.yaml
```

**The seal is permitted only by a run that RAN and EXITED 0.** Both halves are required: an exit code
must exist, and it must be 0. Refuse the seal in every other case, and quote what the run produced —
or the fact that it produced nothing — together with its exit code:

| The run | What it means | The skill |
|---|---|---|
| exit **1** | schema or invariant errors | quote the `path: message` lines and their exit; **no seal** |
| exit **2** | usage error — the invocation was wrong | quote it; **no seal**; fix the invocation and re-run before asking again |
| a kill or signal code | the process did not finish its own work | quote the code; **no seal** |
| a timeout | no verdict was produced in time | say so; **no seal** |
| the script is missing, or cannot be imported | the run never happened | quote the import error or name the missing path; **no seal**; the operator is named |
| the deck will not load | the validator has nothing to judge | quote the loader's line; **no seal** |

**A validate that did not run is not a pass.** There is no "probably fine", no "it passed last round"
and no substituting a hand check for the script: an absent run and a zero exit are different facts,
and only the second one permits the seal. If something is stopping the validator from running, the
seal is withheld — that is the gate working, not a delay.

**Refuse to seal while any card's `example_sentence` is empty.** This is checked on the deck, not
inferred from the validator's output: a placeholder is unsealable by design, and a deck that carries
one has not finished its rounds (`../vocab-fetch/SKILL.md` §8). If the validator already refused it,
that refusal is quoted; but the check is this skill's own, and it comes before the seal either way.

**The other verifiers are not this gate, and each stops for its own reason.** Measured on the walk's
placeholder deck: `validate.py` exits **1** naming `example_sentence`; `lint.py` exits **1** plainly and
**0** under `--allow-draft` — the absent seal is an error to it, and it never names the field;
`render_duplex.py` refuses at **`require_cards`**, one check before `require_approved`; and
`approval_hash.py` does not validate at all (§8). `../vocab-fetch/SKILL.md` §8 records each of those
runs. **This skill runs only `validate.py`**, and reads the other numbers as what the chain will do to
this deck later — never as a substitute for the run above.

## 6. The two seal invocations, and the moment each one applies

Both belong to this skill alone. No other skill runs either, and the flags never travel apart.

| Invocation | The moment |
|---|---|
| `approval_hash.py --write` | the **first** seal: no card carries a hash (`approval_hash: null` on every card) |
| `approval_hash.py --write --re-approve` | a **re**-seal: a round edited a card that already carried a hash, after G3's explicit sign-off on the **new** text |

Decide by reading the deck's `approval_hash` values before the seal. All `null` → `--write`. Any
non-null → compare: if a card's text changed since it was stamped, plain `--write` exits **1** with
`MISMATCH` on that card and writes nothing; show the new text, take the sign-off, and then run
`--write --re-approve`. If nothing changed, `--write` exits **0** having stamped nothing, which is the
correct no-op.

**`--re-approve` without `--write` is exit 2**, so the flags cannot be separated by accident. Never
run `--re-approve` before G3 has shown the new text — a re-seal without the human seeing the change is
a seal over text nobody approved.

## 7. The parsing contract

Read the scripts' output the way they write it, because the three channels mean three different things:

- **The exit code is the verdict.** 0 is the only success, and for the validator it is also the
  gate's permission.
- **stderr is the record of what changed.** `approval_hash.py --write` announces each card it stamped
  as `card N: stamped <hex>`, and each re-stamp as `card N: re-approved <old> -> <new>`. Those lines,
  with the exit code, are the evidence a seal happened and what it replaced.
- **stdout is the state before writing, and is never read as the result.** Its status word is
  `null`, `match` or `MISMATCH` for the card as it stood when the command started; a `null` on stdout
  beside exit 0 means "it was unsealed, and it is now stamped", not "still unsealed".

**`cards[i]` is a 0-based path; `card N` is a 1-based position.** `validate.py` names a card by its
path — `cards[2]` — while `approval_hash.py` names the same card `card 3`. When reporting to the
human, use the position: `i + 1`, which is `N`.

## 8. The enforcement gap, in plain words

`approval_hash.py` **does not validate the deck**. It computes each card's digest, stamps it and exits
0 without a schema pass and without the four invariants; measured on the placeholder deck, that is
exit **0** and a stamped `approval_hash` on a card whose `example_sentence` is `""`, while
`validate.py` still exits **1** afterwards (§10).

So the gate described in §5 is **prose, and it is this skill's**: what stands between a placeholder and
paper is the run this skill refuses to skip, not a check inside the seal. Making the seal call the
validator is a change to a script owned by a closed, audited version; it needs its own slice, its own
audit and a compatibility note, and it is **owed, not done**. Never describe the seal as validating
the schema, and never cite it as a schema check.

## 9. The walk: the draft round, the gate, the seal

The walk's deck is three `k-2` cards at `cards_per_page: 4` — `apple`, `river` and `beaver`, all in week
1 — written by `vocab-fetch` with `beaver` the placeholder. The round below is this slice's proof run:
the deck, the validator's exit and the seal's output are real; the sign-off lines are the walk's
recorded inputs, because this seat runs the chain as a walk and cannot hold a person at a terminal.

```text
round 1 of 1 — week 1 (3 cards; cards_per_page 4)

card 1 of 3 — apple
  definition        An apple is a sweet, red, yellow or green fruit.
  example_sentence  I gave my teacher an apple.
  provenance        definition_source kaikki.org Wiktextract (simple-enwiktionary);
                    definition_dump_date 2026-12-31;
                    definition_url https://en.wiktionary.org/wiki/apple;
                    definition_license CC-BY-SA-4.0; example_source wiktionary;
                    example_id null; example_license CC-BY-SA-4.0;
                    modified false; modifications ""
  ranker            selected.candidate_index 0; selected.tie true; selected.margin 0
                    tied with candidate 1: "Big Apple is a name for New York City."

card 2 of 3 — river
  definition        A channel of water.
  example_sentence  We go swimming in the river.
  provenance        definition_source kaikki.org Wiktextract (simple-enwiktionary);
                    definition_dump_date 2026-12-31;
                    definition_url https://en.wiktionary.org/wiki/river;
                    definition_license CC-BY-SA-4.0; example_source wiktionary;
                    example_id null; example_license CC-BY-SA-4.0;
                    modified false; modifications ""
  ranker            selected.candidate_index 0; selected.tie true; selected.margin 0
                    tied with candidate 1: "A lot of something."

card 3 of 3 — beaver
  definition        A beaver is an animal that lives near water and has a wide flat
                    tail and webbed feet.
  example_sentence  "" (empty — this is the placeholder)
  provenance        definition_source kaikki.org Wiktextract (simple-enwiktionary);
                    definition_dump_date 2026-12-31;
                    definition_url https://en.wiktionary.org/wiki/beaver;
                    definition_license CC-BY-SA-4.0; example_source agent_draft;
                    example_id null; example_license CC-BY-SA-4.0;
                    modified false; modifications ""
  ranker            selected.candidate_index 0; selected.tie false; selected.margin 0

  sign-offs
    card 1  signed off, unchanged.
    card 2  signed off, unchanged.
    card 3  the example is empty and the permission is true; draft proposes
            "The beaver built a dam across the stream.", keeps example_source:
            agent_draft, example_id: null and example_license: CC-BY-SA-4.0, and
            writes only example_sentence after the sign-off.
            signed off with the proposed sentence.
  round 1 complete: every card it presented is signed off.

the last round is over, so the gate runs once:
$ validate.py deck.yaml
(no output)                                                     rc=0
→ the seal is permitted.

$ approval_hash.py --write deck.yaml
card 1: 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20 null
card 2: 61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08 null
card 3: f25eded539833e3ec9de1b18e061b49d1358fd92097204c47158404b5e9af19d null
card 1: stamped 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20
card 2: stamped 61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08
card 3: stamped f25eded539833e3ec9de1b18e061b49d1358fd92097204c47158404b5e9af19d
                                                                rc=0
```

The three `null` lines are stdout — the state **before** writing — and the three `stamped` lines are
stderr, the record of what changed (§7). The deck's third card now reads
`example_sentence: The beaver built a dam across the stream.` and carries a hash; nothing else changed.

## 10. The refusals, pasted

Each refusal below was produced by a run, and each block is that run's output — invocation, exit code
and message. Nothing in this section is a claim about the scripts that a transcript does not show.

### The unsealable case: a deck with an unfilled placeholder

The deck as fetch wrote it — `beaver`'s `example_sentence` empty, `example_source: agent_draft` — goes
to the gate at the end of the last round:

```text
$ validate.py placeholder-deck.yaml
cards[2].example_sentence: '' should be non-empty                    rc=1

→ the gate refuses the seal. approval_hash.py --write placeholder-deck.yaml
  is NOT run: the run that would permit it exited 1, and it produced the one
  line above and nothing else. Seal withheld; card 3 (cards[2]) is unsealable
  by design until its example is written and signed off.
```

The seal's own invocation is named so the withheld command is unambiguous; its exit code is not
printed because it does not exist — the command never ran. That is what "refuse" means here.

### The gate's fail-closed path: a validate that cannot run

A path that does not exist is the cheapest run that cannot run — the validator starts, cannot read,
and refuses:

```text
$ validate.py no-such-deck.yaml
(document): cannot read deck no-such-deck.yaml: No such file or directory   rc=1

→ the gate refuses the seal: the validator did not reach a verdict on the
  deck, so there is no exit 0 to permit it. approval_hash.py --write is not run.
```

The same refusal covers a missing script, an import error inside it, a crash or signal, and a
timeout (§5): none of them produces the exit 0 the seal needs, and each is quoted with whatever it
did produce — including the fact that it produced nothing.

### The gap, shown: the seal stamps the placeholder and exits 0

Run directly, with no gate in front of it, the seal accepts the deck the validator rejects:

```text
$ approval_hash.py --write placeholder-deck.yaml
card 1: 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20 null
card 2: 61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08 null
card 3: 91a7d1f7ccb3cd59e33c2a808eacbe9ef2222e98dc6179557e62744c6bda2efd null
card 1: stamped 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20
card 2: stamped 61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08
card 3: stamped 91a7d1f7ccb3cd59e33c2a808eacbe9ef2222e98dc6179557e62744c6bda2efd
                                                                rc=0

$ validate.py gap-stamped.yaml
cards[2].example_sentence: '' should be non-empty                    rc=1
```

So the stamp is real, the card is stamped against its empty text, and the validator still refuses the
deck afterwards: `example_sentence` is `''` at line 58 of the stamped file. That is the enforcement gap
of §8, measured rather than asserted — the seal has no schema check to fail. (The seal's two channels
are shown in the order §7 reads them: stdout first, the `null` state before writing, then stderr, the
three stamps. They were captured separately, so this block is not one interleaved stream.)

### The re-seal: an edited sealed card

`river`'s definition is edited on the sealed deck — `A channel of water.` →
`A large natural stream of water.` — and the gate runs again:

```text
$ validate.py reseal-deck.yaml
(no output)                                                          rc=0

$ approval_hash.py --write reseal-deck.yaml
card 1: 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20 match
card 2: 09183fb0991bec0988c7bc9e0c69c461507aecafadd7c65f221b44bb7f59620f MISMATCH
card 3: f25eded539833e3ec9de1b18e061b49d1358fd92097204c47158404b5e9af19d match
                                                                     rc=1
```

Plain `--write` refuses the edited card, writes nothing, and the deck is byte-for-byte unchanged
afterwards. The new text is shown and signed off, and then:

```text
$ approval_hash.py --write --re-approve reseal-deck.yaml
card 1: 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20 match
card 2: 09183fb0991bec0988c7bc9e0c69c461507aecafadd7c65f221b44bb7f59620f MISMATCH
card 3: f25eded539833e3ec9de1b18e061b49d1358fd92097204c47158404b5e9af19d match
card 2: re-approved 61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08 -> 09183fb0991bec0988c7bc9e0c69c461507aecafadd7c65f221b44bb7f59620f
                                                                     rc=0
```

The stdout block still reads `MISMATCH` because stdout is the state before writing (§7); the stderr
line is what changed. The edited deck validates at exit 0 both before and after the re-seal — text is
not the schema's business until it is missing.

### The flags never travel apart

```text
$ approval_hash.py --re-approve reseal-deck.yaml
approval_hash: --re-approve requires --write                       rc=2
```

## 11. Handoff

Hand to **`vocab-review`**, this skill's only successor, and report:

- the deck path and every card's seal state: `approval_hash` from `null` to the stamped value, with
  the `stamped` / `re-approved` stderr lines;
- the validator's run: the invocation, its exit code and its output (or that it printed nothing), and
  that the seal followed only after an exit 0;
- every card whose `definition` or `example_sentence` was edited in a round, and by whom the new text
  was signed off;
- every agent-drafted sentence written, by `n`, with its word and the placeholder it replaced;
- any card left with an empty `example_sentence` — there should be none, and if there is, the seal was
  not run and that is why.

No other file changes. Draft writes the deck and nothing else: no `words.txt` edit, no second file, no
fit report, no PDF, no lint run.

## 12. What this skill never does

- **Never seals without a `validate.py` run that ran and exited 0**, and never treats a run that did
  not happen as a pass (§5).
- **Never runs the seal in a round the human has not signed off card by card**, and never seals a deck
  whose `example_sentence` is empty (§5).
- **Never runs `--re-approve` without `--write`**, or before G3 has shown the new text (§6).
- **Never writes a field other than `definition` and `example_sentence`** — not `word`, not
  `part_of_speech`, not a provenance value, not `n` or `week`, not `approval_hash` (§3).
- **Never authors a definition, a sense, a licence or a layout value**, and never rewords the human's
  edit (§3).
- **Never writes an agent-draft sentence when `allow_agent_draft_examples` is `false`**, or over a
  card that already has text (§4).
- **Never reads stdout's status word as the seal's result** (§7).
- **Never describes the seal as validating the schema; it does not** (§8).
- **Never asks for a definition or example length.** The budget is `lint.py`'s and it is already
  assigned (`../vocab-core/SKILL.md` §7): quote the linter's number and the card's failing line, and
  never invite a human to set a limit the scripts do not read.
