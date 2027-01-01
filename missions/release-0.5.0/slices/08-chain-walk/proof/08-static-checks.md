---
slice: OPR.0.5.0.8
candidate_sha: da825bff79bdd9bf3705488e48342e61f19c1429
artifact_type: qa
verdict: PASS
money_evidence: "§5.10 checks 1–5 and 10 over all seven SKILL.md files: every
  frontmatter parses with its name matching the directory, five of the six step
  skills name exactly one successor and vocab-core names none, every cited flag is
  in that script's --help, the five render exit-1 lines match the source, both
  manifests parse, and git diff over scripts/schemas/templates is empty."
---

# OPR.0.5.0.8 — the §5.10 static checks, 1–5 and 10

Run from the project root:

$ .venv/bin/python ~/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/static_checks.py ea179c9

### Check 1 — frontmatter of all seven files

vocab-core     name=vocab-core     directory_matches=True description_len=247 -> OK
  description: The shared reference the VocabCard chain cites — the six scripts and their exact exit codes, the paths, how the index is built, the nine-row card mapping and what the product refuses. It is not a step; nothing invokes it and it names no successor.
vocab-draft    name=vocab-draft    directory_matches=True description_len=331 -> OK
  description: The human gate — weekly approval rounds that present each card with its nine provenance fields and the ranker's tie, edits to the definition and the example sentence only, one agent-drafted sentence written over a placeholder, and a seal permitted only by a validate.py run that ran and exited 0. Its one successor is vocab-review.
vocab-fetch    name=vocab-fetch    directory_matches=True description_len=296 -> OK
  description: The word-to-card build — one card per resolved word transcribed by the nine-row mapping, with the fetch document's provenance carried onto the card, a bounded placeholder for a word the fallback left exampleless, and two refusal classes each with its own remedy. Its one successor is vocab-draft.
vocab-new      name=vocab-new      directory_matches=True description_len=214 -> OK
  description: The intake that opens a deck — eight answers plus the stated header table, written as a deck.yaml header carrying all twelve required values and a words.txt. It runs no script, and its one successor is vocab-fetch.
vocab-render   name=vocab-render   directory_matches=True description_len=478 -> OK
  description: The print step — run `render_duplex.py` once, report the sheet count, the page size and the print instructions for the duplex PDF, and classify any exit 1 by two facts only, whether `fit_report.json` exists and the stderr line it printed, routing a fit failure to `vocab-draft`, a print block to `vocab-restyle`, and a missing browser or font to the operator. Carries the `dark` refusal at exit 2 with the HTML it leaves, and the `--preview N` path that informs and never gates.
vocab-restyle  name=vocab-restyle  directory_matches=True description_len=592 -> OK
  description: The print-only step — change one or more of the deck's five `print` keys (`page_size`, `grid`, `cards_per_page`, `type_scale`, `theme`) and nothing else, preview the worst-looking card with `render_duplex.py <deck> --out build/ --preview N` before any full render, and re-enter `vocab-review` and then `vocab-render` because a new grid changes the fit and the per-week page arithmetic. States that a restyle needs no re-approval, because the seal covers ten text and provenance fields none of which this skill touches, and that a print-block refusal returns here rather than to `vocab-draft`.
vocab-review   name=vocab-review   directory_matches=True description_len=333 -> OK
  description: The two-script gate — validate.py, then lint.py --strict, a report and a route, never a repair. Schema and lint checking with no edits, every diagnostic routed by field class to the skill that owns it, warnings presented as a G4 decision, and exit 3 read as a normal end state rather than a pass. Its one successor is `vocab-render`.

### Check 2 — next-skill handoff

vocab-core     skill_successors_named=[]
vocab-new      skill_successors_named=['vocab-fetch']
vocab-fetch    skill_successors_named=['vocab-draft']
vocab-draft    skill_successors_named=['vocab-review']
vocab-review   skill_successors_named=['vocab-render']
vocab-render   skill_successors_named=[]
vocab-restyle  skill_successors_named=['vocab-review']

vocab-core says it is not a step: True
vocab-core says it names no successor: True
vocab-render says its success hands the PDF to the person: True

READ THIS WITH THE MISSION'S OWN CHAIN TABLE (§4):
  row 5, vocab-render, Hands to: 'the user (print) / vocab-draft or vocab-restyle (refusal)'
  row 6, vocab-restyle, Hands to: 'vocab-review, then back here'
  So five of the six step skills name exactly one *skill* successor, and
  vocab-render's terminal handoff is the person who prints. §5.10 check 2
  and US8 say 'each of the six step skills names exactly one successor'.

### Check 3 — script coverage and the five exit-1 lines

scripts named by the chain: ['approval_hash', 'disambiguate', 'fetch_word', 'index_kaikki', 'lint', 'render_duplex', 'validate']
named but absent at scripts/: none

fetch_word     cites ['--word', '--db', '--edition', '--limit', '--index-digest']
               all in --help: True
disambiguate   cites ['--fetch', '--grade-band', '--strict-edition', '--allow-flagged']
               all in --help: True
validate       cites ['--schema']
               all in --help: True
lint           cites ['--allow-draft', '--strict']
               all in --help: True
approval_hash  cites ['--write', '--re-approve']
               all in --help: True
render_duplex  cites ['--out', '--preview', '--chromium']
               all in --help: True
index_kaikki   cites ['--input', '--edition', '--dump-date', '--out', '--words', '--tatoeba', '--tatoeba-version', '--oewn', '--oewn-version', '--exclude-words', '--download', '--download-to', '--force']
               all in --help: True

the five render_duplex.py exit-1 causes, checked against the source:
  present=True   card {number} has an empty example_sentence
  present=True   card {card.get('n')} is not approved (approval_hash is null); 
  present=True   print.cards_per_page {cards_per_page} exceeds the {columns}x{rows} grid 
  present=True   no Chromium build under {cache}; pass --chromium <path> or set 
  present=True   font face "{family}" {weight} {style} did not load (status: {state}); src {src}
  5th cause (pass: false) has no line of its own; source returns '0 if report["pass"] else 1' present=True

### Check 4 — exit-code agreement with §5.1 and §5.7

fetch_word.py      §5.1: 0 read (incl. found: false); 1 four failure classes; 2 usage
                   vocab-core §1 row carries every code: True
disambiguate.py    §5.1: 0 ranked; 1 refusal or input failure; 2 misuse
                   vocab-core §1 row carries every code: True
validate.py        §5.1: 0 valid; 1 errors; 2 usage
                   vocab-core §1 row carries every code: True
lint.py            §5.1: 0 clean or warnings; 1 errors; 3 warnings only under --strict; 2 usage
                   vocab-core §1 row carries every code: True
approval_hash.py   §5.1: 0 sealed/matched; 1 mismatch or malformed card; 2 usage
                   vocab-core §1 row carries every code: True
render_duplex.py   §5.1: 0 printed and pass; 1 five causes; 2 usage incl. the dark refusal
                   vocab-core §1 row carries every code: True

measured on this host (from the walk's transcript):
  fetch_word.py      observed exits ['0']
  disambiguate.py    observed exits ['0']
  validate.py        observed exits ['0', '1']
  lint.py            observed exits ['0', '1', '3']
  approval_hash.py   observed exits ['0', '1', '2']
  render_duplex.py   observed exits ['0', '1', '2']

### Check 5 — manifest

plugins/vocabcard/.claude-plugin/plugin.json: parses, keys=['author', 'description', 'license', 'name', 'version']
.claude-plugin/marketplace.json: parses, keys=['description', 'name', 'owner', 'plugins']
skills/ directories: 7 -> ['vocab-core', 'vocab-draft', 'vocab-fetch', 'vocab-new', 'vocab-render', 'vocab-restyle', 'vocab-review']

### Check 10 — no product drift

$ git diff --stat ea179c9 -- plugins/vocabcard/skills/vocab-core/scripts plugins/vocabcard/skills/vocab-core/schemas plugins/vocabcard/skills/vocab-core/templates
(empty)
rc=0

