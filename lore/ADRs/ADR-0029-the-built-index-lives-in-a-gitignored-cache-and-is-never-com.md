# The built index lives in a gitignored .cache/ and is never committed

**Finding:** The draft left the index location as a person call and relied on a conditional `.gitignore` entry, so a derived CC-BY-SA database could be committed by accident.

**Decision:** The documented location is `.cache/index.sqlite`; `.gitignore` gains `.cache/`, `*.sqlite`, `*.sqlite-journal`, `*.sqlite-wal`, `*.sqlite.partial` and `*.sqlite.lock` unconditionally. Both CLIs keep explicit `--out`/`--db`: the answer fixes where the team puts the index, not that the tool guesses a path.

**Evidence:** Person row `qitem-20261231070919-2a75362c8b16581c`, `index-location: "b"` - "A gitignored directory inside the repo, e.g. .cache/".

**Why:** A baked default would silently write wherever the process happens to run; an explicit flag plus ignore rules makes the location a decision the operator states and the repository enforces.
