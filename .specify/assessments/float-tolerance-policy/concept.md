# Concept: Named float tolerances for gates and equivalence tests

- **Slug**: float-tolerance-policy
- **Created**: 2026-12-08
- **Recommended option**: B — Written position plus naming what exists

## Options

### Option A — Do nothing beyond the audit
- **Sketch**: Close issue #24 with the research audit as its answer. The two incidents are fixed,
  the three places that matter most (`RECORDED_PRECISION`, `ROUND_OFF`, `kScoreStep`) are named
  with reasons, and no flipping comparison was found.
- **Appetite**: none (already done).
- **Trade-offs**: costs nothing and adds no upkeep. Gives up the problem's first two goals: the four
  unnamed tolerances stay unexplained, and the next contributor still has no written position to
  read before writing a check. Since 002's statement did not prevent 004's over-claim, the
  knowledge would again live in one spec only.
- **Rabbit holes**: none.

### Option B — Written position plus naming what exists (smallest thing that could work)
- **Sketch**: One project document states the position: which comparisons are exact on purpose
  (decisions, determinism reruns, integer footprints), which compare within float round-off, and
  how a gate's verdict relates to its recorded precision. It lists every tolerance with its
  location, owner-set value and reason. The unnamed tolerances from the audit (preprocessing
  `1e-6`/`1e-5`, softmax `0.02`, anomaly rounding `6`) get a name and a reason next to their
  current value. Whether a value stays as it is, is the owner's call. A test makes an unnamed
  tolerance in an equivalence test visible in review. Gate semantics, budgets and report fields stay
  unchanged.
- **Appetite**: small (days).
- **Trade-offs**: covers all goals and the success metric (all class A/B sites named) without
  touching Principle V/IX. It does not put values in one importable module shared by `src` and
  `tests`. The document and the code can drift unless the check ties them together. Values are
  confirmed by the owner, not chosen by the session.
- **Rabbit holes**: drawing the line for class C (default `pytest.approx`) — keep it out unless the
  owner says otherwise. Making the "visible in review" check precise enough without becoming a
  lint framework. The board binary-decision edge (`==` while scores may differ by one step) can
  turn into a redesign of the board check; it is named, not solved, here.

### Option C — Central tolerance module and constitution clause
- **Sketch**: A single module in `src` holds every tolerance as a constant with a docstring.
  Gates and tests import it. A constitution clause (under IV or V) makes "named tolerance or exact
  on purpose" a principle, and a contract test forbids float literals in `rtol`/`atol`/`approx`
  outside it.
- **Appetite**: medium (weeks, including the amendment cycle).
- **Trade-offs**: the strongest guarantee, in one place. It puts unlike things in one knob box
  (recording precision, round-off bound, per-model quantization step, softmax sanity bound;
  research "Evidence Against"). A gate tolerance in `src` comes close to a budget outside the
  manifest (Principle V), and an amendment goes to the owner first. More than the measured problem
  (zero open defects) justifies.
- **Rabbit holes**: the constitution amendment. Whether `RECORDED_PRECISION` changes meaning.
  `kScoreStep` is computed per model and does not fit a constants module. Shared test/runtime
  imports across the core layering rules (`tests/layering`).

## Recommendation

**Option B.** It meets every goal in problem.md: each class A/B comparison is exact on purpose or
named with a reason, a contributor has one place to read, values stay with the owner, and no gate
loosens. It moves the success metric from 4 of 7 to 7 of 7 within a small appetite. Option A leaves
the 002 → 004 failure mode, a position written down in one spec and not reaching the next, exactly
as it was. Option C pays a constitution amendment and a Principle V risk for a problem with no
open defect.

## Out of Scope (for the recommended option)

- Choosing or changing tolerance values (owner, Principle XI).
- Any change to gate semantics, budgets, manifest schema, run report fields or CLI (Principles V,
  IX, XII). If one turns out to be needed, it is a separate matter for Features or the owner.
- Constitution amendment.
- Redesigning the board check for binary/anomaly outputs. Option B only names the edge.
- Class C arithmetic unit tests, unless the owner widens scope.
- Issue #25.
- Fixing defects. Any found go to "Bugs".

## Assumptions to Validate

- The owner accepts a project document (not a constitution clause) as the home of the position.
- The owner confirms or replaces the existing values. Naming them does not count as choosing them.
- `RECORDED_PRECISION` can be described as the gate's tolerance without changing its meaning.
- A light review check can find unnamed tolerances in equivalence tests without false alarms
  on class C.
- The audit's grep method missed no class A/B site (re-check during specification).
