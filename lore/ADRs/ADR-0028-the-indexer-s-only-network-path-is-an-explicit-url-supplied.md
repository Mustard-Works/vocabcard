# The indexer's only network path is an explicit, URL-supplied download

**Finding:** The architect's absolute 'no network in either script' could not survive the person's
choice to have the indexer fetch archives, and R-16 showed the no-network metric had no test.

**Decision:** `--download <kaikki|tatoeba|oewn> [--download-to .cache/downloads] [--force]` is the
only network path. It reads a three-entry table, each entry `{url, read_from, read_date, license,
filename, max_bytes}`: every URL is `https`, read from the source's own page on the recorded date,
and a source whose `license` is `null` is refused rather than guessed. It streams one archive to a
`mkstemp` partial and replaces atomically, keeps an existing file unless `--force`, and prints one
JSON line with `source`, `url`, `path`, `bytes` and `sha256`. A build never downloads. A structural
`ast` test proves `fetch_word.py` imports no network module and `index_kaikki.py` references
`urllib` only inside `download()`.

**Evidence:** Person row `qitem-20261231070919-2a75362c8b16581c`, `input-delivery: "b"` - "Add an
explicit --download step to the indexer"; Red Team R-16.

**Why:** The person asked for the download step; a named function behind a named flag keeps the
offline default true and turns the negative constraint into something a test can check. The table
and its read dates mean a URL is never invented, and a blocked source is represented in code
instead of pre-judged by whoever writes the parser.
