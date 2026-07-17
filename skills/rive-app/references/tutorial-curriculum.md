# Complete Rive learning curriculum

## Contents

- How to use this curriculum
- The ten in-editor tracks
- Capstone
- Completion rubric

## How to use this curriculum

The logged-in Rive editor home exposed ten first-party learning tracks on 2026-07-17. Use each track as a practical lab, then apply the verification task below. Tutorial cards and availability can change; consult **Home > Learn Rive** and the official Learn Rive page for the live catalog.

Work in dedicated tutorial files. Do not alter a production file. After each track, name the file, create a revision, and record one transferable technique and one failure mode.

## 1. Quickstart Tutorial

Goal: understand the full editor loop by building an interactive menu.

Practice:

- identify toolbar, sidebar, Inspector, viewport, hierarchy, timeline, and state-machine graph;
- create and name an artboard and basic shapes/text;
- switch Design/Animate mode;
- key a simple animation and adjust easing;
- create a state machine and listener;
- preview and inspect the result.

Verification: reload the file and demonstrate a deterministic default state, one interaction, and a clean hierarchy without generic names.

## 2. Scripting

Goal: combine Luau code, design, data, and animation.

Practice:

- create a Node or Converter script;
- declare inputs and bind them in the editor;
- read a view model through context;
- emit a visible procedural result or converted value;
- inspect compiler diagnostics and debug output;
- move pure logic into a Util script and test it.

Verification: run tests, handle a missing input, and prove the script on the target runtime or state that runtime support remains unverified.

## 3. Responsive Layouts

Goal: build a component that resizes and reflows.

Practice:

- create nested Layout containers;
- configure direction, gaps, padding, alignment, sizing, min/max bounds, and wrapping;
- add long text and variable child counts;
- use scrolling or N-slicing where appropriate;
- add layout animation for reflow.

Verification: test minimum width, maximum width, portrait, landscape, dynamic resize, and runtime `Fit.Layout`.

## 4. Data Binding

Goal: create a stable designer-developer contract.

Practice:

- define a typed view model and several instances;
- bind number, boolean, string, enum, color, and trigger properties;
- drive a state-machine condition and a text run;
- add a converter;
- update a property from a listener and observe it from runtime/editor.

Verification: exercise default, empty, extreme, and rapidly changing values. Document exact names and directions.

## 5. Vector Feathering

Goal: soften path edges without rasterizing the design.

Practice:

- apply feathering to a suitable vector path;
- animate or bind the relevant parameters;
- compare visual result and cost against gradients/blur-like alternatives;
- inspect edge behavior at different scales.

Verification: use the Rive Renderer on a supported runtime. Document a fallback because feathering currently requires that renderer.

## 6. Design Mode vs. Animate Mode

Goal: understand structural values versus keyed values.

Practice:

- create assets in Design mode;
- key transform, fill, stroke, and path-related properties in Animate mode;
- inspect how creating/editing assets on an active timeline can add keys;
- select a state machine and compare editor behavior;
- use `U` to reveal selected keys.

Verification: intentionally create and then remove an accidental key; restore a correct default pose.

## 7. State Machine

Goal: build interaction logic from timelines.

Practice:

- create idle, hover/focus, pressed, disabled, and success/error states;
- connect transitions with explicit conditions;
- use at least one independent layer;
- add pointer and semantic listeners;
- drive logic from view model properties.

Verification: test rapid clicking, interruption, re-entry, disabled behavior, and clean idle self-pause.

## 8. Animation Mixing

Goal: layer independent motion without property conflicts.

Practice:

- combine two animation concerns on separate layers;
- define property ownership;
- use a blend state or parameterized mix;
- test mix extremes and midpoint;
- transition out when the blend is no longer needed.

Verification: demonstrate that one layer can change without corrupting the other and that idle CPU activity is not forced by an unnecessary active blend.

## 9. Events

Goal: understand legacy Events and the modern property-based replacement.

Practice:

- inspect how a timeline, transition, or listener signals an Event;
- observe it in a runtime if maintaining a legacy file;
- implement the equivalent with a trigger or persistent view model property;
- compare nested/component communication behavior.

Verification: prefer the data-binding version for new work and document why the legacy Event path remains only if compatibility requires it.

## 10. Run Anywhere

Goal: export one design and integrate it in a real runtime.

Practice:

- export a `.riv` runtime file;
- install the current target runtime;
- select the artboard/state machine and bind the view model;
- set fit/alignment or `Fit.Layout`;
- handle loading, resize, pause/resume, and cleanup;
- test an out-of-band asset if the product needs swapping or reuse.

Verification: run on the actual target device/platform, exercise data in both directions, and record package version, renderer, and evidence.

## Capstone

Build one production-shaped responsive control, card, onboarding step, game HUD, or character widget that includes:

- reusable component structure;
- at least three purposeful animation states;
- a view model with string, enum, boolean/number, and trigger data;
- responsive layout;
- pointer and semantic interactions;
- reduced-motion behavior;
- one tested script only if native features are insufficient;
- exported `.riv` integrated in one real runtime;
- measured file size and low-end/device validation;
- a named revision and complete handoff contract.

## Completion rubric

| Area | Pass condition |
| --- | --- |
| Editor fluency | Can locate and explain every major panel/mode |
| Authoring | Clean named hierarchy, optimized assets, reusable component |
| Animation | Intentional keys/easing; interruption and loop boundaries tested |
| Interaction | Deterministic state machine with accessible listener path |
| Data | Stable typed view model contract; edge cases tested |
| Layout | Real resize and `Fit.Layout` verified |
| Scripting | Correct protocol, diagnostics clean, pure logic tested |
| Runtime | Actual exported `.riv` runs on target runtime/device |
| Quality | Accessibility, reduced motion, performance, cleanup checked |
| Handoff | Exact names, versions, renderer, asset policy, limitations documented |

Official anchors: [Learn Rive](https://rive.app/docs/tutorials/learn-rive), [fundamentals](https://rive.app/docs/editor/fundamentals/overview), [runtime demos](https://rive.app/docs/runtimes/demos).
