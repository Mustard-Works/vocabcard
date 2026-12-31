# PROOF - OPR.0.2.0.6 Fail-closed proof gate and the licence-cleared real-data run

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

Range: `3aacd3e` (Start, the close-out of `OPR.0.2.0.7`) to `505092b` (this slice's one builder
commit) on `feature/v0.2.0`.

`tests/test_fetch_word.py` gains case 22, the 20-word gate over a real Simple English index, and
the separate regression that the proof profile fails rather than skips with no index. The gate is
bound to the artefact it claims to come from: every `sources` row's `origin` must exist and hash
to the row's `sha256` and match its `bytes`; the kaikki dump row must be at least 1,000,000 bytes;
the index must hold at least 10,000 senses and 1,000 distinct words; and each fetch's
`--index-digest` must equal the file's own hash. `VOCABCARD_GROUND_TRUTH` names a JSON object of
word to gloss substring whose every entry must be found in the fetched candidate set.

**How the evidence was produced.** Every heavy command ran through this machine's host runner
(`/Users/graypouponmustard/.openrig/specs/vocabcard-hacf/bin/hacf-host.py job run --job <name>`).
The host runner records no exit code, so every `rc=` below is the exit status observed at the call
site, cited beside its `job=` line; the `job=` lines print `rc=?`.

**The real inputs, re-hashed by the audit from the staged files themselves** (not copied from the
builder's report). `shasum -a 256` and `stat -f %z` over the three staged archives, `run=manual`:

| file | bytes | sha256 |
|---|---|---|
| `~/.hacf/vocabcard-hacf/data/downloads/simple-extract.jsonl.gz` (dump date 2026-12-31) | 4,726,754 | `79afd871e342db3b87c3f2044ed21efa312e4c4ee006814b57c4cf4536ef70a1` |
| `…/sentences_CC0.tar.bz2` | 7,964,014 | `e3d9c1a27edafe352f4692ec3c58802b09723aaf7585b952f5e3582c6b15e2a9` |
| `…/english-wordnet-2026-json.zip` | 9,392,609 | `126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597` |

The index the gate consumed is `.cache/index.sqlite` (gitignored): 83,456,000 bytes, sha256
`76fc182365e3bfdd62017e4ec6458f42678eb67f2d596cd9644da821ece0b147`. Its three `sources` rows
carry `origin` paths that are exactly the three staged archives, and each row's `sha256` and
`bytes` equal what those files hash to and measure now, so the index on disk is the one built
from those bytes. `senses = 73,204` over `53,891` distinct words.

The build summary from this run (`.cache` is not committed; the line is reproduced from the build
the builder ran at 09:00Z, and it names the index sha256 on disk):

```
index_kaikki.py: preflight free_bytes=82453856256 required_bytes=277888964
index_kaikki.py: senses=73204 skipped_no_gloss=8 examples[tatoeba]=203625 examples[oewn]=229512 oewn_documents[synset]=53 oewn_documents[entries]=27 oewn_documents[frames]=1 skipped_lines=0 elapsed=6.1s peak_rss=81MiB index_bytes=83456000 sha256=76fc182365e3bfdd62017e4ec6458f42678eb67f2d596cd9644da821ece0b147
```

**Proof contract, item by item.** The boxes are left unticked: this dispatch forbids editing
`SPEC.md`, and each item is mapped here to the artifact instead.

1. `uv run pytest tests/test_fetch_word.py` with no environment (`job=audit-0206-default
   rc=? at=2026-12-31T09:03:36Z`, observed `rc=0`) — `59 passed, 1 skipped`; the skip names case
   22's reason and the kaikki dump row.
2. `env -u VOCABCARD_INDEX VOCABCARD_PROOF=1 uv run pytest tests/test_fetch_word.py`
   (`job=audit-0206-failclosed rc=? at=2026-12-31T09:03:42Z`, observed `rc=1`) — `1 failed, 59
   passed`; case 22 fails naming `VOCABCARD_INDEX`, never skips, and
   `test_gate_case_22_proof_profile_fails_without_an_index` asserts that in a subprocess.
3. `VOCABCARD_PROOF=1 VOCABCARD_INDEX=.cache/index.sqlite VOCABCARD_GROUND_TRUTH=<file> uv run
   pytest tests/test_fetch_word.py` (`job=audit-0206-realgate rc=? at=2026-12-31T09:03:49Z`,
   observed `rc=0`) — `60 passed` against the real index.
4. The dump `sha256` and date, the index `sha256`, both commands, peak RSS (48,922,624 B = 46.7
   MiB, `job=audit-0206-gate-rss`, observed `rc=0`), and the full 20-word JSON output are in
   `proof/06-qa.md`.
5. Six ground-truth substrings hand-read from the dump at review time are found by the fetch; the
   dump gloss and the emitted gloss are pasted together in `proof/06-qa.md`. A deliberately false
   substring makes the gate fail (`1 failed, 59 passed`), and a ground-truth path under `tests/`
   is refused.
6. `git status --porcelain` after every run prints nothing, and `git check-ignore -v
   .cache/index.sqlite` matches `.gitignore:21:.cache/`; `git ls-files .cache` is empty.
7. The build summary line above is pasted with `senses=73204` and `skipped_no_gloss=8` non-zero.

## Artifacts

- proof/06-qa.md - qa PASS: All eight mini-requirements and seven proof items re-run independently on 3aacd3e..505092b: the gate fails closed with no index (rc 1, 1 failed) and passes on the real index (rc 0, 60 passed, peak 46.7 MiB); a rebuild from the three staged archives reproduces the index byte for byte (sha256 76fc1823...0b147); attacks A-D and a false ground truth all fail, and a fabricated index that copies the real sources rows and clears the floors passes (named as the gate boundary); six glosses re-read from the dump; licence gate 306/306 before this artifact and 307/307 after it, no MISSING section in either; ledger reconciled to lexical_index, lexical_contract_tests named owed.

## Residue / caveats

- **The gate is a floor, not a proof of origin.** It refuses a tiny fixture, a doctored `sources`
  row, a stale source digest and a stub. It cannot tell an index built by the documented command
  from one assembled by copying the real `sources` rows and the 20 words' sense rows out of a real
  index and padding past the two floors: that construction passes (`60 passed`, `rc=0`). The gate
  bounds the claim; the build log and the ledger's recorded digests are what carry the rest.
- **The ground-truth guard's envelope differs from mini-requirement 5 in both directions.** It
  accepts a ground-truth file anywhere in the repository outside `tests/` (an in-repo path at the
  repository root passes), while the slice says the file lives outside the repository; and it
  refuses `tests/fixtures/` outright, including a person-promoted file the slice would allow.
  Neither weakens this run's evidence — the file used is at `~/.hacf/…/ground-truth.json` — but
  the guard is not the sentence's exact shape.
- The 20-word JSON in `proof/06-qa.md` is the audit's own fetch, not the builder's; the two files
  are byte-identical (sha256 `edad5165179e6ce7639a58428ea84bbfd5b4ac8a65b71559d5eb198b792132a5`).
- The gate consumes the both-supplement build, so every input it reads has a recorded digest;
  mini-requirement 6 asks only for the dump.
- `lexical_contract_tests` was created by `ensure-node` but owns no file — see `proof/06-qa.md`,
  "Ledger reconciliation". It is named owed, not silently left.
