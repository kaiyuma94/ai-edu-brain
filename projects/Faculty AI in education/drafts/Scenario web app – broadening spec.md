---
type: draft
date: ""
date_estimated: false
language: en
project: "[[Faculty AI in education]]"
status: draft
summary: "Technical spec to let scenarios start at any corner of constructive alignment, with repair or opportunity posture."
raw: "[[raw/my-archive/VIsion and follow-up/Changes to scenarios webapp]]"
created: 2026-12-11
updated: 2026-12-11
---
# Scenario web app – broadening spec

# Broadening the scenario collection — technical spec

Status: proposal for a later implementation pass. Written so an agent can pick it up. Language: English (code + comments in English, as in the repo). Deliver via a feature branch as before.

## Context

Currently every scenario is framed as a **vulnerable assessment (toets) to repair**. We are broadening the tool so a scenario can start at **any corner** of constructive alignment — objective (leerdoel), learning activity (leeractiviteit), or assessment (toets) — and from either **posture**:

- `repair` — an assessment is no longer valid (the current, defensive framing).
- `opportunity` — AI enables or requires something new (a generative framing: "how can I improve this?").

Examples of new scenarios: an **activity** entry with an `opportunity` posture (AI enriches a learning activity — e.g. asynchronous chatbot casuïstiek to practise clinical reasoning); an **objective** entry (a new or changed objective — e.g. applied AI literacy — that drives the activity and assessment top-down).

Key point: the **ripple / alignment mechanic does not change**. It already visualises "a change in one corner moves the others" and is entry-agnostic. We only make the entry point visible and generalise the framing text. Do not rebuild the ripple.

Reference files: `src/data/scenarios.js`, `src/data/translations.js`, `src/data/principles.js`, `src/components/ScenarioDetail.jsx`, `src/components/AlignmentBar.jsx`, `src/components/AdaptationDetail.jsx`, `src/components/ScenarioCard.jsx`, `src/App.jsx` (contains `ScenarioIndex`).

## 1. Data model — `src/data/scenarios.js` (additive, backwards-compatible)

Add per scenario:

- `entry: 'assessment' | 'activity' | 'objective'` — where the change originates. Default `'assessment'` when absent.
- `posture: 'repair' | 'opportunity'` — default `'repair'`.
- `objectiveRole: 'anchor' | 'driver'` — default `'anchor'`. For `entry: 'objective'` scenarios the objective is the driver (it is the thing that changed), not a fixed anchor.

Generalise the second framing section. Today `vulnerabilities: {en,nl}[]` means "why the assessment is vulnerable". Keep it, and add an optional parallel `opportunities: {en,nl}[]` (same shape) for `opportunity` scenarios. The detail component renders whichever is present, with the matching heading.

Adaptations keep their current shape (`activity`, `assessment`, `objectiveShift`, `limitation`, `meters`) — they already move any subset of corners, so they support any entry with no schema change.

Backfill the five existing scenarios with `entry: 'assessment'`, `posture: 'repair'`, `objectiveRole: 'anchor'`.

### Meters

`meters.aiResistance` is meaningful for repair scenarios but weak for opportunity ones ("AI-resistance" does not fit an activity you are deliberately building around AI). Recommended approach: add an optional `meters.learningGain: 'low' | 'medium' | 'high'`. The card shows `aiResistance` when present, otherwise `learningGain` (label "Leerwinst" / "Learning gain"). Keep `teacherLoad` and `implementability` unchanged. This keeps three comparable meters while letting the third adapt to the scenario's posture.

## 2. Components

- `ScenarioCard.jsx` — show an **entry tag** (Objective / Activity / Assessment), a small pill coloured by corner (violet / amber / teal, matching `AlignmentBar`). Optionally a posture hint.
- `App.jsx` → `ScenarioIndex` — add a **filter** above the grid (segmented control or chip row) to filter by entry corner (and optionally posture). Filter the `scenarios` array before mapping to cards.
- `ScenarioDetail.jsx`:
    - The "Situatie" view's second section heading is posture-driven: `repair` → existing `whyVulnerable` ("Waarom is de opdracht kwetsbaar") over `scenario.vulnerabilities`; `opportunity` → new heading `theOpportunity` ("De kans") over `scenario.opportunities`.
    - Objective block: when `objectiveRole === 'driver'`, label it as the change ("Dit leerdoel is nieuw / verandert" / "This objective is new / changing") instead of the fixed-anchor presentation.
    - Pass `scenario.entry` to `AlignmentBar` as the entry corner.
- `AlignmentBar.jsx` — add an `entryCorner` prop and render a small **"start here"** marker on that corner (a label or a distinct ring), so the reader sees where the change begins and how it ripples outward. Keep the existing `activeCorners` highlight behaviour untouched.
- `AdaptationDetail.jsx` — render the third meter as `aiResistance` or `learningGain` per the data (see Meters). Nothing else changes.

## 3. Translations — `src/data/translations.js` (nl + en)

Add:

- Entry-corner names for tags/filter — reuse `objectiveLabel` / `activityLabel` / `assessmentLabel`.
- Filter labels: `filterAll` ("Alle" / "All"), `filterStartsAt` ("Begint bij" / "Starts at").
- Posture heading: `theOpportunity` ("De kans" / "The opportunity"). (`whyVulnerable` already exists.)
- "Start here" marker: `startHere` ("start hier" / "starts here").
- Objective-role labels: `objectiveDriver` ("Dit leerdoel verandert" / "This objective is changing").
- New meter label: `meterLearningGain` ("Leerwinst" / "Learning gain").

## 4. Principles

The four design moves (`src/data/principles.js`) need no change. Note that move 4 — "make critical AI use a learning objective" — is exactly the `objectiveShift`, and it is the natural centre of gravity for activity- and objective-entry scenarios.

## 5. Landing copy

The landing already frames the tool around alignment (assessment ↔ activity ↔ objective). If the broadening ships, revisit `homeDescription2` so it does not imply the scenarios only ever start from a vulnerable assessment (e.g. "Elk scenario begint bij een verandering — in de toets, de leeractiviteit of het leerdoel — en laat zien hoe die doorwerkt in de andere twee.").

## 6. Backwards compatibility & rollout

All new fields are optional with safe defaults (`entry: 'assessment'`, `posture: 'repair'`, `objectiveRole: 'anchor'`, no `opportunities`, no `learningGain`). Existing scenarios render exactly as today until backfilled. Ship the model + one new scenario of each new entry type first, verify with a build and screenshots, then add the rest.

## Out of scope / decisions for the implementer

- Final meter taxonomy for opportunity scenarios (`learningGain` vs a richer set).
- Whether to filter by posture as well as entry.
- Whether the "start here" marker animates the ripple direction (entry → others). Keep it static first.
- The Generator is not touched here; aligning it to the four moves and to entry/posture is a separate task.

---
Wiki summary: [[Kai - AI Onderwijs Herontwerp scenario collection]]
Idea extracted: [[Redesign can start at any corner of constructive alignment]]
