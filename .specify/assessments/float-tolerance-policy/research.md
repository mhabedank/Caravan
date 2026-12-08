# Idea Research: Named float tolerances for gates and equivalence tests

- **Slug**: float-tolerance-policy
- **Created**: 2026-12-08
- **Evidence confidence (overall)**: high (for the inventory below; every entry is read from the
  repository at commit 2646c64). Medium for the judgement of which entries are fragile.

Scope of this note: evidence only. It names where float comparisons and tolerances are today and
which of them already carry a stated reason. It chooses no tolerance values (Principle XI; intake
"Constraint") and proposes no design.

## Users & Demand

- The only requester is the owner (issue #24, opened 2026-11-01, no comments as of 2026-12-08). —
  [source: GitHub API `repos/mhabedank/caravan/issues/24` and `/comments`] (confidence: high)
- The demand is observed, not stated: two incidents, both caught by the project's own checks. One
  was caught by continuous integration on a different runner (09ea541), the other while the gate
  was being implemented (60f9c21). — [source: commit messages of 60f9c21 and 09ea541]
  (confidence: high)
- Since 2026-10-22 there has been no third incident. `git log` shows no further fix of this kind,
  and the Bugs triage grep found nothing that flips. — [source: intake.md "Triage notes";
  this audit] (confidence: medium, because no CI history was read)

## Prior Art

Internal precedents. Each one already does what the issue asks, but only locally.

- **Accuracy/MAE gate** `src/caravan/stages/quantize.py:58,170-183`. `RECORDED_PRECISION = 6`, one
  named constant with a written rationale: the verdict is computed on the numbers rounded as the
  report records them, `round(change, 6) <= round(threshold, 6)`. This is a tolerance in effect
  (about 5e-7) expressed as a recording precision, not as an epsilon. It already meets the
  issue's "one place, with a rationale", for this gate. — [source: file] (high)
- **Batch-fix equivalence test** `tests/train/test_batch_fix.py:66-101`. `ROUND_OFF = 1e-5` is
  named, with a comment saying what it admits (1 ULP = 1.2e-7). A second test,
  `test_the_difference_is_round_off_and_not_a_different_function`, checks that the observed
  difference stays below `ROUND_OFF / 10`, so the bound itself is tested. This is the post-incident
  form of 09ea541. — [source: file] (high)
- **Board equivalence (host vs board)**, `specs/009-docs-and-board-guide/contracts/test-windows.md:59-65`.
  A named tolerance in a contract: `kScoreStep` (one quantization step of the output, computed per
  model and written into `test_windows.h`, `src/caravan/export/test_windows.py:311`). For number
  outputs the check is `fabs(board - host) <= kScoreStep`. Category and binary outputs are compared
  with exact `==` on decisions, which the contract justifies as "small integers are exact in float".
  SC-002 requires `max_score_diff_steps ≤ 1`. Research R-notes say the step is "a margin, not an
  expectation" (`specs/009-docs-and-board-guide/research.md:98`). — [source: files] (high)
- **Feature 002** already said there is "no claim of bit-identical weights" across thread counts,
  kernels and hardware. Feature 004 contradicted it, which led to 09ea541. A written policy existed
  in one spec and did not reach the next. — [source: 09ea541 message; `specs/002-build-and-train/spec.md`]
  (high)
- **Contract test against loosening** `tests/contract/test_quantize_contract.py:29-42` forbids CLI
  options containing `tolerance`, `threshold`, `drop`, `gate` and similar (Principle V). Any
  central tolerance module must stay inside this rule: it may not become a way to loosen a budget
  from outside the manifest. — [source: file] (high)

External prior art: general practice (numpy `assert_allclose`, `pytest.approx`, math.isclose) is
to state `rtol`/`atol` per call site, and central tolerance registries are uncommon. — ASSUMPTION
(not looked up; no fetch made) (low)

## Market & Context

- What the project does today: each author picks a tolerance at the call site. Where an incident
  happened, the value is named and explained. Elsewhere it is inline and unexplained (see the table
  below). — [source: audit] (high)
- Cost of doing nothing: per-incident fixes have worked twice, each within a day. Both incidents
  also left wrong claims in specs, the roadmap and PR bodies, which had to be corrected by hand
  (09ea541 touched four documents). The cost is credibility of recorded claims (Principle IV) more
  than broken code. — [source: 09ea541 diff stat and message] (medium)

## Data & Constraints

### Audit: float comparisons in gates and equivalence tests (263 `.py` files under `src/` and `tests/`)

Method: ripgrep for `approx|isclose|allclose|atol|rtol|tolerance|ROUND_OFF|RECORDED_PRECISION`, for
`==`/`!=` against float literals, for `array_equal`, and for `<=`/`>=` against thresholds, then
reading each hit. The method is grep-based, and comparisons written in other forms could be
missed.

**A. Gate verdicts (src) — decide pass/fail of a stage**

| Site | Comparison | Tolerance today | Named? Reason written? |
|---|---|---|---|
| `stages/quantize.py:183` accuracy / MAE gate | `round(change,6) <= round(threshold,6)` | recording precision 6 decimals | yes (`RECORDED_PRECISION`) / yes |
| `stages/quantize.py:572` anomaly threshold | percentile rounded to 6, then `score >= threshold` (`metrics/anomaly.py:64`) | rounding to 6 decimals, literal `6` | no (literal, not the constant) / no |
| `stages/quantize.py:296`, `stages/train.py:351`, `export/test_windows.py:73` binary decision | `score >= manifest threshold` | none (a decision rule, not a gate) | n/a |
| Footprint gates (bytes, arena) | integer comparisons | n/a, exact by nature | n/a |

**B. Equivalence tests — the same function computed two ways**

| Site | Comparison | Tolerance | Named? Reason? |
|---|---|---|---|
| `tests/train/test_batch_fix.py:85-101,206` | decisions `array_equal`; scores `allclose atol=ROUND_OFF` | `1e-5` | yes / yes |
| `tests/train/test_preprocessing_layers.py:105` | probe vs expected | `rtol=1e-6` | no / no |
| `tests/train/test_preprocessing_layers.py:125-126` | model vs batch-fixed model predictions | `atol=1e-5` | no / no (the same check as `ROUND_OFF`, written again inline) |
| `tests/verify/test_measure.py:162` | dequantized softmax sums to 1 | `atol=0.02` | no / inline comment only |
| `tests/verify/test_measure.py:170`, `tests/train/test_test_windows.py:129`, `tests/train/test_test_part.py:53-66` | same int8 model / same selection, rerun in one process | exact (`array_equal`) | n/a: determinism checks. Exact is the intended claim |
| `tests/train/test_quantize_settings.py:66` | `quantization_drop == 0.0` for setting `none` | exact | "zero by construction" (comment) |
| Board run (`contracts/test-windows.md:59-65`) | number: `≤ kScoreStep`; category/binary: decision `==` | one output quantization step | yes / yes |

**C. Unit tests of arithmetic** (`test_gate_arithmetic.py`, `test_regression_metrics.py`,
`test_metrics_anomaly.py`, `test_fit_preprocessing.py`, `test_layer_error_ranking.py`,
`test_window_label.py`, `test_inspect.py`, `test_interface_positions.py`). About 30 uses of
`pytest.approx` with its default (rel 1e-6), three with an explicit `abs=` (1e-4, 1e-6, 1e-9).
Exact `==` only on values read back from configuration or exactly representable results (0.0, 0.5,
1.0, 3.0, 95.0). This matches the Bugs triage. — [source: grep output, this session] (high)

### Constraints

- **Principle XI**: tolerance values are the owner's. A later spec may say where they live and
  which sites need one, nothing more. — [source: constitution §XI; intake] (high)
- **Principle V**: "Budget thresholds live in the manifest", and no switch may loosen a gate. A
  tolerance applied to a *gate* comparison changes which runs pass, so it is close to a budget.
  The current gate avoids that question by judging at recording precision rather than with an
  epsilon. A central tolerance for gates must not widen what a budget admits without the manifest
  saying so. — [source: constitution §V; `test_quantize_contract.py`] (high)
- **Principle IV**: numbers carry provenance, and the batch-fix incident was an over-claim
  ("bit-identical"). A tolerance policy is also a policy on what may be *claimed* about
  equivalence. — [source: constitution §IV; 09ea541] (medium)
- **Principle IX**: `RECORDED_PRECISION` defines what the run report records, so the run report's
  format depends on it. Before 1.0.0 the report may change without migration. — [source:
  constitution §IX] (high)
- **Platform spread**: CI runs on `ubuntu-latest` only, Python 3.13–3.15 (verify extra 3.13–3.14).
  The 2^-23 incident came from runner-to-runner CPU differences inside one OS image family. —
  [source: `.github/workflows/ci.yml:39-89`] (high)

## Evidence Against the Idea

- **The two incidents are already fixed, each with a named constant and a written reason.** The
  remaining unnamed tolerances (preprocessing `1e-5`/`1e-6`, softmax `0.02`, default
  `pytest.approx`) have not failed. The concrete remaining defect count found by this audit is
  zero. — [source: audit above] (high)
- **One central module across src and tests mixes things that differ in kind**: a gate's recording
  precision (part of the report contract, Principle V/IX), a round-off bound for float32
  accumulation (a numerical fact), a quantization step (computed per model, not a constant), and a
  sanity bound for a dequantized softmax. Putting them together could suggest they are one knob. —
  ASSUMPTION drawn from the audit (medium)
- **A gate tolerance risks Principle V.** An epsilon in the gate would let a run whose recorded
  change exceeds the manifest budget pass. This is exactly what the contract test forbids from the
  outside. — [source: constitution §V] (high)
- **Small project, one owner.** A policy plus a registry has upkeep costs, while a review rule ("no
  unnamed tolerance in an equivalence test") might give most of the benefit. — ASSUMPTION (medium)

## Gaps & Open Questions

- [NEEDS CLARIFICATION: scope. The audit suggests three classes (gate verdicts, equivalence tests,
  arithmetic unit tests). Is class C (default `pytest.approx` on hand-computed values) in or out?]
- [NEEDS CLARIFICATION: should `RECORDED_PRECISION` count as the gate's tolerance under this
  policy, or stay a reporting rule that the policy only refers to?]
- [NEEDS CLARIFICATION: the board check compares binary decisions with exact `==`, while the scores
  may differ by one `kScoreStep`. A score within one step of the threshold could therefore change
  the decision. No board run has shown this (no records under `docs/ref/board-runs/`), and research
  for 009 expects equal scores. Is this a known accepted risk, or something the policy must name? Not
  reported to "Bugs": there is no observed failure, only a latent inconsistency between two clauses
  of one contract.]
- [NEEDS CLARIFICATION: the anomaly threshold is rounded with a literal `6`, not with
  `RECORDED_PRECISION`. Should it be tied to the constant, or is the match coincidental?]
- [NEEDS CLARIFICATION: does this need a constitution change (for example a clause under IV or V),
  or is a project document such as `docs/budgets.md` enough?]
- [NEEDS CLARIFICATION: how a tolerance change is reviewed and recorded (the intake's open
  question; nothing in the repository answers it today).]

## Sources

- https://github.com/mhabedank/caravan/issues/24 (host: github.com, policy: allowlisted; read via
  GitHub API)
- https://github.com/mhabedank/caravan/issues/24 comments (host: github.com, policy: allowlisted;
  none present)
- Repository at 2646c64: commits 60f9c21, 09ea541; files cited inline.
- No external web pages fetched.
