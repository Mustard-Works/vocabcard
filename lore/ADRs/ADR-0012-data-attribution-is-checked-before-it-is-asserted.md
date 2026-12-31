# Data attribution is checked before it is asserted

**Finding:** R-14 (Medium) — `DATA_ATTRIBUTION.md` was to assert Wiktionary, OEWN and Tatoeba
licences inherited from the handoff, with no recorded check, and did not say the dumps are never
committed.

**Decision:** `DATA_ATTRIBUTION.md` records each check with source URL and read date: Wiktionary
text CC BY-SA 4.0 (also GFDL) at `Wiktionary:Copyrights`; Open English WordNet CC BY 4.0, derived
from Princeton WordNet under the WordNet License; Tatoeba sentences CC0 1.0 in the
"Sentences (CC0)" export. It states that the kaikki, WordNet and Tatoeba dumps are never committed
and that only derived decks (CC-BY-SA 4.0) are.

**Evidence:** the three licence statements read 2026-12-31; URLs in the mission §5.7.

**Why:** A public attribution file is a legal promise; the licence-first rule puts the check in the
record before the claim.

**Owner:** resolve (mission trade-off log R-14).
