# Quality and troubleshooting

## Contents

- Release gates
- Accessibility
- Performance
- Debugging decision tree
- Runtime failures
- Evidence standard

## Release gates

Require all applicable gates:

### Structure

- Stable names for runtime-addressed entities
- Correct active/main artboard
- No accidental keys or unused artboards
- Components used for reusable content
- Dependency graph understood
- Named release-candidate revision saved

### Behavior

- Default state deterministic
- Every state and transition reachable
- Rapid/repeated input and interruption tested
- Empty, error, extreme, and long-content data tested
- Layout tested at min/max and during resize
- Target runtime tested with the exported `.riv`

### Delivery

- Feature matrix and renderer checked
- Package/version documented
- Caching, asset loading, pause/resume, and cleanup implemented
- Accessibility and reduced-motion behavior verified
- Known limitations stated honestly

## Accessibility

Semantics can map Rive elements into web DOM or native accessibility trees, but availability may be Early Access or experimental on some runtimes. Verify current support.

For each meaningful element:

1. Add the correct role.
2. Provide a concise label; text can infer its content.
3. Bind dynamic value and state to the same view model used by the visual.
4. Mark disabled, selected, checked, expanded, or hidden states accurately.
5. Add semantic actions: Tap for activation, Increase/Decrease for adjustable controls.
6. Add pointer and semantic listeners to equivalent behavior.
7. Verify logical traversal order.

Test with VoiceOver on Apple platforms, TalkBack on Android, and Narrator/NVDA on Windows as applicable. Listen to labels, roles, values, state, and order; do not rely on editor inspection alone.

Reduced motion:

- detect host preference in the application;
- load a reduced-motion artboard/state machine or disable autoplay/pause as appropriate;
- preserve meaning and interaction when motion is removed;
- avoid flashing, vestibular parallax, and indispensable motion-only cues.

## Performance

Measure on the weakest supported device.

Editor/design checks:

- subset font glyphs;
- right-size raster dimensions and prefer WebP compression;
- simplify excessive vector vertices;
- use blend modes sparingly on web;
- minimize broad clipping and remove unused artboards;
- use Solo or data-bound component/artboard swaps to avoid rendering hidden variants;
- make static idle states truly idle;
- exit blend states when their work is done.

Runtime checks:

- cache decoded files shared by instances;
- use out-of-band assets when they reduce duplication or enable correct resolution;
- pause offscreen/backgrounded instances;
- cap simultaneous actively animated instances;
- clean up listeners and runtime objects;
- verify drawing-surface/device-pixel-ratio handling;
- profile file size, decode time, first frame, steady CPU/GPU, and memory.

The runtime can self-pause when a state machine has no looping animation or active blend state. Design for that behavior rather than running a long static loop.

## Debugging decision tree

### A control or panel is missing

1. Confirm the active artboard.
2. Confirm Design versus Animate mode.
3. Confirm timeline versus state-machine selection.
4. Confirm selected object type.
5. Search hierarchy and inspect parent visibility/solo/clipping.
6. Check current docs for plan, Early Access, or desktop-only requirements.

### A visual jumps or starts wrong

1. Inspect the design/default pose.
2. Reveal all keys for affected objects.
3. Check origin and transform spaces.
4. Check state entry, transition mix, and animation reset.
5. Check conflicting state-machine layers.
6. Test from a clean reload and after interruption.

### Interaction does not fire

1. Verify the target/hit area and pointer bounds.
2. Verify listener action and selected state machine.
3. Check overlapping objects and draw order.
4. Verify view model instance assignment.
5. Observe the property/trigger directly in the editor.
6. Test equivalent semantic action.
7. Verify runtime input forwarding and coordinate conversion.

### Bound data does not update

1. Confirm view model, instance, property name, and type.
2. Confirm binding direction and converter.
3. Check nested data context.
4. Rule out a listener cycle or second writer.
5. Subscribe/log at the model boundary.
6. Verify the runtime uses the same instance that the artboard consumes.

### Layout does not resize

1. Verify layout containers and child participation in the editor.
2. Test min/max constraints and fixed dimensions.
3. Use runtime `Fit.Layout`.
4. Trigger drawing-surface resize and device-pixel-ratio handling.
5. Check parent CSS/native constraints.

### Script fails

1. Run compiler diagnostics.
2. Inspect Debug panel/console.
3. Validate protocol signature and late inputs.
4. Guard all context and property lookups.
5. Run Test scripts for pure logic.
6. Check target-runtime scripting support and renderer.

## Runtime failures

- **File loads but feature is absent:** runtime is old, lite, legacy, or using the wrong renderer. Check feature support.
- **Blank canvas/view:** wrong artboard, zero container size, missing draw-surface resize, unsupported renderer, asset load failure, or disposed instance.
- **High memory:** oversized raster, embedded duplicate assets, unused artboards, too many decoded files or GPU contexts.
- **High CPU while idle:** looping timeline, active blend state, offscreen instance not paused, or script update loop.
- **Duplicate callbacks:** repeated subscriptions without cleanup or instance recreation.
- **Text missing:** font/glyph subset or out-of-band font resolution failure.
- **Older runtime partially works:** newer file features may be skipped while the rest loads; upgrade and re-test.

## Evidence standard

Accept evidence only from the relevant layer:

- editor screenshot for visual/editor state;
- hierarchy/data inspection for names and bindings;
- script test output for pure logic;
- runtime console/test for integration behavior;
- device screen recording or screenshot for target rendering;
- profiler or measured timings for performance;
- screen reader output for semantics.

State what was not tested. Never equate a clean export with a working integration.

Official anchors: [best practices](https://rive.app/docs/getting-started/best-practices), [semantics](https://rive.app/docs/editor/accessibility/semantics), [reduced motion](https://rive.app/docs/editor/accessibility/reduced-motion), [feature support](https://rive.app/docs/feature-support).
