# PROOF - OPR.0.3.0.4 v0.3.0 attribution — the two dropped norm-table signals, recorded

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

Executed on 2026-12-31 from Start `087b3d20d763b50a59312827cb25008bd6371c0f` on `feature/v0.3.0`.
The slice ships no code: it records in `DATA_ATTRIBUTION.md` that Brysbaert 2014 (concreteness)
and SUBTLEX-US (dominance) are dropped because their licence could not be established, and that
Kuperman 2012 age-of-acquisition stays the single gated, unread signal. Its proof is therefore the
diff and the edited text; each command below was run in this round and its output is pasted.

| Proof item | Evidence |
|---|---|
| 1. `git diff --stat` names one file, small insertion, no deletions | Item 1 transcript: `1 file changed, 16 insertions(+)`, 0 deletions. |
| 2. The added paragraph pasted verbatim | Item 2 transcript: the `git diff` hunk. |
| 3. `git status --porcelain` names `DATA_ATTRIBUTION.md` and no other product path | Item 3 transcript: the only product path is `M DATA_ATTRIBUTION.md`; the rest are the slice's own process files. |
| 4. Existing `##` headings unchanged and in the same order | Item 4 transcript: `grep -n '^## '` before and after, and the diff between them. |

### Item 1 — `git diff --stat DATA_ATTRIBUTION.md`

```console
$ git diff --stat DATA_ATTRIBUTION.md
 DATA_ATTRIBUTION.md | 16 ++++++++++++++++
 1 file changed, 16 insertions(+)
exit: 0
```

### Item 2 — the added paragraph, verbatim

```console
$ git diff DATA_ATTRIBUTION.md
diff --git a/DATA_ATTRIBUTION.md b/DATA_ATTRIBUTION.md
index 698a371..0aa4a21 100644
--- a/DATA_ATTRIBUTION.md
+++ b/DATA_ATTRIBUTION.md
@@ -48,6 +48,22 @@ decks derived from them are committed, and those decks are `CC-BY-SA-4.0`, never
 - **Obligation:** attribute Wiktionary and its contributors on every derived deck, credit
   kaikki.org's extraction, and license the derived deck `CC-BY-SA-4.0` — never MIT.
 
+## Norm tables (considered and not adopted)
+
+- **Dropped:** Brysbaert 2014 (concreteness norms) and SUBTLEX-US (dominance norms) are dropped
+  from the VocabCard roadmap and out of the accepted signal set, because their licence could not
+  be established.
+- **Check:** **no licence statement was read for either source before the drop.** The reason for
+  the drop is that the licence could not be established, not that a read found it unsuitable.
+- **Remaining signal:** Kuperman 2012 age-of-acquisition (NoRaRe, CC-BY 4.0 by the recorded
+  check) is the single optional norm table. It is opt-in, unbuilt, and not read or shipped by
+  v0.3.0; no table file is committed. That licence is a recorded determination, not a read
+  performed for this file: when the table is built, its licence statement is read first and the
+  data second.
+- **Decision:** the repository owner's standing decision of 2026-12-31, carried to the resolve
+  seat by `orch-lead@vocabcard-hacf`, recorded in `missions/release-0.3.0/SPEC.md` — §1 (owner
+  standing decisions, item 2) and §5.6.
+
 ## What this repository holds
 
 | Material | Where | Licence |
exit: 0
```

### Item 3 — `git status --porcelain`

```console
$ git status --porcelain
 M DATA_ATTRIBUTION.md
 M missions/release-0.3.0/PROGRESS.md
 M missions/release-0.3.0/slices/04-attribution-norm-table-scope/PROOF.md
 M missions/release-0.3.0/slices/04-attribution-norm-table-scope/PROGRESS.md
 M missions/release-0.3.0/slices/04-attribution-norm-table-scope/SPEC.md
 M spec/compiled/architecture.yml
exit: 0
```

`DATA_ATTRIBUTION.md` is the only product path. The others are this slice's own process records —
the mission and slice `PROGRESS.md`, this `PROOF.md`, the slice `SPEC.md` as `hyper_spec.py
progress` rewrites it, and the ledger the updater marked — plus `missions/release-0.3.0/NOTES.md`
once the field note is written.

### Item 4 — the `##` headings, before and after

```console
$ grep -n '^## ' DATA_ATTRIBUTION.md     # before the edit
13:## Wiktionary (Wiktionary text)
22:## Open English WordNet
33:## Tatoeba
40:## kaikki.org / Wiktextract
51:## What this repository holds
exit: 0

$ grep -n '^## ' DATA_ATTRIBUTION.md     # after the edit
13:## Wiktionary (Wiktionary text)
22:## Open English WordNet
33:## Tatoeba
40:## kaikki.org / Wiktextract
51:## Norm tables (considered and not adopted)
67:## What this repository holds
exit: 0
```

The five headings the file already had are unchanged in text and in order; the one insertion
pushes `## What this repository holds` from line 51 to 67. No existing line was edited, reordered
or reflowed: the diff is 16 insertions and 0 deletions.

## Ledger

`python3 .agents/scripts/hyper_ledger.py ensure-node --from-spec <slice>/SPEC.md`
(`run=manual rc=0`): `ensure-node reuse_licensing: no change`. The node already lists
`DATA_ATTRIBUTION.md` in `files`, so the merge added nothing and dropped nothing.

`python3 .agents/scripts/hypergraph_updater.py --from-diff 087b3d2 --apply --slice OPR.0.3.0.4
--json` (`run=manual rc=0`): the mapped node is **`reuse_licensing`**, blast radius
`["reuse_licensing"]`, `lore_stale_candidates: []`. The `unmapped` paths are the mission and
slice `PROGRESS.md` and the slice `SPEC.md` — process artifacts, accepted as unmapped in writing,
as in every prior slice of this release. No node was invented to empty the list.

## Full check

The project's full suite, once at the end of the slice, through this host's heavy-job runner:

```console
$ python3 ~/.openrig/specs/vocabcard-hacf/bin/hacf-host.py job run --job v030-exec-04-full-pytest --ram-mb 2048 --wait-s 1800 -- uv run pytest
collected 158 items
157 passed, 1 skipped in 7.44s
```

`job=v030-exec-04-full-pytest rc=? at=2026-12-31T18:22:48Z` — the host runner logs no exit code,
so the job line prints `rc=?`; the observed exit was **0**. The suite touches no file this slice
changed, and no product file moved, so a documentation-only change could not alter its verdict.

## Artifacts

None yet. The C1 artifacts under `proof/` are written by `/hyper-audit` with `hyper_spec.py proof`;
this file carries the builder's transcripts, which are not C1 artifacts.
- proof/04-qa.md - qa PASS: The only product change in 087b3d2..42a4e01 is a 16-line insertion into DATA_ATTRIBUTION.md recording Brysbaert 2014 and SUBTLEX-US as dropped because their licence could not be established with no read claimed, Kuperman 2012 AoA opt-in and unread, citing mission SPEC §1 decision 2 and §5.6.

## Residue / caveats

- **One deliberate deviation, for the auditor to rule on.** The slice's mini-requirement 4 names
  the decision's provenance as `missions/release-0.3.0/SPEC.md` "§5.6, §5.12 D2". In the mission as
  committed, §5.12's `D2` column value is the trade-off group of **R-08** — the `example` term's
  print window — which records nothing about the norm tables. The decision is recorded in §1
  ("Owner decisions carried into this mission", standing decision **2**) and in **§5.6**. The
  paragraph cites those two and not §5.12 D2, because a citation to a passage that does not
  record the decision is the one thing an attribution file must not carry.
- No licence statement was read for Brysbaert 2014 or SUBTLEX-US in this round, and none is
  claimed; the section says the drop rests on the licence not being established. The Kuperman
  entry reproduces the mission's recorded determination and says in the file that it is not a read
  performed for this file.

## Licence gate

`uvx --from 'reuse[charset-normalizer]' reuse lint` — `run=manual rc=1`, the exit being the three
allow-listed unused licence texts (CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0), as every prior round.
Asserted on the summary and not on the exit:

- `Files with copyright information: 354 / 354`
- `Files with license information: 354 / 354`
- `Bad licenses: 0`, `Deprecated licenses: 0`, `Missing licenses: 0`, `Read errors: 0`,
  `Invalid SPDX License Expressions: 0`
- `grep -c "MISSING COPYRIGHT"` → **0**

Run B, taken after this section was written (`run=manual rc=1`, the same three unused texts):
the same six lines, `354 / 354` on both counts, and `grep -c "MISSING COPYRIGHT"` → **0** again.

The gate ran last, after this proof artifact was written, so its denominator is the tree this
slice actually leaves. It did not move from the committed 354/354 because this slice adds no file:
`DATA_ATTRIBUTION.md`, the slice's `SPEC.md`, `PROOF.md` and both `PROGRESS.md` files already
exist, and the scaffolded `PROOF.md` this round filled in was already being walked. Slice 02's
`087b3d2` raised the count from 353 to 354 for the one file it did add; here there is nothing new
to raise it, and the two runs recorded below both read full.
