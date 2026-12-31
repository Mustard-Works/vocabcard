# The indexer's only network path is an explicit, URL-supplied download

**Finding:** The architect's absolute 'no network in either script' could not survive the person's choice to have the indexer fetch archives, and R-16 showed the no-network metric had no test.

**Decision:** `--download --url <https-url> --dest <dir> [--force]` is the only network path: HTTPS only, explicit URL, atomic write, no overwrite without `--force`, one summary line with bytes and sha256. No URL is baked in. A structural `ast` test proves `fetch_word.py` imports no network module and `index_kaikki.py` references `urllib` only inside `download()`.

**Evidence:** Person row `qitem-20261231070919-2a75362c8b16581c`, `input-delivery: "b"` - "Add an explicit --download step to the indexer"; Red Team R-16.

**Why:** The person asked for the download step; making it a named function behind a named flag keeps the offline default true and turns the negative constraint into something a test can check.
