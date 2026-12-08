# CLAUDE.md

Rules for Claude Code sessions in this repository. The project's principles are in
[`.specify/memory/constitution.md`](.specify/memory/constitution.md); it takes precedence over this
file. The plan is [`docs/roadmap.md`](docs/roadmap.md), changed only by the rules at its top.

## Session structure

```text
Release                         state, roadmap, what the next release still needs
├── Assess                      group: take in ideas and split them
│   └── Assess: <slug>          one idea, assess pipeline up to decide
├── Features                    group: hand out spec numbers, start specs
│   └── Spec NNN: <name>        one feature, specify up to implement
└── Bugs                        group: take in defects and split them
    └── Fix: <short>            one defect, bug-assess up to bug-test
```

Every session checks its role from its title when it starts and keeps to that role's rules.
A request that does not fit the role is named with the group it belongs to, not done.

## Roles

**Release** (one long-lived session)
- Answers: where the project stands, what the next release still needs, what the roadmap says.
- Reads files, not conversations: `docs/roadmap.md`, `docs/releases/`, `.specify/assessments/*/decision.md`,
  `.specify/bugs/*/`, `specs/*/tasks.md`, `docs/ref/board-runs/`, open pull requests.
- Writes only `docs/roadmap.md` (by its own rules: append, never rewrite `planned`) and release notes
  under `docs/releases/`. No code.
- Starts the group sessions Assess, Features and Bugs.

**Group sessions** (Assess, Features, Bugs)
- Write no code and stay short: take in, split, start a child session, archive.
- Assess: `/speckit-assess-intake`. Bugs: triage the report. Two or more matters get one slug and one
  child session each; the intake records the split.
- Features hands out spec numbers, and only Features. The next number is the highest under `specs/`
  plus one. No two specs share a number (`010-application-templates` and `010-website-overhaul`
  predate this rule and stay as they are).
- Child sessions are always started by their group, so that they are listed under it.

**Child sessions** (Assess: …, Spec NNN: …, Fix: …)
- Exactly one matter, one branch, one pull request.
- A child that finds two matters reports this to its group; it does not split itself.
- A spec child whose tasks need a physical board reaches it through Remote Control on the owner's
  computer. The run record goes to `docs/ref/board-runs/`, every number labeled `measured`,
  `emulated` or `estimated` (Principle IV). If board runs become regular, a group `Runs` is added.
- After the pull request is merged (for Assess: after `decide`), the session is archived.

## Principle XI in sessions

Claude is a development assistant here and nothing more. No session produces training data,
labels, evaluation judgments or any signal used to select a model, tune a threshold or choose an
architecture. A session that runs a board builds, flashes and records what the board reports;
choosing between models stays with the owner.

## Handoffs

**Assess → Features** (verdict `go`)
1. `/speckit-assess-decide` writes the handoff into `.specify/assessments/<slug>/decision.md`.
2. The Assess child sends this handoff as a message to the session "Features".
3. Features hands out the number and starts "Spec NNN: <name>" with `/speckit-specify` and the handoff.
4. The Assess child is archived. Sessions cannot move to another group, so a new session is always
   started instead of carrying on.

**Assess, verdict `kill`:** worthwhile offshoots go to `docs/roadmap.md` as dropped or planned items
with date and reason, then archive.

**Assess, verdict `needs-clarification`:** the session stays open until the questions are answered.

## Bugs

With the Spec Kit extension `bug`: `/speckit-bug-assess` → `/speckit-bug-fix` → `/speckit-bug-test`,
reports under `.specify/bugs/<slug>/`.

Threshold: a fix that changes the manifest contract (Principle IX, a new `caravan/vX.Y`), a budget
(Principle V), the dependency or extras budget or the verb set (Principle XII), or the export's
interface contract is not a bug fix but a feature. The Fix child then hands off to Features as above.
A fix that needs a constitution amendment goes to the owner first.

## Titles

| Session | Title |
|---|---|
| Main session | `Release` |
| Groups | `Assess`, `Features`, `Bugs` |
| Idea | `Assess: <slug>` (slug as under `.specify/assessments/`) |
| Feature | `Spec NNN: <name>` (as under `specs/`) |
| Defect | `Fix: <short>` (slug as under `.specify/bugs/`) |
