# Changelog

All notable changes to this skill system. Format based on
[Keep a Changelog](https://keepachangelog.com/); versioning is SemVer.

## [Unreleased]

### 2026-12-02: whiteboard

- `whiteboard`: new. A project's Whiteboard for mood boards and hand sketches: the starter layout (the object's views, a cut-out to drag and turn, the current options, a sketch area), reading a sketch back with `scripts/board_snapshot.py`, and putting the answer back next to it. From the layered tile stand round, where a sketch pad inside the picker page was too static.

### 2026-11-25: design-canvas

Changed:
- `design-canvas`: research for a niche product also opens the real sites of that field in the browser, since Mobbin rarely has them. A round says whether it is UX (structure changes) or UI (one structure, several looks), because a UI request answered with new layouts misses.

### 2026-11-22: 3d-print-design

Changed:
- `3d-print-design`: the handover checklist says what to do with a spool from another brand (Bambu's Generic preset of the same type and finish, checked against the label's temperature range) and that filament overrides tuned for one material don't carry over.

### 2026-11-17: hendri-figures

Added:
- `hendri-figures` (design): product and hardware figures. The Anatomy kit (third party, see `vendor.md`) builds the isometric model; `scripts/pen.mjs` redraws it as a static SVG in the pen look picked in rounds (Slate drawing, even hatching over a grey wash, stippled shadow, Brand ink notes on a curved line with an open ring). `scripts/bake.mjs` keeps two plain themes, line and tone.

- `hendri-figures`: `flat()` draws diagrams, front views and flow lines in the same hand without a model (`rrect`, `ring`, `poly`, `curve` build the shapes).

Changed:
- `hendri-slides`: the ruler runs along the bottom on a thin line, with small notches between the slide ticks, no purple marker and the slide number fixed at the right end. Content starts 152px from each side, figures fill a 1616 by 580 box and carry no Fig caption, every callout has a leader line, sticky notes are lifted, in brand violet ink and one text size. Hardware figures now point to `hendri-figures`.

### 2026-11-17: hendri-slides joins the repo

Added:
- `hendri-slides` (design): the slide rules that lived only in the Claude app. New in this version: no footer, a plain brand grey page, a ruler with one tick per slide that carries the page number to its left, and Blueprint line drawings with mono callouts as the default figure style.

### 2026-11-11: the skills session (23 skills to 15)

A scan of every Claude Code session from 2026-09-04 to 2026-11-11 (107 sessions) showed 15 of 26 skills never used, and the broad design skills not loading even when their topic came up (accessibility 0 of 12 times, framer-marketplace 0 of 9, motion-design 0 of 7). The working method also changed: UI is now designed in code and on the canvas, with no design-then-handoff step.

Removed (archived, not deleted; git has the history):
- `accessibility`: its four must-do rules moved to `global/AGENTS.md`, its checks to the accessibility lens of `ui-audit`.
- `ux-foundations`: its State Inventory moved to `design-system/references/STATES.md`.
- `design-context`: `design-system/references/CONTEXT.md` already does this.
- `design-research-synthesis`, `design-communication`, `prototyping`, `technical-design`, `design-to-react`: handoff-era skills, never used.
- `client-update`: the client previews replaced it; the "what to test" rules moved to the studio's own playbook.
- `framer-marketplace`: became `site-launch`.

Added:
- `site-launch`: metadata, share image, icons, the link preview, the hardening sweep and a health route, for any stack. Keeps the traps from `framer-marketplace` that are true everywhere and a short Framer note; the Marketplace listing parts and capture scripts are gone.
- `retro` (slash only): end-of-session lessons, each sorted into one home.
- `design-system/references/STATES.md`: the one list of component states (default, hover, pressed, focus, inactive, loading, invalid, empty, success). Five skills listed them before, under three sets of names.
- `scripts/usage.py`: uses per skill and per month from the transcripts.
- `./install.sh --check` now fails a SKILL.md over 500 lines.

Changed:
- Every description rewritten to about 300 characters: what the skill produces, "Use for:" in the words actually typed, and where it stops or what comes next. No "Expert skill for", no "any UI task".
- `machine-handoff` and `doc-acceptance-test` are slash only (`disable-model-invocation: true`), so they leave the session's list.
- `ui-audit`: the accessibility lens is now the full check (contrast numbers, keyboard, focus, names, live regions, zoom), and the audit starts with a fresh-eyes pass by a subagent where the tool has them.
- `ux-flows`: the appendix on publishing flows to FigJam boards is removed. Flows are drawn on a Flows page of the project's Design canvas instead, and `design-canvas` has that page in its stage table.
- `3d-print-design`: the lessons per kind of part moved to `references/lessons.md` (the file was 724 lines); SKILL.md keeps the rules, the checklists and an index.
- Pointers to retired skills (`design-systems`, `design-communication`) and one old token name fixed.
- `global/AGENTS.md`: a short "Every interface" section.
- After test-firing both skills on two live sites (2026-11-11): `ui-audit` now carries the fresh-eyes brief itself, says when the pass is worth its cost, asks for a browser that can emulate a viewport, and checks for controls hidden until scrolled into view and for overlays that ignore Escape; `site-launch` now says to measure the share image and icons from the published URL, that icons must be square, to parse tags properly (quotes inside values), and to check the card type, each language's tags and that the 404 page has a body.
- From a read of a friend's kit (see `vendor.md`): descriptions that say what a skill produces, and a closing "Next" line. Its queue scripts and worker agents were not adopted.

### Changed
- `./install.sh <group>` adds to the groups already installed instead of replacing them.
- Skills are grouped by workflow: `skills/core/`, `skills/design/`, `skills/web/`, `skills/3d-print/`, `skills/video/`. Links in the README follow; anyone linking to `skills/<name>/` needs `skills/<group>/<name>/`.
- `install.sh` replaces the single symlink: it links each skill of the chosen groups into `~/.claude/skills` and `~/.agents/skills`, so Codex, Cursor and other Agent Skills tools see them too, and tools that write into their skills folder no longer write into this repo. It also checks the skills against the spec and zips them for web uploads.
- `framer-marketplace`'s description trimmed to 945 characters (the spec allows 1024).

### Added
- `3d-print-design` lessons: the crisp lattice recipe (flat ribbons, no fillets, short line-end overlap), 45° fill under a flat band, and a clamping ramp for twist-locks, from the moss pole's round 10.
- `3d-print-design` lessons: twist-lock ramps are drawn as a small gap (the print adds 0.1 to 0.2 mm of squeeze), the click wears in, and each test needs a fresh mating part.
- `3d-print-design`: force an inner and outer brim on thin ring first layers, no notches through the first layer, and mark preset-missing keys like `brim_type` as changed.
- `3d-print-design` lessons: twist-lock squeeze corrected after a print (0.25 mm snapped pins; test 0.05 to 0.15 mm with joint-only rings).
- `3d-print-design`: "Lattice tubes drawn from lines" (pointed arches overlapping two rows up, loose line ends, finding over-air moves in the gcode, PETG stringing settings), from the moss pole's wisps.
- `tune-live` skill: a temporary panel (tune-panel, the studio's own, themed per brand) to find feel values, baked in and removed in one change. `motion-design` points to it.
- `codename` and `design-canvas` skills.
- `3d-print` group: `blender-workflow` and `3d-print-design`, moved in from the Blender workspace. The owner's own printer and filaments stay in that workspace's CLAUDE.md; the skill reads them from there.
- `global/AGENTS.md`: working preferences every session loads, wired up by `install.sh`.
- `vendor.md`: the third-party skills and how to reinstall them.

### Removed
- `wireframe` (retired 2026-11-06; `design-canvas` covers layout rounds now).

## Earlier, unreleased

### Changed
- `design-systems` became `design-system`, and gained the naming scheme it was missing. The old
  skill taught a three-tier token architecture with generic names (`--color-primary`,
  `--color-surface`); the new one names a variable for what it is for, how much weight it
  carries and when it applies — `--card-hover`, `--foreground-tertiary`, `--brand-secondary-pressed`
  — on three layers (background, card, foreground), with hover and pressed on anything that acts,
  one inactive set for anything switched off, and dark values under both hooks a project might
  set. Component tokens are gone: a component's decision is a level or a state, not a new role.
  Atomic Design, the component contract, the Carbon documentation template and governance stay,
  with states aligned to the scheme. Ships `references/NAMING.md`, a starter `tokens.css`, a
  Tailwind v4 mapping so utilities read as the names do, and a context block for a project's
  CLAUDE.md. Tool-agnostic by design: the names are the contract, and anything that reads CSS
  variables reads them as they are.

### Added
- `client-update` — the one-page artifact a client reads after work lands on staging. Two content
  sections and never a third: **Test**, actions with an expected result, and **Updates**, visible
  changes needing no action. It is deliberately not a changelog and not a status report — the
  reader has a minute, needs to know what to click, and is not the person who did the work.
  The rest of the skill is the identity: a hairline masthead so the page reads as an *issued*
  document rather than a message, and a stacked sign-off whose reasoning is recorded rather than
  asserted — a wordmark sharing a baseline with text sets cap height against x-height, and no size
  makes that look deliberate.

- `framer-marketplace` — the loop from a finished Framer component to a Marketplace listing:
  the pre-submission hardening sweep, listing screenshots, a recorded interaction loop, and the
  listing copy. Most of its value is the trap table, because every step here fails *silently* —
  the artifacts look plausible and are wrong. A dead preview server records Chrome's error page
  as a structurally perfect animation of nothing; identical md5s across a shot set mean the state
  params never applied; `--virtual-time-budget` fast-forwards timers but not the network, so a
  cold cache loses the imagery; a debug cursor left on leaks into a listing image. Each has a
  named guard. Ships two tools that need nothing installed: a recorder driving Chrome's DevTools
  protocol (`Page.captureScreenshot` polled on a clock — `startScreencast` yields one frame and
  stops in headless, whatever the throttling flags say) and an H.264 encoder built on
  AVFoundation, since there is no ffmpeg and `avconvert` cannot build video from stills.
  Extracted from four component builds; the accessibility item at the top of its preflight —
  *can a keyboard reach the link?* — comes from shipping a component where it could not.

- `doc-acceptance-test` — a method for validating documentation whose reader is a model rather
  than a person. Reading such docs only tells you whether they are clear to you; the question is
  what a model with no other context produces from them, and the failures are not where you would
  look. The method isolates a fresh agent with the docs and nothing else, briefs it to build
  something real (responsive layout, table, form control, status element — the awkward parts), and
  then asks for a four-part **critique of the documentation** rather than a report on the build:
  which rules constrained it, every value it had to invent, what was ambiguous or contradictory or
  wrong *checked against the shipped artifacts*, and what genuinely saved it from a mistake.
  Includes a brief-rotation table (each build shape probes a different seam), a severity order for
  triage that puts false claims above gaps because false claims are trusted, and anti-patterns —
  chief among them asking "did it work?", which always gets a yes.
  Extracted from three production runs against a generated design system, which between them found
  an invalid CSS shorthand that failed silently in every component recipe, a contrast claim that
  counted half its own warnings, status borders sitting at zero perceptual contrast, and a
  stylesheet that contradicted its own documentation about dark mode.

### Changed
- `ux-flows` — added a **"Publishing a flow to an infinite canvas"** appendix, turning the skill's
  previously nine-line documentation note into a full method: a canvas-independent flow model
  (screen/decision/lane/edge/hotspot/panel/spec-card), semantic edge roles bound to the project's
  own tokens rather than the tool's default swatches, the context-cluster + rail + phase-lane +
  sub-flow-band layout system, capture-pipeline principles (capture the real build, add a capture
  seed, pre-grant OS permissions, re-capture and swap the fill), the imperative-vs-declarative
  canvas-automation distinction with FigJam documented as the verified imperative case,
  explicit-magnet routing, a completeness checklist, and canvas anti-patterns.
  Spec-card *content* deliberately defers to `design-communication` rather than duplicating its spec
  template; the appendix owns only how a spec is rendered on a board. Also documents the two-track
  distinction — componentised design hand-off vs raw-capture flow documentation — since conflating
  them is the main way these boards fail. Extracted and generalised from three production flow-map
  boards built over 2026-07 (onboarding, trade, loans).

### Added
- `wireframe` — rapid layout/navigation design through inline HTML wireframe iterations
  rendered directly in conversation: ground in the product's real design tokens, diagnose
  the current structure with code evidence, research patterns (Mobbin/web) with citations,
  iterate ~5 distinct concepts per batch with honest costs, lock decisions explicitly, and
  save a living `wireframes.html` + decision-record pair in the project repo before any
  build. Extracted from the Shhhcribble Studio redesign sessions (2026-07-24/25).

## [0.2.0] — 2026-07-22

Consolidates three diverging copies (the published blog snapshot, desktop `.skill` bundles,
and the working set built up across Claude sessions) into one authoritative repo. The working
set was the most evolved and is the basis here.

### Added
- `ui-audit` — reviewing and critiquing existing UI as a first-class mode, with six lenses,
  severity ratings, and a prioritised report format. Collapses the old four-skill audit chain
  into one skill.
- `design-context` — cross-session design consistency via a paste-able context block.

### Removed
- `design-handoff` — dissolved into three skills that already owned adjacent territory,
  removing a boundary-overlap magnet:
  - Dev Mode prep, asset export, Figma craft → `prototyping`
  - Token architecture and the Figma-to-code token pipeline → `design-systems`
  - Acceptance criteria and behavioural specs → `design-communication`

### Changed
- Nine skills expanded with additional rules, examples, and anti-patterns relative to the
  v0.1.0 snapshot: `accessibility`, `content-ux-writing`, `design-communication`,
  `design-systems`, `design-to-react`, `motion-design`, `prototyping`, `technical-design`,
  `visual-ui`.
- README rewritten around the 14-skill set, with install instructions.

### Known follow-ups
- `motion-design` references `framer-motion`; the library is now `motion`.
- `design-systems`, `design-to-react`, `technical-design` assume Tailwind v3's config-file
  token model; revisit for v4's CSS-first `@theme`.
- `design-context` and the "System Context File" section in `design-systems` describe the same
  artifact; add a cross-reference to prevent drift.
- Trigger descriptions need a pass for sensitivity — Claude tends to under-trigger.

## [0.1.0] — 2026-02-12

Initial system as documented at
[hendri.design/notes/ai-skill-system-for-designers](https://hendri.design/notes/ai-skill-system-for-designers).

13 skills — Core UX (9): `ux-foundations`, `design-systems`, `ux-flows`, `visual-ui`,
`motion-design`, `content-ux-writing`, `accessibility`, `design-handoff`, `prototyping`.
Designer-Developer (4): `design-to-react`, `design-communication`, `technical-design`,
`design-research-synthesis`.
