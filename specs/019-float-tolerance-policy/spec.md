# Feature Specification: Named Float Tolerances for Gates and Equivalence Tests

**Feature Branch**: `claude/019-float-tolerance-policy`

**Created**: 2026-12-08

**Status**: Draft

**Input**: Handoff from "Assess: float-tolerance-policy" (issue #24, verdict **go**, Option B),
`.specify/assessments/float-tolerance-policy/decision.md` on branch
`claude/assess-float-tolerance-policy` (draft PR #38). Spec number 019 assigned by "Features".

## Context

Whether a float comparison in a gate or an equivalence test is exact or allows slack, and why, is
decided today at each call site and written down only after something breaks. Two incidents in
October 2026 came from the same habit:

- **60f9c21**: an exact boundary was assumed in the accuracy gate. The fix judged the verdict at the
  precision the run report records (`RECORDED_PRECISION`).
- **09ea541**: a bit-identity claim between two ways of computing the same model failed on another
  CI runner by one float32 step. The fix named the round-off bound (`ROUND_OFF`) and corrected four
  documents that had repeated the over-claim.

Feature 002 had already said there is no claim of bit-identical weights; feature 004 did not see it.
A written position existed in one spec and did not reach the next. This feature gives that position
one home in the project documentation and makes every class A/B tolerance carry a name and a reason.

The audit in `research.md` of the assessment (repository at 2646c64, re-checked at 73a2873) is the
inventory this spec works from:

- **Class A, gate verdicts** (`src/`): the accuracy/MAE gate (named, reasoned), the anomaly
  threshold rounding with a literal (unnamed, unreasoned), score-vs-threshold decision rules (a
  decision, not a gate), integer footprint gates (exact by nature).
- **Class B, equivalence tests** (`tests/` and the board check contract): batch-fix (named,
  reasoned), preprocessing probe and batch-fixed predictions (unnamed, unreasoned), dequantized
  softmax sum (inline comment only), determinism reruns (exact on purpose), `quantization_drop` for
  setting `none` (exact, commented), board check (named, reasoned in the 009 contract).
- **Class C, arithmetic unit tests** with default `pytest.approx`: out of scope unless the owner
  widens it.

**Principle XI applies to this whole feature.** Every tolerance value is set by the owner. This
spec, its plan and its tasks name sites, require names and reasons, and record values that already
exist. They never choose, propose or change a value.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - One place says what is exact and what is not (Priority: P1)

A contributor writes or reviews a test that compares two float results, or a change that touches a
gate. They open one project document and find the project's position: which comparisons are exact
on purpose (decisions, determinism reruns in one process, integer footprints), which allow float
round-off and why, and how a gate's verdict relates to the precision the run report records. They
can tell from it, without reading old incidents, whether a claim like "bit-identical" or "exactly at
the boundary" is one the project makes.

**Why this priority**: The over-claim habit is the root of both incidents. Without the written
position, naming individual tolerances does not stop the next contributor from claiming too much.

**Independent Test**: Give the document to a reader who has not seen 60f9c21 or 09ea541. Ask them to
classify the seven class A/B comparison kinds from the audit as "exact on purpose" or "within
round-off". The document alone lets them answer each, with the reason.

**Acceptance Scenarios**:

1. **Given** the published document, **When** a contributor looks up "can I claim two computations
   of the same model are bit-identical across machines", **Then** the document answers with the
   project's position and points to where the round-off bound is named.
2. **Given** the published document, **When** a contributor looks up how the accuracy gate decides
   pass/fail, **Then** the document states how the verdict relates to the recorded precision, in the
   form the owner decided (see FR-004).
3. **Given** the published document, **When** a contributor looks up the board check, **Then** the
   document states which outputs are compared on decisions and which on scores, and records the
   owner's position on the decision-vs-score-step edge (FR-006).

---

### User Story 2 - Every class A/B tolerance has a name, a value from the owner and a reason (Priority: P1)

A reviewer looks at any non-exact comparison in a class A gate or a class B equivalence test. The
tolerance is not an anonymous literal: it has a name at the site, the same name appears in the
document's register with its location, its owner-set value and its reason. The three currently
unnamed sites (preprocessing probe and batch-fixed predictions, dequantized softmax sum, anomaly
threshold rounding) carry a name and a reason beside the value they have today, unless the owner
decided otherwise.

**Why this priority**: This is the measurable outcome of the feature (named non-exact A/B sites,
baseline 4 of 7).

**Independent Test**: Walk the register against the code: every non-exact class A/B site in the
audit appears in the register, every register entry points to a site that exists, and the value in
the register equals the value at the site.

**Acceptance Scenarios**:

1. **Given** the preprocessing equivalence tests, **When** a reviewer reads them, **Then** each
   tolerance is referred to by a name that the register lists with location, value and reason.
2. **Given** the softmax-sum check, **When** a reviewer reads it, **Then** its tolerance is named and
   the register says what it bounds (a sanity bound on a dequantized softmax) and why.
3. **Given** the anomaly threshold rounding, **When** a reviewer reads it, **Then** the rounding
   precision is named and its source is the one the owner decided (FR-005), with a reason in the
   register.
4. **Given** an exact class A/B comparison (decisions, determinism reruns, integer footprints,
   `quantization_drop` for `none`), **When** a reviewer reads it, **Then** it is marked as exact on
   purpose, at the site or in the register, with the reason.

---

### User Story 3 - An unnamed tolerance in an equivalence test shows up in review (Priority: P2)

A contributor adds an equivalence test with an inline tolerance literal and no name, or adds a named
tolerance that the register does not list. The project's test suite fails with a message that names
the file, the line and what is missing, so the gap is seen in review instead of on another machine.

**Why this priority**: It keeps the register and the code from drifting apart after this feature
lands. It is P2 because the document and the naming (P1) already deliver value on their own.

**Independent Test**: Add a class B test with an anonymous tolerance literal on a scratch branch and
run the suite: the check fails and names the site. Remove it: the check passes. Rename a registered
tolerance without updating the register: the check fails.

**Acceptance Scenarios**:

1. **Given** a class B test with an inline tolerance literal, **When** the suite runs, **Then** a
   check fails and reports the file and line.
2. **Given** a named tolerance used in a class B test but missing from the register, **When** the
   suite runs, **Then** a check fails and reports the name.
3. **Given** a register entry whose site no longer exists, **When** the suite runs, **Then** a check
   fails and reports the stale entry.
4. **Given** the repository after this feature, **When** the suite runs, **Then** the check passes.

---

### User Story 4 - A tolerance change is reviewed and recorded (Priority: P3)

The owner decides to change a tolerance value. There is a written rule for how that change is
proposed, who decides, and where it is recorded, so the next reader can see when and why a value
moved.

**Why this priority**: No tolerance change is pending. The rule matters for the long run and is
cheap to write once the document exists.

**Independent Test**: Read the document's change rule and follow it for a hypothetical change: the
rule names who decides (the owner), what the change must carry (old value, new value, reason, date)
and where it is recorded.

**Acceptance Scenarios**:

1. **Given** the document, **When** someone wants to change a tolerance value, **Then** the document
   states that the owner decides and how the decision is recorded.

---

### Edge Cases

- **A tolerance computed per model** (`kScoreStep` in the board check) is not a constant. The
  register names it and its derivation, not a fixed number.
- **A gate comparison is not an epsilon comparison.** The accuracy gate judges at recorded precision.
  The document must not present this as a knob that could widen what a manifest budget admits
  (Principle V); `tests/contract/test_quantize_contract.py` already forbids tolerance options on the
  CLI and stays as it is.
- **The same bound written twice.** `test_preprocessing_layers.py:125-126` repeats the batch-fix
  round-off check inline. Whether it reuses the existing name or gets its own is an owner decision
  about the value's source; the spec only requires that it is named and registered.
- **Determinism reruns use exact comparison on purpose.** The review check must not flag them; they
  are marked exact.
- **Class C sites** (default `pytest.approx` on hand-computed values) are not flagged by the check
  unless the owner widens scope.
- **A defect found while naming a site** (for example, a tolerance that hides a real difference) is
  reported to the group session "Bugs", not fixed in this feature.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The project documentation MUST contain one document that states the float-comparison
  position for class A (gate verdicts) and class B (equivalence tests, including the board check
  contract): what is compared exactly on purpose, what allows float round-off, and what the project
  does and does not claim about bit-identity and exact boundaries. Location:
  [NEEDS CLARIFICATION: where does the document live (for example a new page under `docs/topics/`, or
  a section of `docs/topics/budgets-and-gates.md`)?]
- **FR-002**: The document MUST contain a register with one entry per class A/B tolerance: name,
  location (file and site), the owner-set value (or, for a derived tolerance, its derivation), and the
  reason. It MUST also list each exact class A/B comparison kind as exact on purpose, with the reason.
- **FR-003**: Each currently unnamed class A/B tolerance MUST get a name at the site and a register
  entry: the preprocessing probe tolerance and the batch-fixed prediction tolerance in
  `tests/train/test_preprocessing_layers.py`, the softmax-sum tolerance in
  `tests/verify/test_measure.py`, and the anomaly threshold rounding in
  `src/caravan/stages/quantize.py`. The value at each site MUST stay what it is today unless the owner
  decides a different value (FR-007).
- **FR-004**: The document MUST state how the accuracy/MAE gate's verdict relates to
  `RECORDED_PRECISION`. [NEEDS CLARIFICATION: does `RECORDED_PRECISION` count as the gate's tolerance
  under this policy, or does it stay a reporting rule that the policy only refers to?]
- **FR-005**: The source of the anomaly threshold's rounding precision MUST be named and recorded as
  the owner decides: either tied to `RECORDED_PRECISION` or kept as a separate named constant. This
  feature MUST NOT change which runs pass or the recorded threshold value unless the owner decides so.
- **FR-006**: The document MUST record the owner's position on the board check's decision-vs-score
  edge: decisions for category/binary outputs are compared with `==`, while scores may differ by one
  `kScoreStep`, so a score within one step of the threshold could flip a decision. The board check
  itself is not redesigned.
- **FR-007**: Every tolerance value in the register MUST be one the owner confirmed or set. Where the
  owner has not yet decided, the entry MUST record the current value as "current, awaiting owner
  confirmation", not as a project position.
- **FR-008**: The document MUST contain a rule for changing a tolerance value: the owner decides, and
  the change is recorded with old value, new value, reason and date in a place the document names.
- **FR-009**: The test suite MUST contain a check that fails when a class B equivalence test uses an
  unnamed tolerance, when a named class A/B tolerance is missing from the register, or when a register
  entry points to a site that no longer exists. The failure message MUST name the file and line or the
  name concerned.
- **FR-010**: The check (FR-009) MUST NOT flag comparisons marked exact on purpose, and MUST NOT
  cover class C unless the owner widens the scope.
- **FR-011**: Specs, roadmap entries and release notes that state a float claim in class A/B (for
  example the 009 board contract and the 002/004 statements on bit-identity) MUST point to the
  document instead of restating the position, where they currently restate it. Existing records are
  not rewritten in substance.
- **FR-012**: This feature MUST NOT change gate semantics, budgets, the manifest schema, run report
  fields, the CLI or verbs (Principles V, IX, XII), and MUST NOT add a dependency.

### Key Entities

- **Tolerance**: a bound under which two float results count as the same. Attributes: name,
  location, value or derivation (owner-set), reason, class (A or B), kind (round-off bound, recording
  precision, quantization step, sanity bound).
- **Exact comparison on purpose**: a comparison where equality is the intended claim (decisions,
  determinism reruns in one process, integer footprints, values zero by construction). Attributes:
  kind, sites, reason.
- **Register**: the list of tolerances and exact-on-purpose kinds in the document; the review check
  reads it.
- **Tolerance change record**: old value, new value, reason, date, decided by the owner.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All non-exact class A/B comparisons are named at the site and listed with a reason in
  the register: 7 of 7 (baseline 4 of 7).
- **SC-002**: Every exact class A/B comparison kind from the audit is marked exact on purpose with a
  reason: all of them (baseline: only `quantization_drop` for `none` carries a comment; none is marked in one place).
- **SC-003**: Every value in the register equals the value at its site, and every value is either
  owner-confirmed or marked as awaiting confirmation: 100 %.
- **SC-004**: Adding an anonymous tolerance literal to a class B test makes the suite fail, in 3 of 3
  seeded cases (inline literal, unregistered name, stale register entry).
- **SC-005**: No float-claim incident of the 60f9c21/09ea541 kind after adoption (baseline 2 in
  2026-10, 0 since). Qualitative; checked at each release by the Release session.
- **SC-006**: The number of documents that restate the float-comparison position instead of
  pointing to the one document goes down after this feature (baseline counted during planning).

## Assumptions

- The audit in the assessment's `research.md` is complete enough for class A/B. It is grep-based; the
  plan re-runs it on the current tree and adds any site it missed.
- The document is a project documentation page in the existing documentation site, written in the
  same style as `docs/topics/`. The exact location is the owner's choice (FR-001).
- Class C is out of scope (handoff default) unless the owner widens it.
- Existing values (`ROUND_OFF`, `RECORDED_PRECISION`, the preprocessing tolerances, the softmax
  tolerance, the anomaly rounding precision, one `kScoreStep`) stay unchanged unless the owner
  decides otherwise; this spec records them as current values only.
- No constitution amendment is needed (assessment verdict). If clarification shows one is needed, it
  goes to the owner first.
- The assessment branch (PR #38) is merged before or with this feature, so the `research.md` it
  cites is on `main`.

## Dependencies & Out of Scope

- **Depends on**: assessment artifacts in PR #38.
- **Out of scope**: choosing or changing values (owner, Principle XI); gate semantics, budgets,
  manifest schema, run report fields, CLI (Principles V, IX, XII); a constitution amendment;
  redesigning the board check; class C unless the owner widens scope; issue #25; defect fixes (to
  "Bugs").

## Owner Decisions Carried Forward

These are the owner's to answer in `/speckit-clarify`. The spec does not presume an answer.

1. Class C in or out of scope.
2. `RECORDED_PRECISION`: the gate's tolerance under the policy, or a reporting rule it refers to
   (FR-004).
3. Board check: is the decision-`==` vs one-`kScoreStep` edge an accepted risk, and how does the
   document name it (FR-006)?
4. Anomaly threshold rounding: tied to `RECORDED_PRECISION` or a separate named constant (FR-005)?
5. Existing values confirmed or replaced (FR-007)?
6. Where the document lives, and how a tolerance change is reviewed and recorded (FR-001, FR-008).
