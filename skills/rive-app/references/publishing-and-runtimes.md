# Publishing and runtimes

## Contents

- Output decision
- Runtime contract
- Runtime selection
- Shared integration rules
- Platform notes
- Handoff template

## Output decision

Choose the output from the user's destination:

- **`.riv` runtime export:** interactive asset for an app, site, or game. Runtime export may require a paid plan.
- **Embed URL/HTML embed:** fast no-code sharing on supported web platforms; confirm privacy and access intent.
- **Video/static export:** visual deliverable without runtime interaction.
- **Backup export:** editable/source preservation, not the same as a runtime binary.

Do not publish when a preview or backup was requested. Do not assume the latest editor feature is supported by the target runtime.

## Runtime contract

Record exact case-sensitive names:

```text
file: checkout-button.riv
artboard: CheckoutButton
state_machine: Main
view_model: CheckoutButton
default_instance: default
properties:
  label: string, app -> Rive
  status: enum[idle|loading|success|error], app -> Rive
  pressed: trigger, Rive -> app
fit: Layout
renderer: target-specific choice
assets: embedded font; product image out-of-band
reduced_motion: alternate state machine ReducedMotion
```

Also document animations, nested models, lists, enum values, defaults, nullable/empty behavior, loading/error states, and subscription cleanup.

## Runtime selection

Use the official runtime for the actual host:

- Web JavaScript/WASM
- React
- React Native, including the documented Expo path
- Flutter
- Apple platforms via SwiftUI/UIKit/AppKit
- Android
- Unity
- Unreal Engine
- C++
- Defold or documented community runtimes when appropriate

Check the current feature-support matrix and renderer guide. Stay on the latest practical runtime version for feature compatibility, fixes, and performance.

Vector Feathering currently requires the Rive Renderer. Lite, legacy, and community runtimes can intentionally omit features. Do not infer parity from the fact that a `.riv` file loads.

## Shared integration rules

Every integration should cover:

1. Install the current package from its canonical registry/repository.
2. Load the `.riv` from an intentional local, remote, or cached source.
3. Select the artboard and state machine explicitly when more than one exists.
4. Bind or instantiate the correct view model instance.
5. Set fit/alignment; use `Fit.Layout` for editor-authored responsive layouts.
6. Subscribe to view model changes/triggers and retain unsubscribe handles.
7. Resize for container and device-pixel-ratio changes where the runtime requires it.
8. Pause offscreen or when reduced motion/visibility requires it.
9. Clean up/dispose/unmount the runtime object and listeners.
10. Test loading, offline/error behavior, background/foreground, resize, navigation, and repeated mount/unmount.

Cache decoded files when many instances use the same asset. Prefer out-of-band images, fonts, or audio when reuse, dynamic swapping, or binary size matters.

## Platform notes

### Web and React

- Choose Canvas, canvas-lite, or WebGL2/Rive Renderer based on feature and performance needs.
- Size the drawing surface for CSS size and device pixel ratio.
- Avoid too many independent WebGL contexts; consider shared/cached resources and the renderer guidance.
- Pause when offscreen using visibility/intersection logic.
- Preload WASM when first-render latency matters.
- In React, release the instance on unmount and avoid re-instantiating on every render.

### React Native and Expo

- Verify the documented Expo support path and native SDK versions.
- Test both iOS and Android; do not treat simulator success as device proof.
- Exercise app backgrounding, navigation unmount, asset bundling, and error handling.

### Flutter

- Use the current package guidance; the package may publish recommended dev releases during active runtime transitions.
- Initialize native support before first visual when recommended.
- Dispose controllers/resources and test Impeller/renderer-specific guidance on target devices.

### Apple

- Follow the current Swift-first API and migration status; legacy APIs may be maintenance-only.
- Keep UI operations on the main actor where the API requires it.
- Test SwiftUI/UIKit/AppKit lifecycle, VoiceOver semantics, memory, and backgrounding.

### Android

- Use the current runtime rather than legacy APIs for new work.
- Test lifecycle, caching, asset loading, TalkBack semantics, and low-end devices.

### Unity and Unreal

- Verify engine/plugin version compatibility and renderer setup.
- Test world-space and UI-space rendering as applicable.
- Bind gameplay data through view models; clean up observers.
- Profile CPU/GPU and texture/memory behavior in a built player, not only the editor.

### C++

- Own file bytes, decoded file, artboard instances, renderer, and command/render loop lifetimes explicitly.
- Forward pointer events in artboard coordinates.
- Use the command queue/server path when driving Rive from another thread.

## Handoff template

```markdown
## Rive handoff

- Source file/revision:
- Runtime `.riv`:
- Target runtime and version:
- Renderer:
- Artboard:
- State machine / animations:
- View model / default instance:
- Property contract:
- Fit / alignment / layout scale:
- Asset loading policy:
- Cache policy:
- Pause/resume and cleanup:
- Accessibility / reduced motion:
- Tested devices and containers:
- Known limitations:
```

Official anchors: [runtime export](https://rive.app/docs/editor/exporting/exporting-for-runtime), [runtime start](https://rive.app/docs/runtimes/getting-started), [feature support](https://rive.app/docs/feature-support), [renderer choice](https://rive.app/docs/runtimes/choose-a-renderer/overview), [runtime sizes](https://rive.app/docs/runtimes/runtime-sizes).
