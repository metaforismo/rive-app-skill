# Authoring and animation

## Contents

- Scene architecture
- Drawing and assets
- Text and components
- Rigging and manipulation
- Timelines and keys
- Animation mixing
- Authoring checklist

## Scene architecture

Treat an artboard as a scene root with its own hierarchy, animations, state machines, and data context. Only the active artboard's hierarchy and animations are surfaced, so confirm it before diagnosing missing content.

Set artboard dimensions, origin, background, clipping, main-artboard status, and responsive intent early. Changing origin after keying can displace animated objects.

Use hierarchy layers for semantic ownership:

- `visual/` for renderable paths, images, and text;
- `rig/` for bones, controls, constraints, and transform spaces;
- `interaction/` for hit targets and listener targets;
- components for reusable units;
- clear names instead of generic `Group`, `Path`, or `Rectangle` labels.

Do not encode runtime contracts in fragile hierarchy paths. Bind view model properties to editor elements and let runtime code address the model.

## Drawing and assets

- Use procedural shapes while rectangle, ellipse, polygon, star, or corner parameters remain useful.
- Use custom paths and the Pen tool for bespoke contours. Keep vertex counts economical.
- A shape can combine paths, fills, and strokes. Multiple fills and strokes are supported; name important elements.
- Use groups for organization and additional transform spaces.
- Use clipping narrowly. Whole-artboard clipping can cost more than clipping the relevant group.
- Use trim paths for reveal/draw-on effects rather than manually animating many segments.
- Use Solo when only one child variant should render. For more complex, non-rigged skins, prefer data-bound artboard/component swapping.

Import assets by dragging them into the editor. Common sources include SVG/vector, PNG/JPG raster, layered PSD, JSON, fonts, and audio. Verify current importer limits before promising fidelity.

Optimize before release:

- resize raster images to realistic display dimensions;
- compress embedded raster assets, preferring WebP where suitable;
- subset fonts to required glyphs;
- simplify excessive imported vector vertices, especially AI-traced art;
- remove unused artboards even though unused assets outside artboards are not compiled into runtime output;
- decide embedded versus out-of-band asset policy explicitly.

## Text and components

- Separate text objects, runs, and styles so content, typography, and animation can evolve independently.
- Bind runtime-changing copy through a string view model property instead of directly searching a text run by hierarchy name.
- Account for localization expansion, multiline wrapping, bidirectional text, missing glyphs, and dynamic font loading.
- Use text modifiers for character, word, line, or glyph-level motion rather than creating one object per letter.

Use components for reusable artboards and animations. Source changes propagate to instances. Expose variation through data binding, nested view models, or component properties rather than duplicating components.

## Rigging and manipulation

Choose the simplest mechanism that expresses the intended control:

- **Transform spaces/groups:** isolate coordinate systems or add a pivot.
- **Bones:** create a skeletal hierarchy for articulated motion.
- **Meshes:** deform vector or raster content organically; bind vertices to bones intentionally.
- **Joysticks:** expose compact 2D pose controls for eyes, mouths, hands, or character poses.
- **Constraints:** maintain direct spatial relationships.
- **Solos:** render exactly one sibling variant.

Constraint selection:

- translation, rotation, scale, or transform constraint: copy or limit corresponding transforms;
- distance constraint: maintain near/far/exact distance;
- follow-path constraint: keep an object on a path;
- IK constraint: solve a bone chain toward a target;
- scroll constraint: coordinate scroll behavior.

Keep rigs inspectable. Prefer a few high-level controls over keying many leaf objects. Test minimum/maximum controls and mirrored or flipped poses.

## Timelines and keys

Design mode prepares graphics and rigs. Animate mode exposes animations, timelines, key buttons, and the state-machine graph. Switch with `Tab`.

Avoid creating or structurally editing graphics while a timeline is selected: property changes may be keyed automatically. A selected state machine behaves more like Design mode, but large structural changes still belong in Design mode.

For each timeline:

1. Give it a behavioral name such as `idle`, `press`, `success`, or `loading-loop`.
2. Decide one-shot, loop, or ping-pong behavior.
3. Set intentional duration and frame rate.
4. Key only properties that change.
5. Inspect interpolation between every pair of keys.
6. Check overshoot, settling, and loop seams.
7. Reveal keyed rows with `U` and remove accidental keys.
8. Test from a clean default pose and after interruption by another animation.

Use transform origins deliberately. Use stepped interpolation for discrete visual swaps, linear for constant-rate motion, and eased curves for natural acceleration. Avoid compensating for a broken rig with dense keys.

## Animation mixing

Use state-machine layers when independent animation concerns must run together, for example locomotion plus facial expression. Define which properties each layer owns. Conflicting layers can produce hard-to-debug blending.

Use blend states for parameterized motion only while their mix must remain active. Transition out or exit when complete; an active blend state can prevent self-pausing.

Verify:

- layer order and property conflicts;
- simultaneous transition behavior;
- interruption and re-entry;
- one-shot completion and exit;
- default-state determinism;
- visual result at mix extremes and midpoint.

## Authoring checklist

- [ ] Stable file, artboard, component, and hierarchy names
- [ ] Correct artboard origin, dimensions, clipping, and main status
- [ ] No accidental timeline keys
- [ ] Minimal vector vertices and right-sized raster assets
- [ ] Font glyph coverage and localization expansion tested
- [ ] Reusable visuals implemented as components
- [ ] Rig controls named and bounded
- [ ] Timeline behavior and interpolation explicit
- [ ] Mix layers have non-overlapping ownership where possible
- [ ] Default pose and default animation/state machine verified
- [ ] Unused artboards and production-dead content removed

Official anchors: [fundamentals](https://rive.app/docs/editor/fundamentals/overview), [Design vs Animate](https://rive.app/docs/editor/fundamentals/design-vs-animate-mode), [animate mode](https://rive.app/docs/editor/animate-mode/animate-mode-overview), [manipulating shapes](https://rive.app/docs/editor/manipulating-shapes/manipulating-shapes), [best practices](https://rive.app/docs/getting-started/best-practices).
