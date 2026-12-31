# The lookup opens the index read-only

**Finding:** R-12 (Medium) - `sqlite3.connect` creates a database at a typo'd path, a write outside `--out` that contradicted the scope's write boundary.

**Decision:** `fetch_word.py` opens the index through a URI with `mode=ro`. Four failure classes exit 1 with one stderr line: missing file, non-SQLite, `user_version` not 1, and SQLite without a `senses` table. A typo'd `--db` creates no file, and a test asserts it.

**Evidence:** Mission OPR.0.2.0 sections 5.5, 5.8 case 19; Red Team R-12.

**Why:** A reader that can create its input is a writer; `mode=ro` makes the write boundary a property of the operating system rather than a convention.
