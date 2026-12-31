# A supplement sentence is linked to a word by exact casefolded token

**Finding:** R-02 (High) - nothing said how a Tatoeba or OEWN sentence is associated with a word, so the supplement tables could not be built unambiguously and the licence claim 'this sentence illustrates this word' was unverifiable.

**Decision:** A sentence is associated with word key `w` only when `w` is a single token and appears as a maximal `str.isalnum()` run of the sentence after `str.casefold()`. Membership, not substring; no stemming, no inflection table, no fuzzy match. A multi-token entry (a phrase) never receives a supplement sentence and falls through to `needs_agent_draft`.

**Evidence:** Mission OPR.0.2.0 section 5.7; Red Team R-02.

**Why:** Any smarter match is a linguistic model, which is v0.3.0's ranking scope. Exact-token membership is the only association a reader can verify without trusting the tool.
