# Idea Intake: Named float tolerances for gates and equivalence tests

- **Slug**: float-tolerance-policy
- **Created**: 2026-12-08
- **Source**: https://github.com/mhabedank/caravan/issues/24 (fetched via GitHub API; policy branch: allowlisted)
- **Type**: improvement

## Idea (as captured)

Issue #24, "Quality gates and equivalence tests compare floats exactly instead of with a tolerance"
(opened 2026-11-01, state open). Excerpt:

> Two separate incidents trace back to the same root cause: comparing floating-point numbers for
> exact equality (or an exact threshold) instead of defining and using an explicit tolerance.
>
> 1. Accuracy-drop gate recomputes a number its own report already states. [...] (`60f9c21`)
> 2. A "bit-identical" equivalence test failed on CI, off by exactly 2^-23. [...] (`09ea541`)
>
> Proposal
> - Automated tests/gates keep deciding pass/fail [...], but every float comparison in a gate or
>   equivalence test should compare against an explicit, named tolerance instead of exact equality
>   or a recomputed-then-compared threshold.
> - The tolerance values themselves are a team decision [...] defined in one place (a
>   constants/config module) with a one-line rationale each [...].
> - Audit existing gates/tests for other instances of "recompute and compare exactly".

## Restated

Replace the per-incident fixes with one policy: every float comparison in a quality gate or
equivalence test uses a named tolerance defined in one central place with a rationale, and the
existing gates and tests are audited for further exact comparisons.

## Origin & Context

- **Raised by**: the owner (issue #24, 2026-11-01); routed here by the group session "Bugs",
  released by the owner on 2026-12-08.
- **Trigger**: two incidents, both already fixed case by case: the accuracy gate (60f9c21) and the
  bit-identical equivalence test (09ea541). What remains open is the policy, not a defect.

## Triage notes from "Bugs" (2026-12-08)

- A short grep over `src/` and `tests/` found no obviously flipping exact comparisons; the hits
  are configuration values read back or exactly representable floats. This is not a full audit.
- A real defect found by a later audit goes back to "Bugs" as its own "Fix: <short>".
- Not included: issue #25 (arena headroom) — a feature and budget matter (Principle V), already in
  `docs/roadmap.md` (lines 45 and 148).

## Constraint

The tolerance values are set by the owner, not by any session (Principle XI). An assessment or
later spec may name *where* tolerances live and *which* comparisons need one, never choose values.

## First-Glance Unknowns

- [NEEDS CLARIFICATION: scope — only quality gates and equivalence tests, or every float comparison in tests]
- [NEEDS CLARIFICATION: whether gate tolerances are part of the manifest contract or user-visible (Principle IX), or internal constants]
- [NEEDS CLARIFICATION: does this need a constitution change, or does an existing principle already cover it]
- [NEEDS CLARIFICATION: how a tolerance change is reviewed and recorded]
