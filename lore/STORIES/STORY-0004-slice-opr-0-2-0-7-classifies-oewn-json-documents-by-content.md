# What was planned

Slice OPR.0.2.0.7 (`07-supplement-readers-real`) was compiled against the measured claim that the
OEWN 2026 JSON export is a zipped set of JSON objects keyed by synset id. Mini-requirement 3
required every `.json` member of the archive to be read as a synset map, and the slice's stop rule
required any member the reader could not read to fail the build.

# What forced the replan

The builder read the staged archive whole and halted rather than skip a member. Its 83 zip entries
are 81 files and two directories, and the 81 files are three document kinds: 53 synset maps
(50,040 example rows, 34,872 storing against the staged index), 27 `entries-*.json` lemma maps with
no `example` or `examples` at any depth (accepted by the reader and yielding zero rows silently),
and one `frames.json` frame table of 39 `"<frame>": "<pattern>"` strings, which is not a synset
object. The both-supplement build therefore exited 1 at `src/yaml/frames.json`, and proof items 2,
4, 5 and 6 were unsatisfiable on the archive as published while the 27 entry maps were read
without effect (halt row `qitem-20261231084157-6a3acadd`, commit `c75fcd8`; the slice was recorded
`blocked`, not failed by audit).

# What changed

Commit `441f034` (`HACF-Replan-Of: OPR.0.2.0.7`) adopted the builder's option A: each `.json`
document is classified by content, never by name. A non-empty document whose every top-level key
is a synset id and every value an object is read; a recognised non-synset document — the
lemma-keyed entry map and the frame table — is counted and reported by class in the summary as
`oewn_documents[synset|entries|frames]` and never read as synsets; a document of no recognised
kind, one that does not parse, or an empty one still fails the build naming it. No flag, URL,
licence or source was added or removed, so `--download oewn` keeps a consumer that ingests. Slice
mini-requirement 3, its stop rule, the measured observation, the negative space, proof items 2, 4,
5 and 6 and two task boxes were amended together with mission §5.4, §5.12 and §8. R-27's claim was
narrowed, not rewritten: the keyed-object-with-`example` shape holds for the 53 synset documents.
The slice passed audit at `3aacd3e`.
