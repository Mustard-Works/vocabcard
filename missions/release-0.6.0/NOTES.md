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
> `qitem-20270101110632-c9fc4943540ffa95`, **corrected at `qitem-20270101180025-ee72c6ea8f0147d5`**: that row's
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

**1. An over-claimed sentence (2026-12-31, before the draft).** The advisor wrote that shape A —
one shared per-band maximum with a floor under each field — "can never produce a three-word
definition beside a two-hundred-character example". The shape's definition floor is only
"non-empty", so the sentence was false when written. TJ chose shape A on the strength of it, which
made a false sentence the basis of a product decision. The draft PRD half-noticed: its §5.3 admitted
the pair while its §5.4 still sold the shape with the sentence.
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

## Lore capture

- replans: <filled by the lead at mission close>
- stories: <STORY ids proposed by the scribe, or none>
