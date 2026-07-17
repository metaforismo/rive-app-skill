---
name: rive-app
description: Create, edit, animate, script, validate, export, and integrate production Rive experiences in the Rive web or desktop editor. Use for .riv authoring; vector design; artboards, components, text, assets, bones, meshes, constraints, joysticks, layouts, timelines, keys, easing, state machines, listeners, data binding, view models, Luau scripts, WGSL shaders, accessibility, optimization, collaboration, publishing, embeds, and runtime handoff to Web, React, React Native, Flutter, Apple, Android, Unity, Unreal, C++, or supported integrations. Also use to inspect or operate a logged-in Rive editor through browser automation, troubleshoot Rive files and runtimes, review Rive architecture, or plan a designer-developer contract.
---

# Rive App

Build the real interactive asset that ships, not a visual mockup. Treat the Rive file, its data contract, and its runtime integration as one system.

## Route the request

Read only the references required for the task:

- Operate the editor, manage files, collaborate, use shortcuts, or recover safely: read [editor-operations.md](references/editor-operations.md).
- Draw, import, organize, rig, animate, or build reusable components: read [authoring-and-animation.md](references/authoring-and-animation.md).
- Build responsive layouts, state machines, listeners, or data binding: read [interaction-and-data.md](references/interaction-and-data.md).
- Write Luau, a custom protocol, tests, a path effect, or a WGSL shader: read [scripting.md](references/scripting.md).
- Export, embed, choose a runtime, or prepare a developer handoff: read [publishing-and-runtimes.md](references/publishing-and-runtimes.md).
- Audit accessibility, performance, correctness, or release readiness: read [quality-and-troubleshooting.md](references/quality-and-troubleshooting.md).
- Learn or teach Rive systematically: read [tutorial-curriculum.md](references/tutorial-curriculum.md).
- Verify a volatile fact or find the canonical page: read [official-sources.md](references/official-sources.md).

For broad creation requests, read the first six references. For a narrow request, do not load unrelated references.

## Choose the control surface

1. Prefer the official Rive MCP when the Rive desktop Early Access editor is open and its tools are available. It can inspect and edit scene hierarchy, artboards, shapes, layouts, animations, state machines, data binding, scripts, and shaders.
2. Otherwise, use the explicitly requested browser. If the user identifies the in-app browser, use the Browser skill and preserve its logged-in session.
3. Expect the web editor to expose much of its interface through a canvas. Use screenshots and coordinate interaction when the accessibility tree is sparse. Observe after every state-changing action.
4. Use official documentation for semantic knowledge. Do not infer current feature support, pricing gates, runtime versions, or migration status from memory.
5. Use runtime code and local tooling for integration tests. Do not try to prove runtime behavior from the editor preview alone.

Never inspect browser cookies, tokens, local storage, passwords, or session files. Never modify an unrelated user file. Create a dedicated file or duplicate before exploratory work.

## Start with a production brief

Resolve these facts before substantial authoring. Ask only for information that cannot be inferred safely.

- Outcome: what the experience communicates or lets a user do.
- Target surfaces: web, mobile, game engine, video, static, or embed.
- Container behavior: fixed, responsive, scrollable, or art-directed breakpoints.
- Interaction model: pointer, touch, keyboard, gamepad, runtime data, or autonomous motion.
- Data contract: values entering Rive, values leaving Rive, ownership, defaults, and persistence.
- Accessibility: semantic roles, labels, focus behavior, reduced motion, contrast, and alternate content.
- Performance envelope: target devices, number of simultaneous instances, file-size expectation, and frame-rate goal.
- Deliverables: editable source, `.riv`, embed URL, runtime code, video/static export, screenshots, and handoff notes.
- Plan constraints: workspace, plan-gated features, collaboration requirements, and deadline.

Record explicit acceptance criteria. For an interactive deliverable, include visual states, transitions, data cases, input methods, resize cases, reduced-motion behavior, and target-runtime evidence.

## Execute the end-to-end workflow

### 1. Protect the workspace

- Identify the active workspace, project, file, and artboard before editing.
- Duplicate or create a revision before risky changes to an existing file.
- Give the file, artboards, animations, state machines, view models, properties, scripts, and assets stable descriptive names.
- Keep experimental work isolated from production files.

### 2. Design the contract first

- Define one primary view model per reusable experience unless the domain clearly needs nested models.
- Prefer view model properties for new runtime communication. Inputs and general events remain useful for legacy compatibility but are deprecated as the primary contract.
- Assign types, defaults, enum values, nested models, and list item models before wiring many bindings.
- Decide whether each rule belongs in runtime code, data binding/converters, a state machine, a constraint, or a script.
- Keep runtime-facing names stable even when the visual hierarchy changes.

### 3. Build the visual system

- Establish artboard dimensions, origin, background, clipping, and responsive intent.
- Build reusable components before duplicating complex visuals.
- Use procedural paths while they remain editable; convert only when custom vertex control is required.
- Organize hierarchy by meaning and transform responsibility, not accidental creation order.
- Import only suitable assets; optimize raster dimensions, font glyph sets, vector vertices, and audio before release.
- Use bones, meshes, joysticks, constraints, solos, and trim paths intentionally. Avoid rig complexity that adds no controllable behavior.

### 4. Animate deliberately

- Finish structural design in Design mode. Avoid creating assets on an active timeline because changes may be keyed automatically.
- Create small, named timelines with explicit loop, one-shot, or ping-pong intent.
- Key the minimum properties needed; reveal and inspect all keyed rows before handoff.
- Shape motion with interpolation and timing rather than excess keys.
- Use animation mixing only when layers need independent concurrent behavior.
- Verify start, interruption, reverse, loop boundary, and exit behavior.

### 5. Add interaction and data

- Build state-machine graphs from named states, transitions, layers, and listeners.
- Prefer listeners that update view model properties. Use trigger properties instead of general events for new notification flows.
- Use constraints for direct visual/spatial relationships; use data binding when runtime data, shared dependencies, or conversion logic is involved.
- Bind semantic state and visual state to the same underlying data.
- For responsive UI, author Layout containers and test min/max sizes, wrapping, gaps, padding, alignment, scrolling, N-slicing, and layout animation.
- Test pointer and non-pointer paths. A clickable target also needs an equivalent semantic action when accessibility applies.

### 6. Script only where it earns its complexity

- Prefer native editor features for ordinary layout, animation, binding, and transitions.
- Use Luau for reusable procedural behavior, custom converters, custom listener actions, transition conditions, path effects, or layouts.
- Declare inputs and outputs explicitly. Treat them as public API.
- Handle missing context and late-bound inputs safely.
- Remove listeners during cleanup and avoid per-frame allocation where possible.
- Add Util/Test scripts for nontrivial logic. Review generated code before trusting it.
- Use WGSL only when the target renderer supports the shader path and the effect materially justifies the compatibility cost.

### 7. Validate in layers

Validate in this order:

1. Editor structure: names, hierarchy, unused artboards/assets, hidden keys, dependencies, and revisions.
2. Visual behavior: default pose, every state, transition, animation boundary, and mixed layer.
3. Data behavior: all property types, defaults, invalid/empty/extreme values, list changes, and nested instances.
4. Input behavior: pointer, touch, keyboard, semantic action, and gamepad where applicable.
5. Responsive behavior: smallest, largest, portrait, landscape, and dynamic resize.
6. Accessibility: roles, labels, values, states, order, tap/increase/decrease actions, and reduced motion.
7. Runtime behavior: actual target package, renderer, latest supported version, device, loading path, pause/resume, cleanup, caching, and asset loading.
8. Performance: file size, memory-heavy raster dimensions, simultaneous instances, low-end device behavior, offscreen pausing, and idle self-pause.

Do not call work complete based only on editor playback.

### 8. Publish and hand off

- Choose the correct output: backup source, `.riv` runtime export, video/static export, or embed URL.
- Check current plan requirements and feature support before promising an output.
- Keep the runtime current; newer editor files may load in older runtimes while silently skipping unsupported features.
- Hand off exact names for file, artboard, state machine, view model, instance, properties, animations, and assets.
- Document fit/alignment or `Fit.Layout`, renderer choice, loading/caching strategy, asset policy, reduced motion, and cleanup lifecycle.
- Include a minimal integration example for the actual target runtime, not generic pseudocode.
- Save a named revision and preserve the editable source.

## Apply architectural defaults

Use these defaults unless requirements justify a different choice:

- Prefer data binding/view models over direct hierarchy lookups, legacy inputs, or general events.
- Prefer components over duplicated artboards or groups.
- Prefer constraints for simple spatial coupling and data binding for shared or runtime-controlled values.
- Prefer one-shot idle states that allow the runtime to self-pause.
- Prefer out-of-band assets when reuse, swapping, or binary size matters.
- Prefer WebP for embedded raster assets when quality allows.
- Prefer current runtimes and verify the feature-support matrix before selecting a lite or legacy build.
- Prefer reduced-motion variants over merely slowing complex motion.
- Prefer a saved revision before migration or large structural edits.

## Handle irreversible or external actions

Creating files, revising a user-scoped tutorial file, or editing a user-designated Rive file is within an explicit authoring request. Ask immediately before:

- deleting a nontrivial file, workspace, project, artboard, revision, or published asset;
- changing workspace membership, roles, billing, plan, sharing, or public marketplace state;
- publishing or overwriting a production embed/runtime artifact when the target was not explicit;
- enabling a paid AI action that may consume workspace credits when the user did not ask for it.

## Report completion with evidence

Return:

- what was created or changed;
- the exact file/artboard/state-machine/view-model names;
- which editor, runtime, renderer, and device paths were tested;
- accessibility and performance checks performed;
- outputs produced and where they live;
- limitations, plan gates, early-access features, or untested paths;
- the next safe action if an external publish or destructive step remains.

Never claim “production-ready” without target-runtime evidence.
