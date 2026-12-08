# Problem Definition: Named float tolerances for gates and equivalence tests

- **Slug**: float-tolerance-policy
- **Created**: 2026-12-08
- **Inputs used**: intake.md, research.md

## Problem Statement

Whether a float comparison in a Caravan gate or equivalence test is exact or allows some slack, and
how much, is decided again at each call site, and the reason is written down only where an incident
already happened. So a contributor can claim more than the numerics support (bit-identity, an exact
boundary) without noticing, and the error then surfaces later on another machine and has to be
corrected in specs, roadmap and PR bodies (research: incidents 60f9c21, 09ea541).

## Affected Users & Stakeholders

- **Users**: contributors writing gates and tests, human or Claude acting as development assistant.
  Twice they made a claim that a runner or the arithmetic later disproved (research: Prior Art).
- **Users**: readers of run reports and board run records. They depend on the verdict and the
  recorded numbers agreeing (research: `RECORDED_PRECISION` rationale; Principle IV).
- **Stakeholders**: the owner. Raised issue #24, is the only one who sets tolerance values
  (Principle XI), and decides on any constitution change.

## Goals

- Every float comparison in a gate verdict or an equivalence test is either exact on purpose or
  uses a tolerance that has a name and a written reason. A reader can tell which, and why.
- A contributor can find the project's position on "exact vs. within round-off" before writing a
  new check, instead of re-deriving it (the 002 → 004 gap in research).
- Tolerance values stay an owner decision and are visible as such, and changing one is visible
  in review.
- No gate becomes looser than what its manifest budget says (Principle V).

## Non-Goals

- Choosing or changing any tolerance value (Principle XI).
- Changing a budget, the manifest schema, the CLI verbs or the gate semantics (Principle V, IX,
  XII). Anything that would need that goes to Features or the owner as its own matter.
- Fixing defects. The audit found none; any found later goes to "Bugs" as its own "Fix:".
- Issue #25 (arena headroom).
- Making the output of the int8 runtime itself reproducible across machines.

## Success Metrics

- Share of float comparisons in audit classes A and B (research) that are exact by intent or use a
  named tolerance with a reason. Baseline: 4 of 7 non-exact sites named with a reason
  (`RECORDED_PRECISION`, `ROUND_OFF`, `kScoreStep`, plus the gate's rounding). Unnamed:
  preprocessing `1e-6` and `1e-5`, softmax `0.02`, and anomaly rounding with a literal `6`.
  Target: all.
- Incidents of the 60f9c21/09ea541 kind (a float claim disproved by another runner or by
  arithmetic) after adoption. Baseline: 2 in 2026-10, 0 since (qualitative, from git history).
- Qualitative: a new equivalence test in review shows its tolerance's name and reason, or says that
  it is exact on purpose.

## Cost of Inaction

Low and known. Both incidents are fixed, the audit found no flipping comparison, and the three
places that matter most already have named tolerances. What remains is a habit rather than a
defect. Without a stated position, the next new check (for example the planned feature work on
further outputs or board runs) can repeat the over-claim. It would be caught by CI only if the CI
runner happens to differ, and wrong statements would again spread into documents. The binary
board check (decision `==` while scores may differ by one step) remains an unexamined edge.

## Open Questions

- [NEEDS CLARIFICATION: scope. Classes A and B only, or also class C (default `pytest.approx` in
  arithmetic unit tests)?]
- [NEEDS CLARIFICATION: is `RECORDED_PRECISION` the gate's tolerance under this policy, or a
  reporting rule the policy only refers to? Touches Principle V/IX.]
- [NEEDS CLARIFICATION: board binary/anomaly decision compared exactly while scores may differ by
  one `kScoreStep`. Is this an accepted risk, or must the policy name it?]
- [NEEDS CLARIFICATION: should the anomaly threshold rounding (literal `6`) be tied to
  `RECORDED_PRECISION`?]
- [NEEDS CLARIFICATION: constitution clause, or a project document?]
- [NEEDS CLARIFICATION: how a tolerance change is reviewed and recorded.]
