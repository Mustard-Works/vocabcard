# What was planned

Slice `OPR.0.4.0.4` was compiled to correct the deck schema's grid prose. Mission R-07 said the
grid reads *C columns × R rows*, and the slice was prescribed that token verbatim for both
`deck.schema.json` description strings.

# What forced the replan

The build was faithful and the wording was still wrong. The audit of `OPR.0.4.0.4` (`01c0966`)
measured the renderer rather than taking it on trust: on all ten layouts — five grids on Letter and
on A4 — `parse_grid` returns `(columns, rows)` with columns fixed at 2, the cell is 4.25in wide on
Letter and 4.13in on A4, and cards fill row-major. Every sheet builds 2 columns by N rows.

The first attempt (`98c34bd`) swapped one inversion for another. Its top-level string kept the
letter token "RxC", which binds R to the first number, so `2x6` still read "6 columns by 2 rows",
while its `print.grid` string read columns-first positionally. The schema ended with two
directional strings that disagreed with each other and one that still read rows-first.

# What changed

Replan `b986672` recorded R-19: state the rule in **numbers, not letters** — "a `2xN` value means
2 columns by N rows", the first number the column count and the second the row count, capacity
`N x 2` — in both strings. §5.2, §5.3, §5.12 step 6 and the in-scope list carry the same wording, and
R-07 was amended to point at it. Slice `04` was left audited and untouched as the record of what was
prescribed; the correction was compiled as the new slice `OPR.0.4.0.6`, which also added two pins:
`test_schema.py::test_grid_direction_prose_is_columns_first` and
`test_render_duplex.py::test_grid_direction_prose_matches_parse_grid`, so editing the prose alone or
the parser alone fails one suite. The fix was built at `7c392e0` and passed audit at `5071d06`; the
audit re-exercised both pins against three copied schemas and each one raised `AssertionError` on
the wrong wording. No field, enum value, `required` entry, invariant, `$id`, `$schema`,
compatibility-policy sentence or `print.cards_per_page` description moved.
