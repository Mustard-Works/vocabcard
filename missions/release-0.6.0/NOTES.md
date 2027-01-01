---
mission: OPR.0.6.0
name: release-0.6.0
created: "2027-01-01"
---

# Notes - release-0.6.0

Context and observations that help the mission but do not change its `SPEC.md` contract or its
`PROGRESS.md` acceptance checklist belong here. `hyper_lore.py note --mission <dir>` appends them.

## Notes

> **STANDING OWNER INSTRUCTION — hold all releases after v0.6.0.** TJ, 2027-01-01 03:06 PST, verbatim:
> *"once v0.6.0 is released hold further releases as I want to plan more versions between v0.6.0 and
> v1.0.0"*. **v0.6.0 itself proceeds** — slice 08, its audit, mission close and the tag on PASS are not
> held. **After v0.6.0 ships, nothing else ships until TJ says so:** no tag of any kind (not v0.6.1,
> v0.7.0 or v1.0.0), no release push, no publish, no GitHub release, no version bump, no CHANGELOG entry
> for a version that does not exist. What follows v0.6.0 is a roadmap TJ is going to define; **v1.0.0 is
> not assumed to be next**, and the parked v1.0.0 debts (the provenance gate
> `qitem-20270101035611-f1596fc91a2f6932` and its neighbours) stay parked until a version exists to carry
> them. A seat restoring this mission reads this line before its slice order. Row:
>
> **Narrowed 2027-01-01T19:11Z by TJ's answer on the manifest versions.** The clause *"no version bump in any
> manifest"* now has exactly one exception: **a manifest may be bumped to a version that has actually shipped.**
> TJ: *"Each of these versions could have been tagged with their respective numbers, and I want to do so moving
> forward. So bump this to 0.6.0 and bump each future subversion and point version accordingly."* So from here
> **every release bumps `plugin.json` and `pyproject.toml` to the version it releases**, sub-version and point
> version alike. Everything else in the hold stands: nothing ships after v0.6.0 until TJ plans the versions
> between v0.6.0 and v1.0.0, and no manifest is bumped to a version that does not exist.
>
> **Two consequences recorded, not rewritten.** The `v0.6.0` tag was cut before the bump, so **its tree still
> reads `0.1.0`**; and the `v0.3.0`–`v0.5.0` tags also carry `0.1.0` in their trees. Published tags are
> immutable — moving one is history rewriting and needs the person's explicit word, which has not been given.
>
> > `qitem-20270101110632-c9fc4943540ffa95`, **corrected at `qitem-20270101180025-ee72c6ea8f0147d5`**: that row's
> aside about pushing `main` needing TJ's word is false — pushes are authorised provided each is reported, so
> the v0.6.0 release pushes `main` as part of the authorised release and reports it with the tag.

- 2027-01-01 - mission scaffolded.
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.6.0.1) The mission's §5.2 sentence count (218/202) came from the draft's terminator-run counter, which loses the last sentence of any definition not ending in a terminator; §5.1's segment rule refuses 221/205, so k-2's buildable cell is 872 not 871. The linter follows §5.1; the mission table is not this slice's document to edit. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.6.0.1) The five sampled capacity curves were not measurable below definition length 12 in the draft's dense run; measuring 1..11 showed every band flat at its length-1 value (541/527/527/460/432), so the merge could demand agreement with the committed sample instead of deriving the gap from monotonicity. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.6.0.1) Refusing an unmeasured (grid, type_scale) in render_duplex.py makes 20 of the 25 legal pairs unrenderable in v0.6.0, and two renderer test fixtures had to move onto measured pairs (2x4/extra-large -> 2x4/standard, and case 3 per-grid scales); the report's split block therefore always carries a number, but the rule is now a render gate too. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.6.0.2) All four references the handoff names fail the project's safe-licence rule: NGSL, NAWL (family terms) and the Octanove C1/C2 profile are CC BY-SA 4.0, and Dolch has no licence statement at all — the handoff's 'Dolch PD' is unsupported. None is a source of words, so the 196-word selection is project-authored and no list text is committed; a future version that wants to seed from Dolch needs the person's word first. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.6.0.2) The staged index's coverage, not the register, sets what a band can lock: 258 authored candidates produced 196 words, with 33 absent from the index and 17 carrying no example. The gre band needed 87 candidates for 48 words (55%) while 6-8 needed 33 for 32 (97%), so a GRE-sized starter deck is affordable only because the band's pool was authored at nearly twice its count. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.6.0.2) cogent, one of the three cross-band words the handoff names, is not in the staged index and so cannot be in the list; empirical and corroborate are both in college. The handoff's claim that the seed file already existed ('using the saved seed files') is also false — no wordlists/ directory existed before this slice, and docs/handoff/v0.6.0.md is left uncorrected because it is outside this slice's touches. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.6.0.3) The renderer cannot produce the pre-seal sheet the deck slices ask for: render_duplex.py refuses any deck with a null approval_hash at require_approved (exit 1, 'card 1 is not approved … use --preview 1'), and only --preview renders without a seal. So a batch shown before the sign-off can carry rendered per-card previews but not the sheet, and fit_report.json with pass:true belongs after the seal, in the mission §5.5 order. Requirement 10 forbids changing the script. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.6.0.3) A rendered card carries Wiktionary text under CC-BY-SA-4.0, but REUSE.toml gives anything under missions/** the project's MIT licence, so the deck's preview PNGs were kept out of the repository rather than committed mis-annotated. Which licence the rendered sheets ship under is an owner decision, queued with the k-2 batch; fixing it needs a REUSE.toml block, which this slice's requirement 10 forbids. anchors: none

## What went wrong, in order — and how each one was caught

This mission's record is written badly on purpose: four errors were made while it was being
drafted, compiled and corrected, and the next reader should calibrate the rig on how they were
caught, not on how few there were. The first three were caught before the owner's answer landed and
none of them survived into a constant. The fourth was caught after the owner had answered, by
reading the corrected document against itself, and it did survive into two places in the text until
then — which is the more useful of the two facts.

**1. An over-claimed sentence (2026-12-31, before the draft).** **advisor-lead@kernel** wrote that shape A —
one shared per-band maximum with a floor under each field — "can never produce a three-word
definition beside a two-hundred-character example" (`qitem-20261231235447-9dd3070328573fd5`, raised by
that seat at `2026-12-31T23:54:47.896Z`; the sentence is in the row's body verbatim, in the option it
recommends). The shape's definition floor is only "non-empty", so the sentence was false when written.
TJ chose shape A on the strength of it, which made a false sentence the basis of a product decision.
The draft PRD half-noticed: its §5.3 admitted the pair while its §5.4 still sold the shape with the
sentence. This is the **same seat** that later caught the wrong instrument in error 2 — the seat that
wrote the claim is the seat whose arithmetic corrected it, and neither fact excuses the other.
*Caught by:* the red team's R-01, by pricing the pair — a three-word definition (~20 characters)
beside a 200-character example is 220 characters, under all six band maxima, so it is admitted
everywhere.

**2. A wrong instrument (2027-01-01 03:31Z, resolve).** Mediating R-01, this seat proposed the
remedy as a 120-character **maximum** on the definition, measured it against three denominators
(1,964 refused; 6.49–6.56% of the buildable base), and sent it to orch-lead@vocabcard-hacf, who put it to TJ. A
maximum forbids definitions *longer* than 120 characters and cannot touch a three-word one: it
would have cost 6.5% of the buildable senses and left the promised pair admitted — the worst of both
outcomes, arrived at by measuring the cost of the wrong rule very carefully.
*Caught by:* advisor-lead@kernel's arithmetic at 03:36Z. The correct instrument is a four-word **minimum**,
the mirror of the example's existing floor; it forbids a three-word definition by construction, at
483 of the 18,792 buildable senses, and takes the whole rule to 4.64–4.99% of that base. Recorded in
§5.2 beside the withdrawn cap, and in ADR-0064, which corrects ADR-0062's remedy sentence.

**3. A withdrawal that orphaned a live question (03:33–03:37Z, orch-lead@vocabcard-hacf).** orch-lead@vocabcard-hacf replaced its
03:25Z owner row with a 03:33Z row carrying the corrected R-01 framing *and* the seed-list question,
then withdrew that row at 03:36Z in order to correct R-01's instrument. The seed-list question —
which TJ had by then been told twice they could answer, and which the withdrawal had no bearing on —
went out with it. Both questions were re-posted separately, so no answer was lost; what a later
reader sees is two queue rows closed as "superseded" and, unless this paragraph exists, no record of
why.
*Caught by:* advisor-lead@kernel at 03:37Z, by reading the replacement row rather than the message that replaced it — the successor was an update with no questions attached, so the seed-list question had no live row. The catch is the row's, not the announcement's, and that is the better lesson of the two. The cost is a supersession chain the owner has to trust rather than follow.

**4. A stale range left by the sweep (2027-01-01 04:04Z, resolve).** Recording the owner's answer,
this seat updated §5.2's prose — the sentence that prices the rule with the minimum — and left the
band table above it pricing the rule without one. The commit that corrected the table then left the
range the table's own rows produce, 4.63–4.99% and 871–938, in two further places: the summary of
the owner's answer in §1, and the minimum paragraph three lines under the table it contradicted.
The honest subject is not "a table priced a rule the document no longer ships". It is that the same
commit updated the prose and the table and still left the range that both produce, twice — one
paragraph and one table is not a sweep.
*Caught by:* re-reading the previous commit against its own table, after the lead named the
discrepancy — not by a gate. Nothing in this mission fails closed on this class of error:
`hyper_spec.py lint` checks headings, frontmatter, dot-IDs and confidence scores, and it passed
both times; no check compares a figure in prose with the row that produces it. The discipline that
finds it is a grep for the old number after changing it, and the first pass swept the table without
sweeping the four sentences that quote it. The corrected figures are 4.64–4.99% and 872–938, and
they were re-derived from the index rather than adjusted by hand.

**What the sequence shows.** Each error was caught by a different check — spec-red-team@vocabcard-hacf's measurement,
advisor-lead@kernel's independent arithmetic, advisor-lead@kernel's review of a row that
orch-lead@vocabcard-hacf had just posted, and this seat's own re-read of its commit against its own
table. The first three were caught before a shipped artifact; the fourth was not, and it is the one
that teaches the most, because it is the only one nothing would have caught automatically. The
pattern that produced them is one: an unchecked claim
about a rule, then a carefully measured fix to the wrong part of it. The remedy each time was a
number measured against a stated denominator, which is why §5.2 now names every predicate — and the
last time, a sweep of every place that number appears, which is the half of the remedy that had been
missing.

## The branch the mission was committed on

The first three mission commits — `25408dc` (the mission and its slices), `080a981` (the R-01
remedy correction) and `3803507` (the denominator pin and this record), plus the scribe's
`78354cb` — were made on **`feature/v0.5.0`**, because the dispatch instruction said "the current
branch" and the current branch was the released v0.5.0 line. `feature/v0.6.0` was then
fast-forwarded to them from `25408dc`, and the amendment that records the owner's two answers
(`2111c07`) sits on top of it.

**`feature/v0.5.0` was left where it is, by the lead's ruling of 2027-01-01 03:48Z:** a branch name
is not a release surface — the tag is — and moving a released branch pointer would be a force-push.
Verified before relying on it: `git rev-parse v0.5.0^{commit}` returns `db47e51`, so the tag peels
to the release commit and the branch pointer's extra commits are a label anomaly, not a release of
anything. Nothing in this mission has been pushed.

## At close: what is built, what is held

**Built — the six starter decks.** `plugins/vocabcard/skills/vocab-core/examples/<band>/deck.yaml` holds
196 cards: `k-2` 20 on 2x2 `extra-large` (5 weeks), `3-5` 24 on 2x3 `large`, `6-8` 32 on 2x4
`standard`, `9-12` 32 on 2x4 `standard`, `college` 40 on 2x5 `compact-medium`, `gre` 48 on 2x6
`compact` (4 weeks each). Read off the committed files at close: **196 cards, every word unique, not
one card with `provenance.modified: true`, not one with a null `approval_hash`.** Every deck is sealed,
`validate.py` exits 0 and `lint.py --strict` is **silent at G4** on each of the six, and each deck's
`fit_report.json` reads `pass: true` with `max_overflow_px: 0` and no empty cell — the six page counts
divide exactly (20/4, 24/6, 32/8, 32/8, 40/10, 48/12), and the college and gre sheets were checked cell
by cell by their audits (rows 0–4 and 0–5, both columns, no duplicate position).

**Built — the rule those decks are gated by.** `lint.py` carries four tests and one constants table
keyed by `(print.grid, print.type_scale)`: at most two sentences, a non-empty definition, a four-word
example floor, a four-word definition minimum (the owner's `definition-floor: "a"`), and one shared
per-band maximum `B` = 369 / 281 / 309 / 309 / 293 / 278 characters on `definition + example`. An
unmeasured layout is an **error**, not a warning, so no deck can print under a number that does not
exist. `render_duplex.py` fills `split_violations` from the same function object
(`render.split_rule is lint.split_rule`) and its pass gate can now fail. The whole rule refuses
4.64–4.99% of the 18,792 buildable senses (872–938), against 2.12–2.49% without the owner's minimum.
Also shipped: `wordlists/vocabcard-example-decks.yaml` with `wordlists/README.md`, the REUSE block for
`wordlists/**`, the densified `capacity.json` curves, ten edits across seven `SKILL.md` files that no
longer say no length rule exists, and ledger node `starter_decks`.

**The three records this mission produced.**

1. **The rule, and the two rounds it failed.** The guarantee first offered to TJ was false as written —
   shape A cannot forbid a three-word definition beside a two-hundred-character example — and caught
   by the red team pricing the pair (220 characters, under all six maxima). The remedy then proposed
   was the wrong instrument: a 120-character **maximum**, which cannot touch a short definition, would
   have cost 6.49–6.56% of the buildable base and delivered nothing; caught by advisor-lead@kernel's
   arithmetic. The shipped instrument is the mirror of the example's existing floor — a four-word
   **minimum** — and it is in §5.2 beside the withdrawn cap. Both rounds are narrated in "What went
   wrong, in order" above, which is the version of the record worth reading.
2. **The batch order, fixed in three places.** The rule gates **before** the seal (R-02): mission §5.5
   and §5.7, `vocab-draft/SKILL.md`'s batch paragraph (slice 09's whole subject, replacing the sheet
   the renderer refuses on an unsealed deck), and the `skill_chain` ledger description applied by
   slice 09's audit — with `vocab-review`'s G4 routing naming `budget_unmeasured` as `vocab-restyle`'s
   and a rule line at G4 on a sealed deck as a defect. The presentation is: cards as text, per-card
   previews, provenance **reachable** before the sign-off; the sheet and its `fit_report.json` after
   the seal.
3. **The generated presentation.** A batch presentation is the stdout of
   `~/.hacf/vocabcard-hacf/bin/present_deck.py <deck.yaml>` run under the project venv — never text
   composed by a seat — and the `sha256` it prints is over `"\n".join(lines)` with no trailing newline.
   The auditor re-runs it over the committed deck and compares; the GRE deck's is `49d5a431…`, changed
   from `9156cdfc…` because seventeen cards moved. A presentation that cannot be regenerated is a
   defect, not a style.

**The close's carry-forward list.** Six items no slice owns, and the close records them rather than
fixing them:

| # | Item | Whose |
|---|---|---|
| 1 | The printed credit line's short form — `qitem-20270101074825-54edf5dd6394c7c3`. | a version that ships printed sheets |
| 2 | `definition_license` has no human-authored value (R-10) — `qitem-20270101035611-f1596fc91a2f6932`. | a schema change, not this mission |
| 3 | The seal does not enforce the rule order: measured, `approval_hash.py --write` seals a two-word definition and exits 0 — `qitem-20270101014346-49c08c983d3a8c94`. | v1.0.0's line |
| 4 | `split.floors` is pinned to `{"definition_chars": 1, "example_words": 4}` and does not disclose the four-word definition minimum (§5.12). | a later slice |
| 5 | The proof-ref tool gap: a ref minted by `hyper_spec.py proof --candidate-sha auto` holds no copy of the artifact it is for, because the snapshot precedes the write. Slices 03 and 08 minted a second ref that does hold it; the tool is unchanged. | the toolchain |
| 6 | **TJ's hold**: after v0.6.0 nothing ships — no tag, release push, publish, version bump or CHANGELOG entry for a version that does not exist — until TJ defines what sits between v0.6.0 and v1.0.0. | TJ |

Items 1–3 are the three parked debts, so the list above is the whole of what the final audit found
outside its own slice. Two things it also named are not carry-forwards: **the handoff's false claims**,
corrected at this close (lines 4, 7 and 8 of `docs/handoff/v0.6.0.md`, each now pointing at
`wordlists/README.md`), and **two answered owner rows**
(`qitem-20270101113313-e23e7351498fa0f6`, `qitem-20270101180247-7f36c197d2c53246`), which were still
`in-progress` when the audit named them and **were closed by the lead before this record was written** —
`done` / `no-follow-on` at `2027-01-01T18:15:33Z` for both, with their closure reasons recorded in their
resolutions: the GRE batch answer (`1. a`, executed at `7ec69be` and `1c57c95`) and the declined
punctuation variant. What the final audit named as outstanding is therefore recorded as done, so a reader
does not go looking for work that was finished before the close was written.

**Held.** `## [0.6.0]` is dated **2027-01-01**; **the tag is gated on v0.5.0's missing librarian report,
which is with TJ**, and cutting it stays the lead's. TJ's standing instruction — *"once v0.6.0 is
released hold further releases as I want to plan more versions between v0.6.0 and v1.0.0"* — is quoted
verbatim at the top of this file and binds everything that follows the release: v1.0.0 is not assumed to
be next, and the parked debts stay parked until a version exists to carry them.

## Lore capture

- replans: 9
  All nine are `spec-resolve`'s. Each names its slice and what it changed.
  - `91d389f` OPR.0.6.0.2 — the seventh skill file (`vocab-restyle`) into the inventory, requirement 3
    corrected for `cogent`'s absence from the index, requirement 12's `budget_unmeasured` routing moved
    to restyle.
  - `30e3178` OPR.0.6.0.3–08 — requirement 5 corrected: previews and reachable provenance before the
    sign-off, the sheet and `fit_report` after the seal (it had asked for a sheet the renderer refuses).
  - `0773e20` OPR.0.6.0.9 + 02 — the batch-sign-off paragraph given its own successor slice; slice 02's
    requirement 11 reverted to its audited text.
  - `b91fac8` OPR.0.6.0.3 — the presentation waiver recorded rather than boxes ticked for work the slice
    could not do.
  - `fcd5bb5` OPR.0.6.0.3 — the withdrawal reason corrected: the previews existed; the requirement to
    attach them did not.
  - `48c0ed0` OPR.0.6.0.7 — mission §5.7's order corrected (`validate → lint → seal` stopped at its
    second step on an unsealed deck).
  - `9862b33` OPR.0.6.0.8 — the batch presentation is `present_deck.py`'s stdout, never a seat's prose
    (added after the lead hand-typed a wrong card list).
  - `72343f5` OPR.0.6.0.7 — the same guard added to the slice that failed it, so the contract carries its
    own reason.
  - `630df84` OPR.0.6.0.7–08 + mission — the guard names its interpreter (`.venv/bin/python3`) and
    defines the hash (lines joined by newline, no trailing newline).
- stories: STORY-0015, STORY-0016, STORY-0017, STORY-0018, STORY-0019, STORY-0020, STORY-0021, STORY-0022, STORY-0023
  One per replan, in the order of the list above: `STORY-0015` is `91d389f`, `30e3178` → `0016`,
  `0773e20` → `0017`, `b91fac8` → `0018`, `fcd5bb5` → `0019`, `48c0ed0` → `0020`, `9862b33` → `0021`,
  `72343f5` → `0022`, `630df84` → `0023`. All PROPOSED; no seat approves lore.
