# What was planned

`72343f5` put the generated-presentation guard into slice 07, the slice whose hand-typed batch failed.
The mission's §5.7 sentence and slice 08's requirement 5 were written to it.

# What forced the replan

Two things would make a re-run fail for reasons that are not the deck's. The script imports `ruamel` at
module level and exits **3** on system python, so an auditor running bare `python3` would see the guard
"fail" and could report a false defect. And "the `sha256` it prints" does not say what the digest is
over, so a re-implementation could hash a different byte string and disagree while both were right about
the file.

# What changed

Replan `630df84`, verified in the script before it was written down, in slices 07 and 08 and in the
mission's §5.7 sentence: the interpreter is **`.venv/bin/python3`**, the project's venv; and the hash is
over `"\n".join(lines)` with **no trailing newline** — what the script prints and what a re-implementation
must reproduce byte for byte. The trailing newline is written after the block, outside it.
