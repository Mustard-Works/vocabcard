---
id: OPR.0.2.0.4
slice: 04-download
mission: release-0.2.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Add the explicit download mode to index_kaikki.py: one HTTPS-only, atomic, non-destructive archive fetch guarded by an explicit URL, with the structural test that proves nothing else opens a socket."
depends_on: [OPR.0.2.0.2]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: compiled
node_id: lexical_index
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py, tests/test_fetch_word.py]
hacf_oracle: [[uv, run, pytest, tests/test_fetch_word.py, "-k", "download or network"]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: Explicit download mode — the only network path

## Intent

Add `--download` to `index_kaikki.py`: one HTTPS-only, atomic, non-destructive archive fetch guarded by an explicit URL, with the structural test that proves nothing else in either script opens a socket.

## Covers

US9

## 1. The Confidence Mandate

**Score: 9/10.** The mode is small and fully specified: one URL argument, one destination, one atomic write. The only judgment call is that no URL is baked in (Q5) — a deliberate choice with its reason recorded — and the proof's structural test makes the "only network path" claim machine-checkable rather than asserted.

## Mini-requirements

1. `index_kaikki.py --download --url <https-url> --dest <dir> [--force]` fetches exactly one archive to `<dest>/<basename of the URL path>`; `--download` combined with `--input` or `--edition` exits 2.
2. A URL whose scheme is not `https` (including `http://`, `file://` and a scheme-less string) exits 2 before any network use and writes nothing.
3. The body is streamed to a `mkstemp` partial in `--dest` and published with `os.replace`; an existing destination is refused with exit 1 unless `--force`.
4. The request carries a 30-second timeout, exactly one retry and `User-Agent: VocabCard/0.2.0`; failures exit 1 with one stderr line.
5. A summary line reaches stderr with the final path, the byte count and the `sha256` of what arrived. The digest is recorded, never verified against an upstream constant — v0.2.0 has none.
6. No URL, hostname or digest is baked into the module.
7. A structural test parses both scripts with `ast` and asserts: `fetch_word.py` imports none of `socket`, `urllib`, `http` or `requests`; in `index_kaikki.py` every `urllib` reference sits inside `download()`; no module-level socket import exists in either file.
8. The build path imports nothing that opens a socket at module import time.

## 3. Implementation Plan (Task List)

- [ ] Add the `--download` argument group and the mutual-exclusion guard with the build flags.
- [ ] Write `download()`: scheme check, streamed copy to mkstemp, atomic replace, `--force` guard, timeout and single retry, UA header.
- [ ] Write the summary line with bytes and digest.
- [ ] Write case 21 (non-https, existing destination, structural no-network) in `tests/test_fetch_word.py`.
- [ ] Confirm no URL literal exists outside a test and the docstring's usage line.

## 4. The Negative Space (Constraints)

- **DO NOT** add a default URL, a host allow-list or a "download if missing" behaviour.
- **DO NOT** follow redirects to a non-https URL without re-checking the final scheme.
- **DO NOT** overwrite an existing file without `--force`, and do not leave a partial on failure.
- **DO NOT** call `read()` on the response body; stream in bounded chunks.
- **DO NOT** import a network module at module top level in `fetch_word.py` under any circumstance.
- **DO NOT** assert that the downloaded digest matches an upstream value; nothing verifies it in v0.2.0 and the record must say so.

## Proof contract

- [ ] `uv run pytest tests/test_fetch_word.py -k "download or network"` exits 0 (case 21).
- [ ] `--download --url http://example.invalid/x.jsonl.gz --dest <tmp>` exits 2 and `<tmp>` is empty.
- [ ] `--download` pointed at an existing destination without `--force` exits 1 and leaves the file byte-identical.
- [ ] The structural test reports that `fetch_word.py` imports no network module and that `urllib` occurs in `index_kaikki.py` only inside `download()`.
- [ ] `grep -rn "https\?://" plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py` shows no URL used as a value; the proof pastes the output.
- [ ] The module imports and `--help` exits 0 with no socket opened (the structural test covers this).

## Source material

- `missions/release-0.2.0/SPEC.md` §5.9, §5.13 (Q5 `input-delivery: "b"`, R-16)
- Person row `qitem-20261231070919-2a75362c8b16581c`, `input-delivery: "b"`

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- OPR.0.2.0.2
