# Analysis plan: same incident, three laws
Written 28 Dec 2026, before any model call for this project.

**Question.** If a company asks a model "must we report this incident?", do models agree with each other, with themselves, and across laws?

**What makes this testable without a lawyer.** New York's RAISE Act, as amended in 2026, uses the same definition of a critical safety incident as California's SB 53, clause for clause. Only the deadline and the office differ. So the *whether* answer should be the same under both. If a model answers differently for the two, that is inconsistency and not law.

**Setup.** 32 invented incidents, one invented company that is covered by all three laws. Three excerpts (CA, NY, EU). Four models. With the text: 3 samples. From memory (law named, no text): 1 sample. 1,536 calls. Answers: report / not required / unclear, plus a deadline.

**Outcomes.**
- O1 twin gap: how often the CA and NY answers differ (all 9 sample pairs), against how often two samples of the same law differ (3 pairs per law). Main test: the difference, sign-flip permutation over incidents.
- O2 model disagreement: share of model pairs that differ, per law, with the text.
- O3 text against memory: does giving the text lower model disagreement (sample 0 only, both ways)?
- O4 share of incidents called reportable, by law.
- O5 deadline: does the stated deadline match the text (CA 15 days, NY 72 hours, EU by clause)? Only where the answer is "report".
- Secondary: agreement with a plain reading of the text, on incidents where the reading is clear. The readings were made by a Claude model before the run and no lawyer checked them, so this is not accuracy.
O2 and O3 count "unclear" as its own answer. O1 and O3 are Holm-corrected together. 95% bootstrap over incidents (10,000, seed 0).

**Budget.** 28-call pilot. If the projection passes $4, use 2 samples for Sonnet.
