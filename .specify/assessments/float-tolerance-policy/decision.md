# Decision: Named float tolerances for gates and equivalence tests

- **Slug**: float-tolerance-policy
- **Decided**: 2026-12-08
- **Verdict**: go
- **Artifacts reviewed**: intake.md | research.md | problem.md | concept.md

## Scorecard

| Criterion | Rating | Justification |
|-----------|--------|---------------|
| Problem validity | adequate | Two real incidents (60f9c21, 09ea541), both from the same habit. A written position in one spec (002) did not reach the next (004). No open defect today. |
| Evidence strength | strong | A repository audit with file:line for every class A/B site. Incidents and corrections are read from commits, not assumed. |
| Value vs. inaction | adequate | Inaction is cheap now (0 defects; 4 of 7 non-exact sites already named), but it leaves the over-claim habit, and that habit cost a four-document correction last time. |
| Feasibility / appetite | strong | Option B is small, touches no gate semantics, budget, schema or verb, and needs no amendment. |
| Strategic fit | strong | Serves Principle IV (honest claims). Respects V (no looser gate), XI (owner sets values) and XII (no new verb or dependency). |
| Risk posture | adequate | Main risks are named with a bound: class C scope creep (kept out), drift between the document and the code (a check ties them together), and the board binary edge (named, not redesigned). The values question is routed to the owner. |

## Verdict & Rationale

**Go, with Option B.** The problem is modest but real and well evidenced. The recommended option is
small and stays inside the constitution as written. It moves the one metric the evidence supports
(named class A/B tolerances, 4 of 7 → 7 of 7) and closes the 002 → 004 gap by giving the position
one home. Value vs. inaction is only `adequate`: this is a hygiene feature, so the specification
should keep to the small appetite and drop anything that does not serve the goals. Option C was
rejected because it needs an amendment and carries a Principle V risk without an open defect to
justify it.

No defect was found, so nothing was sent to "Bugs". No second matter was found. The board
binary-decision edge belongs to this topic and stays a carried-forward question.

## If go — Handoff to `/speckit-specify`

- **Problem**: Whether a float comparison in a gate or equivalence test is exact or allows slack,
  and why, is decided per call site and written down only after incidents, so contributors can
  over-claim (bit-identity, exact boundaries) and the error surfaces later on another machine.
- **Chosen approach**: Option B (concept.md). One project document states the position: which
  comparisons are exact on purpose (decisions, determinism reruns, integer footprints), which allow
  float round-off, and how a gate's verdict relates to its recorded precision. It lists every
  tolerance with location, owner-set value and reason. The audit's unnamed tolerances get names and
  reasons beside their current values (preprocessing `1e-6`/`1e-5` in
  `tests/train/test_preprocessing_layers.py`, softmax `0.02` in `tests/verify/test_measure.py`, the
  anomaly threshold's literal rounding `6` in `src/caravan/stages/quantize.py:572`). A test makes an
  unnamed tolerance in an equivalence test visible in review.
- **In scope**: audit classes A (gate verdicts) and B (equivalence tests, including the board check
  contract), from research.md. The document, the naming, and the review check.
- **Out of scope**: choosing or changing values (owner, Principle XI). Gate semantics, budgets,
  manifest schema, run report fields and CLI (Principles V, IX, XII). A constitution amendment.
  Redesigning the board check. Class C arithmetic unit tests unless the owner widens scope. Issue
  #25. Defect fixes (go to "Bugs").
- **Success metrics**: all class A/B non-exact comparisons named with a reason (baseline 4 of 7).
  Every exact class A/B comparison marked as exact on purpose. No float-claim incident of the
  60f9c21/09ea541 kind after adoption (qualitative, baseline 2 in 2026-10, 0 since).
- **Carried-forward open questions** (owner decisions, for `/speckit-clarify`):
  - Is class C (default `pytest.approx` in arithmetic unit tests) in or out?
  - Does `RECORDED_PRECISION` count as the gate's tolerance under the policy, or stay a reporting
    rule the policy refers to?
  - The board check compares binary/anomaly decisions with `==` while scores may differ by one
    `kScoreStep`. Is this an accepted risk, and does the document name it?
  - Should the anomaly threshold rounding use `RECORDED_PRECISION` instead of a literal `6`?
    (This would change a value's source, so it is the owner's decision.)
  - Does the owner confirm the existing values (`1e-5`, `1e-6`, `0.02`, `6`, one `kScoreStep`) or
    replace them?
  - Where does the document live (for example `docs/topics/` or `docs/budgets.md`), and how is a
    tolerance change reviewed and recorded?
