# Concept: Editing an existing manifest with caravan init

- **Slug**: init-edit-manifest
- **Created**: 2026-12-08
- **Recommended option**: B — edit in place, exact or refuse (after feature 015 and the amendment)

## Options

### Option A — Not now: keep the roadmap item, document the workaround

- **Sketch**: Nothing is built. The how-to for `init` gains a short note: to use `init`'s proposals
  for a change, run it to a new file and copy the part across; `validate` checks the result. The
  roadmap row stays `planned`, its target moved from v0.1 to "after 1.0.0", when manifests live
  across releases and the need would show.
- **Appetite**: small (hours).
- **Trade-offs**: wins — no amendment, no new code path that writes into an author's file, nothing
  built against an `init` that feature 015 is rewriting. Sacrifices — the FR-026 changes stay
  manual; the owner's stated wish is deferred, not met.
- **Rabbit holes**: none.

### Option B — Edit in place, exact or refuse

- **Sketch**: `init` is pointed at an existing manifest and the data it names. It shows that
  manifest the way feature 015 shows a proposal — every item at once, with the data profile and
  memory per board — and the author adjusts items as in 015's "adjust" step. Only the items `init`
  already asks about can be changed (FR-026's column and board among them); every other field is
  shown read-only and carried through untouched. On writing, only the lines carrying changed values
  differ; everything else stays byte for byte. Before offering any change, `init` checks that it
  can reproduce the file exactly; a file it cannot (CRLF endings, a `---` marker, mixed
  indentation, trailing whitespace — the measured cases) is refused with the reason and the
  hand edit that makes it editable, never reformatted. A manifest of another `caravan/vX.Y` is
  refused as `validate` refuses it. The edited bytes pass `validate` before the file is replaced
  atomically, as a new manifest does today. Works without a terminal, with the changes given as
  options, as every `init` answer does.
- **Appetite**: medium (one to two weeks), on top of feature 015.
- **Trade-offs**: wins — `init`'s help for later changes, with a promise that is testable byte for
  byte; no new dependency (`ruamel.yaml` round-trip is installed and measured exact on all four
  examples); reuses 015's whole-manifest view instead of a second interface. Sacrifices — needs a
  constitutional amendment touching IX's core promise; some hand-written files are refused;
  fields outside `init`'s questions (`trainer`, `split`, `formats`, …) are not editable through it.
- **Rabbit holes**:
  - **Comment ownership on removal** (measured): a comment line above a key belongs, in the
    library, to the key before it. Removing an input column or a board can delete the comment of
    its neighbour or orphan its own. Bound it: removal of an item that carries or neighbours a
    comment either moves comments by a fixed, tested rule or is refused for that item.
  - **Inserting** a new column or board in the author's style (flow vs. block, position) — follow
    the style of the sibling items; refuse when siblings disagree.
  - **Changes that ripple**: a new column can change the proposed window, template parameters or
    budget. Bound it: rippled items are shown as proposals the author accepts one by one, never
    written silently.
  - **Depending on 015's interface** before it merges.

### Option C — A full manifest editor

- **Sketch**: every field of the schema is editable through `init`, any YAML file the parser
  accepts is accepted, and layout is preserved "as well as possible", normalising what cannot be
  kept.
- **Appetite**: large (months).
- **Trade-offs**: wins — complete coverage. Sacrifices — `init` becomes a second way to describe a
  model, which XII's bounds exist to prevent; "as well as possible" is not testable and is exactly
  the silent reformatting Principle IX guards against; questions for every field contradict "asks
  only for what a stage reads" and feature 015's "fewer questions".
- **Rabbit holes**: everything in B, for every field; a schema-driven form for `trainer`,
  `split`, `export`; image inputs.

## Recommendation

**Option B, sequenced after feature 015 merges and after the owner amends the constitution.**
It is the only option that meets all four goals in `problem.md` — `init`'s help for a change,
the author's text kept, an ordinary validated manifest, nothing changed unasked — and its central
promise ("only the edited lines change, or the file is refused") is checkable byte for byte, which
the measurements show the installed library can keep on every shipped example. C fails the
"nothing changed unasked" goal and XII's bounds. A meets none of the goals but is the honest
fallback if the owner judges the need not present before 1.0.0 (research: no observed demand
beyond the owner's statement). Which of A and B applies is the owner's call, together with the
amendment.

## Out of Scope (for the recommended option)

- Migration of older `caravan/vX.Y` manifests (refused, Principle IX).
- Fields `init` does not ask about today; they are carried through unchanged.
- Image and frame inputs.
- Reformatting, normalising, converting line endings.
- A full-screen interface (feature 015 removes it; if it does not merge, the line dialogue only).
- Any change to how stages load a manifest.

## Assumptions to Validate

- Feature 015 (PR #30) merges with its whole-manifest view and "adjust one item" step; if it does
  not, B is re-shaped against 013's question-by-question dialogue.
- The owner accepts an amendment that lets `init`, on the author's explicit request, write a
  changed version of their file — while Principle IX keeps forbidding any rewrite on load.
- "Refuse what cannot be kept exactly" is an acceptable meaning of "keeping layout".
- The exact-reproduction check (load, dump unchanged, compare bytes) catches every file the library
  would alter, beyond the measured cases; the spec should test it on a corpus wider than four files.
- Changing only `init`'s fields covers the real edits (FR-026 names a column and a board; nothing
  else is on record).
- An agent changing a manifest is served by editing the YAML and running `validate`, so B need not
  be designed for agents beyond the non-terminal mode every verb has.
