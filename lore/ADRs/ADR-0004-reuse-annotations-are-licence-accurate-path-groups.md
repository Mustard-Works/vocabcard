# REUSE annotations are licence-accurate path groups

**Finding:** R-04 (High) and R-15 (Medium) — the REUSE plan covered "every tracked path" but
`reuse lint` also lints untracked, non-ignored files; every annotation needs
`SPDX-FileCopyrightText`; a catch-all MIT block would later mislabel CC-BY-SA decks; and a single
`2026 VocabCard contributors` line misattributes HACF-authored and OpenRig-derived files. The
OpenRig-derived `.agents/schemas/openrig/**` is Apache-2.0 under its own `NOTICE`, which the draft
and the Red Team missed.

**Decision:** `REUSE.toml` carries one `[[annotations]]` block per path group, each with both SPDX
fields: HACF files MIT (`2026 Thomas Mustard`); `.agents/schemas/openrig/**` Apache-2.0
(`Copyright 2026 Mike Schwarz`) with `LICENSES/Apache-2.0.txt` added; product, docs and project
state MIT (`2026 VocabCard contributors`); `plugins/vocabcard/skills/vocab-core/examples/**`
reserved CC-BY-SA 4.0; `.claude/**` added to `.gitignore` so it is neither published nor linted.
`REUSE.toml` and `LICENSES/` need no per-file entries.

**Evidence:** `.agents/schemas/openrig/NOTICE` (Apache-2.0, `Copyright 2026 Mike Schwarz`);
`.claude/plugins/openrig-core/LICENSE` (Apache-2.0); REUSE 6.3.0 behaviour verified in the Red
Team report.

**Why:** An annotation asserts copyright, not just a licence label; declaring Apache-2.0 code MIT
would be a false assertion and would breach Apache-2.0's notice terms.
