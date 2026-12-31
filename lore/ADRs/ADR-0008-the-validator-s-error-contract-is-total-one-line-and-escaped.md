# The validator's error contract is total, one-line and escaped

**Finding:** R-08, R-09, R-17 and R-20 — an unreadable deck, invalid schema, duplicate YAML key,
multi-line parser message, control characters, and unbounded size/aliases were unspecified or
untested; the `additionalProperties` path was ambiguous.

**Decision:** `validate.py` produces one structured line for every case, flattens parser messages,
pins the `additionalProperties` path to the parent object, escapes C0/C1 control characters, pins
the loader (`YAML(typ="safe", pure=True)`, YAML 1.2, duplicate keys rejected), and caps the raw
file at 1 MiB, aliases at 1000 and `cards` at 1000 items.

**Why:** A 100%-green suite that prints a traceback for a user's first missing-file run, or lets a
crafted deck clear the terminal, is not a gate; determinism across hosts is a precondition for a
reproducible contract.

**Owner:** resolve (mission trade-off log R-08, R-09, R-17, R-20).
