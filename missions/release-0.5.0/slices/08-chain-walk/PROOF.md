# PROOF - OPR.0.5.0.8 v0.5.0 chain walk — the version's only end-to-end proof

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

The seven skills of v0.5.0 are a chain, not seven documents. Every command below was executed on
`feature/v0.5.0` from `Start` `ea179c943b9317c425b0f722e970dccab347edca`, against the real index
`.cache/index.sqlite`, built from the staged dump whose fetch document reports
`sha256 79afd871e342db3b87c3f2044ed21efa312e4c4ee006814b57c4cf4536ef70a1`. The full transcript, one
block per executed command with its own streams and exit code, is `proof/08-walk.md`; the static
checks are `proof/08-static-checks.md`.

| §5.10 check | The contract item | Where it is answered |
|---|---|---|
| 1 | Seven frontmatter blocks, parsed `name` matching the directory, non-empty `description` | §1 below, `proof/08-static-checks.md` Check 1 |
| 2 | Each of the six step skills names exactly one successor; `vocab-core` names none | §2 below — **with one deviation for the auditor: `vocab-render` names the person, not a skill** |
| 3 | Every script exists at the path given; every flag appears in its `--help`; the five exit-1 lines are quoted from source | §3 below, `proof/08-static-checks.md` Check 3 |
| 4 | The codes the skills cite match §5.1 and §5.7 | §4 below, `proof/08-static-checks.md` Check 4 |
| 5 | `plugin.json` and `marketplace.json` parse; seven `skills/` directories | §5 below |
| 6 | The walk: three `k-2` words, one exampleless, `new → fetch → draft → review → render`, recorded | §6 below, `proof/08-walk.md` Steps 0–8 |
| 7 | The placeholder gate, pasted rather than asserted | §7 below, `proof/08-walk.md` Steps 4–5 |
| 8 | The refusal walk: dark, over-long, print block | §8 below, `proof/08-walk.md` Step 9 |
| 9 | The re-seal walk | §9 below, `proof/08-walk.md` Step 10 |
| 10 | No product drift | §10 below, `proof/08-walk.md` Step 11 |

The deck's three words are `apple`, `river` and `beaver`. `beaver` is the exampleless one: the index's
only other candidate is content-flagged, and the selected candidate carries `"example": null` with
`"needs_agent_draft": true`, so the placeholder path is exercised end to end rather than argued
(`proof/08-walk.md`, Step 2, `fetch-beaver` and `rank-beaver`).

## 1. The seven frontmatter blocks (check 1)

Parsed from each `SKILL.md`; every `name` matches its directory and every `description` is non-empty.

| directory | `name` | match | `description` length |
|---|---|---|---|
| `vocab-core` | `vocab-core` | yes | 247 |
| `vocab-draft` | `vocab-draft` | yes | 331 |
| `vocab-fetch` | `vocab-fetch` | yes | 296 |
| `vocab-new` | `vocab-new` | yes | 214 |
| `vocab-render` | `vocab-render` | yes | 478 |
| `vocab-restyle` | `vocab-restyle` | yes | 592 |
| `vocab-review` | `vocab-review` | yes | 333 |

The parsed descriptions, verbatim:

```text
vocab-core     The shared reference the VocabCard chain cites — the six scripts and their exact
               exit codes, the paths, how the index is built, the nine-row card mapping and what
               the product refuses. It is not a step; nothing invokes it and it names no successor.
vocab-new      The intake that opens a deck — eight answers plus the stated header table, written
               as a deck.yaml header carrying all twelve required values and a words.txt. It runs
               no script, and its one successor is vocab-fetch.
vocab-fetch    The word-to-card build — one card per resolved word transcribed by the nine-row
               mapping, with the fetch document's provenance carried onto the card, a bounded
               placeholder for a word the fallback left exampleless, and two refusal classes each
               with its own remedy. Its one successor is vocab-draft.
vocab-draft    The human gate — weekly approval rounds that present each card with its nine
               provenance fields and the ranker's tie, edits to the definition and the example
               sentence only, one agent-drafted sentence written over a placeholder, and a seal
               permitted only by a validate.py run that ran and exited 0. Its one successor is
               vocab-review.
vocab-review   The two-script gate — validate.py, then lint.py --strict, a report and a route,
               never a repair. Schema and lint checking with no edits, every diagnostic routed by
               field class to the skill that owns it, warnings presented as a G4 decision, and exit
               3 read as a normal end state rather than a pass. Its one successor is `vocab-render`.
vocab-render   The print step — run `render_duplex.py` once, report the sheet count, the page size
               and the print instructions for the duplex PDF, and classify any exit 1 by two facts
               only, whether `fit_report.json` exists and the stderr line it printed, routing a fit
               failure to `vocab-draft`, a print block to `vocab-restyle`, and a missing browser or
               font to the operator. Carries the `dark` refusal at exit 2 with the HTML it leaves,
               and the `--preview N` path that informs and never gates.
vocab-restyle  The print-only step — change one or more of the deck's five `print` keys
               (`page_size`, `grid`, `cards_per_page`, `type_scale`, `theme`) and nothing else,
               preview the worst-looking card with `render_duplex.py <deck> --out build/ --preview N`
               before any full render, and re-enter `vocab-review` and then `vocab-render` because a
               new grid changes the fit and the per-week page arithmetic. States that a restyle
               needs no re-approval, because the seal covers ten text and provenance fields none of
               which this skill touches, and that a print-block refusal returns here rather than to
               `vocab-draft`.
```

## 2. The next-skill handoff (check 2) — and the one deviation

```
vocab-core     skill_successors_named=[]              (and it says both "This is not a step" and "names no successor": True)
vocab-new      skill_successors_named=['vocab-fetch']
vocab-fetch    skill_successors_named=['vocab-draft']
vocab-draft    skill_successors_named=['vocab-review']
vocab-review   skill_successors_named=['vocab-render']
vocab-render   skill_successors_named=[]              (its terminal handoff is the person who prints)
vocab-restyle  skill_successors_named=['vocab-review']
```

**Deviation for the auditor to rule on.** §5.10 check 2 and US8 say *each of the six step skills
names exactly one successor*. Measured, five of the six name exactly one **skill** successor;
`vocab-render` names none, because its success is terminal. The skill says so in its own words
(`vocab-render/SKILL.md:19`):

```text
**Success is not a successor skill.** A clean run hands the PDF to the person to print.
```

and the mission's own chain table (§4, row 5) says the same thing — `vocab-render`, *Hands to*:
"the user (print) / `vocab-draft` or `vocab-restyle` (refusal)". So the check as worded and the
mission's own table cannot both be satisfied without inventing a successor for the last step. I
built no skill to satisfy the check. The product is unchanged; the two prose lines are the finding.

## 3. Script and flag coverage (check 3)

```
scripts named by the chain: ['approval_hash', 'disambiguate', 'fetch_word', 'index_kaikki',
                             'lint', 'render_duplex', 'validate']
named but absent at scripts/: none

fetch_word     cites ['--word', '--db', '--edition', '--limit', '--index-digest']   all in --help: True
disambiguate   cites ['--fetch', '--grade-band', '--strict-edition', '--allow-flagged']  all in --help: True
validate       cites ['--schema']                                    all in --help: True
lint           cites ['--allow-draft', '--strict']                  all in --help: True
approval_hash  cites ['--write', '--re-approve']                    all in --help: True
render_duplex  cites ['--out', '--preview', '--chromium']           all in --help: True
index_kaikki   cites ['--input', '--edition', '--dump-date', '--out', '--words', '--tatoeba',
                      '--tatoeba-version', '--oewn', '--oewn-version', '--exclude-words',
                      '--download', '--download-to', '--force']     all in --help: True
```

The five `render_duplex.py` exit-1 lines, each found verbatim in the source (`grep`ed from
`plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py`, `present=True` for all five):

```text
card {number} has an empty example_sentence                                             (:250)
card {card.get('n')} is not approved (approval_hash is null); … use --preview {n} …      (:259)
print.cards_per_page {cards_per_page} exceeds the {columns}x{rows} grid capacity of {capacity}  (:280)
no Chromium build under {cache}; pass --chromium <path> or set $PLAYWRIGHT_CHROMIUM …   (:613)
font face "{family}" {weight} {style} did not load (status: {state}); src {src}         (:720)
```

The fifth cause (`pass: false`) has no line of its own; the source returns
`0 if report["pass"] else 1`, and the artefact is `fit_report.json`.

## 4. Exit-code agreement (check 4)

`vocab-core` §1 carries every code §5.1 gives, for all six scripts (`True` on each row), and the walk
observed each of them on this host:

| script | §5.1 codes | observed in the walk |
|---|---|---|
| `fetch_word.py` | 0 / 1 / 2 | 0 |
| `disambiguate.py` | 0 / 1 / 2 | 0 |
| `validate.py` | 0 / 1 / 2 | 0, 1 |
| `lint.py` | 0 / 1 / **3** / 2 | 0, 1, **3** |
| `approval_hash.py` | 0 / 1 / 2 | 0, 1, 2 |
| `render_duplex.py` | 0 / 1 / 2 (2 includes the dark refusal) | 0, 1, **2** |

## 5. Manifest (check 5)

```text
plugins/vocabcard/.claude-plugin/plugin.json: parses, keys=['author', 'description', 'license', 'name', 'version']
.claude-plugin/marketplace.json: parses, keys=['description', 'name', 'owner', 'plugins']
skills/ directories: 7 -> ['vocab-core', 'vocab-draft', 'vocab-fetch', 'vocab-new', 'vocab-render', 'vocab-restyle', 'vocab-review']
```

## 6. The walk (check 6) — the deck, every exit code, the print

The intake's header (`vocab-new`, no script runs), the fetch deck with its placeholder, and the
drafted, sealed deck are pasted in `proof/08-walk.md` Steps 0, 3 and 6. The deck this proof hands on
is three cards, all in week 1 at `cards_per_page: 4`, with card 3 carrying the agent-drafted example
and its `agent_draft` provenance:

```yaml
- n: 3
  week: 1
  word: beaver
  part_of_speech: noun
  definition: A beaver is an animal that lives near water and has a wide flat tail
    and webbed feet.
  example_sentence: The beaver built a dam across the stream.
  approval_hash: f25eded539833e3ec9de1b18e061b49d1358fd92097204c47158404b5e9af19d
  provenance:
    definition_source: kaikki.org Wiktextract (simple-enwiktionary)
    definition_dump_date: '2026-12-31'
    definition_url: https://en.wiktionary.org/wiki/beaver
    definition_license: CC-BY-SA-4.0
    example_source: agent_draft
    example_id: null
    example_license: CC-BY-SA-4.0
    modified: false
    modifications: ''
```

The exit codes in order, each with the output it produced:

```text
vocab-new    header-only.yaml → validate.py rc=1  "cards: [] should be non-empty"
                               lint.py     rc=0  (silent: it reads a deck the validator accepted)
vocab-fetch  fetch_word.py apple  rc=0  fetch_word.py river  rc=0  fetch_word.py beaver rc=0
             disambiguate.py      apple rc=0  ("apple: top score 10 ties candidates 0, 1")
                                  river rc=0  ("river: top score 10 ties candidates 0, 1")
                                  beaver rc=0 (no line; candidate 1 excluded, content:sexual)
vocab-draft  validate.py rc=0 (no output) → the seal is permitted
             approval_hash.py --write rc=0
               card 1: stamped 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20
               card 2: stamped 61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08
               card 3: stamped f25eded539833e3ec9de1b18e061b49d1358fd92097204c47158404b5e9af19d
vocab-review validate.py rc=0 (no output)
             lint.py --strict rc=3
               warning: week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4 (page_fill)
             G4 accepted → lint.py (no --strict) rc=0, the same warning printed
vocab-render render_duplex.py --out build/ rc=0
             render_duplex.py: wrote walk-sealed.pdf, walk-sealed.html, fit_report.json;
               pass=true max_overflow_px=0 colophon_overflow_px=0 colophon_clearance_in=0.3255
```

The report and the PDF:

```text
fit_report.json: pass true · sheets 1 · pages 2 · page_size letter · grid 2x2 · cards_per_page 4
                 type_scale extra-large · theme color · max_overflow_px 0 · colophon_overflow_px 0
                 colophon_clearance_in 0.3255 (floor 0.2)
                 cards: n=1 overflow_px=0 · n=2 overflow_px=0 · n=3 overflow_px=0
                 browser build 1223 · Google Chrome for Testing 148.0.7778.96
                 four font digests recorded (atkinson-bold, atkinson-regular,
                 source-serif-italic, source-serif-roman)
PDF: 2 pages (/Type /Page count 2), MediaBox [0 0 612 792], 75,209 bytes
```

`pages = 2` is even by construction — a sheet is two pages — and `pass: true` with
`max_overflow_px: 0` is what the exit 0 means. **Print instructions:** double-sided, flip on the long
edge, 100% / actual size, and cut on the dashed lines; the colophon band at the foot is not cut.

## 7. The placeholder gate (check 7) — pasted, not asserted

*(In §7–§9 the deck paths below are written relative to the walk directory for readability; the
verbatim commands with their absolute paths, and every stream, are in `proof/08-walk.md` Steps 4–10.)*

Measured on the deck `vocab-fetch` writes, card 3's `example_sentence` empty and
`example_source: agent_draft` (`proof/08-walk.md`, Step 4):

```text
$ validate.py placeholder-deck.yaml
cards[2].example_sentence: '' should be non-empty                          rc=1

$ lint.py placeholder-deck.yaml
cards[0].approval_hash: not approved
cards[1].approval_hash: not approved
cards[2].approval_hash: not approved
warning: cards[2].provenance.example_source: agent_draft, not yet approved
warning: week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4 (page_fill)   rc=1

$ lint.py placeholder-deck.yaml --allow-draft
warning: cards[2].provenance.example_source: agent_draft, not yet approved
warning: week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4 (page_fill)   rc=0
   → the linter never names the field; its error is the absent seal

$ render_duplex.py placeholder-deck.yaml --out build-placeholder/
render_duplex.py: card 3 has an empty example_sentence                     rc=1
   → refused at require_cards, one check before require_approved;
     build-placeholder/ does not exist
```

**The seal is refused by `vocab-draft`'s gate.** The validator's run above exited 1, so the gate
withholds the seal and `approval_hash.py --write` is **not run** on this deck: its invocation has no
exit code, because it never happened. That is what "refuse" means here.

**The gap, shown.** Called directly, with no gate in front of it, the seal accepts the deck the
validator rejects (on a copy, `gap-stamped.yaml`):

```text
$ approval_hash.py --write gap-stamped.yaml
card 1: stamped 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20
card 2: stamped 61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08
card 3: stamped 91a7d1f7ccb3cd59e33c2a808eacbe9ef2222e98dc6179557e62744c6bda2efd   rc=0

$ validate.py gap-stamped.yaml
cards[2].example_sentence: '' should be non-empty                          rc=1
```

**The seal is stamped only because `validate` ran and exited 0.** After draft's round wrote the
sentence over the placeholder, `validate.py` exited **0** producing no output, and only then did
`approval_hash.py --write` run and exit **0** (Step 6). Card 3's stamped hash changes with the text —
`91a7d1f7…` for the empty example above, `f25eded5…` for the drafted sentence — which is the seal
doing its job and also the proof that the empty-example stamp was over text nobody could print.

**The gate's fail-closed path**, measured on a path that does not exist:

```text
$ validate.py .../walk/no-such-deck.yaml
(document): cannot read deck /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/no-such-deck.yaml: No such file or directory   rc=1
→ no exit 0, so no seal; the validator produced no verdict on a deck.
```

## 8. The refusal walk (check 8)

Each of the three travelled from the artefact the classifier reads, and each was run
(`proof/08-walk.md`, Step 9).

```text
$ render_duplex.py dark.yaml --out build-dark/
render_duplex.py: deck theme "dark" is screen-only; print themes are color and mono;
  use --preview <n> for a dark card                                          rc=2
build-dark/ after the run: dark.html
→ the one line, and the HTML written before it. No PDF, no report.
$ render_duplex.py dark.yaml --out build-dark-preview/ --preview 1
{"back_col": 1, "back_row": 0, "col": 0, "definition_chars": 48, "example_chars": 27,
 "n": 1, "overflow_px": 0, "row": 0, "sheet": 1, "split_violations": []}
render_duplex.py: wrote preview-card-1.png; overflow_px=0 (a preview is the diagnostic path,
  not the gate)                                                             rc=0
→ the only path that renders a dark card.
```

```text
$ render_duplex.py overlong.yaml --out build-overlong/       # card 2's definition 417 chars
render_duplex.py: wrote overlong.pdf, overlong.html, fit_report.json; pass=false
  max_overflow_px=60 colophon_overflow_px=0 colophon_clearance_in=0.3255    rc=1
stderr: (empty — 0 bytes)
fit_report.json: pass false · max_overflow_px 60 · sheets 1
                 card 1 overflow_px 0 · card 2 overflow_px 60 (definition_chars 417) · card 3 0
→ two facts: the report exists, and there is no line. Row 5: card 2 — overflow_px 60,
  routed to vocab-draft with the report. Not "try smaller type".
```

```text
$ render_duplex.py printblock.yaml --out build-printblock/   # grid 2x2, cards_per_page 8
render_duplex.py: print.cards_per_page 8 exceeds the 2x2 grid capacity of 4  rc=1
stdout empty; build-printblock/ does not exist.
→ row 2: the print block, routed to vocab-restyle.

$ validate.py printblock.yaml                                # the same defect, one step earlier
print.cards_per_page: 8 exceeds the 2x2 grid capacity of 4 (cards_per_page_within_grid_capacity)  rc=1
```

No refusal was routed to "the user is told", and no card was edited to make a refusal go away.

## 9. The re-seal walk (check 9)

Card 2's definition edited on the sealed deck, `A channel of water.` → `A large natural stream of
water.` (`proof/08-walk.md`, Step 10):

```text
$ validate.py reseal-deck.yaml
(no output)                                                                rc=0
→ text is not the schema's business until it is missing, so the validator passes.

sha256 before --write: 3bbfdd8fa1be1f67f6477d0fbae033d49600b496f05bfc157fc815f8c943306c
$ approval_hash.py --write reseal-deck.yaml
card 1: 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20 match
card 2: 09183fb0991bec0988c7bc9e0c69c461507aecafadd7c65f221b44bb7f59620f MISMATCH
card 3: f25eded539833e3ec9de1b18e061b49d1358fd92097204c47158404b5e9af19d match   rc=1
sha256 after  --write: 3bbfdd8fa1be1f67f6477d0fbae033d49600b496f05bfc157fc815f8c943306c
→ byte-for-byte unchanged: identical. Plain --write refuses the edited card and writes nothing.

G3 sign-off: the new text was shown to the human, who signed off the new definition
(a recorded input of this walk — the seat is unattended and holds no person at a terminal).

$ approval_hash.py --write --re-approve reseal-deck.yaml
card 1: … match · card 2: … MISMATCH · card 3: … match                      rc=0
card 2: re-approved 61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08 -> 09183fb0991bec0988c7bc9e0c69c461507aecafadd7c65f221b44bb7f59620f

$ approval_hash.py --re-approve reseal-deck.yaml
approval_hash: --re-approve requires --write                                rc=2
→ the flags never travel apart, by accident.
```

The stdout block still reads `MISMATCH` because stdout is the state **before** writing; the stderr
`re-approved` line is what changed.

## 10. No product drift (check 10)

```text
$ git diff --stat ea179c9 -- plugins/vocabcard/skills/vocab-core/scripts \
                            plugins/vocabcard/skills/vocab-core/schemas \
                            plugins/vocabcard/skills/vocab-core/templates
(empty)
rc=0
```

The walk changed no product file. Its decks, PDFs and build directories live under
`~/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/`, outside the repository.

## Artifacts

- `proof/08-walk.md` — the chain walk, verbatim: every command, its stdout, its stderr and its exit
  code, generated by `~/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/walk.sh` (re-runnable against
  this commit), not copied by hand.
- `proof/08-static-checks.md` — the output of
  `~/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/static_checks.py ea179c9`: §5.10 checks 1–5 and 10.
- proof/08-qa.md - qa PASS: The chain walks end to end: an independent re-run reproduces all 30 exit codes, the three seal hashes, the fit report and the PDF MediaBox, and the refusals and seal gate were taken for real.
- proof/08-licence.md - qa PASS: Licence gate: 494/494 files carry both SPDX fields, no MISSING COPYRIGHT section, only the three allow-listed texts unused; exit 1 is the amended gate, read from the counts.

## Residue / caveats

- **`vocab-render` names no skill successor** (§2). §5.10 check 2 / US8 say each of the six step
  skills names exactly one; the mission's own chain table (§4 row 5) says render hands to the user to
  print, and the skill says "Success is not a successor skill." I did not invent a successor to make
  the check read green; the two prose lines are the finding, for the auditor and resolve to rule on.
- **The walk's G3 and G4 decisions are recorded inputs, not live ones.** This seat is unattended: no
  person was at a terminal. The sign-offs (card 1 and 2 unchanged, the drafted sentence for card 3;
  the page-fill warning accepted and re-run without `--strict`) are the walk's stated human decisions,
  and the script runs around them are real.
- **The seal does not validate**, and this proof shows it rather than hides it (§7): it stamps the
  placeholder and exits 0. The gate that keeps a placeholder off paper is `vocab-draft`'s prose plus
  `validate.py`; the structural fix is owed and carried by queue row
  `qitem-20270101014346-49c08c983d3a8c94`.
- **Definition length is OPEN.** No length rule was invented and none was needed: the over-long card
  was refused by the fit gate, and the route back was `vocab-draft`, not a smaller type scale.
- **The audit's own C1 artifact is not here.** `artifact_type: qa` against the build commit is the
  audit seat's to write with `hyper_spec.py proof`; this file and `proof/08-walk.md` are the walk's
  transcript, which is the product this slice was asked for.
