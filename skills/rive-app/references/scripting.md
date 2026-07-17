# Rive scripting

## Contents

- When to script
- Language and lifecycle
- Protocol selection
- Inputs, outputs, and data binding
- Events and context
- Debugging and tests
- Shaders
- Review checklist

## When to script

Rive scripting uses Luau to combine code, animation, data, and interaction in the editor. Use it when native features cannot express the behavior cleanly or when a reusable algorithm removes substantial editor complexity.

Do not script an ordinary transition, static layout, simple converter, or direct constraint if a native editor feature is clearer. Scripts add compatibility, review, test, and performance obligations.

## Language and lifecycle

Write typed Luau where practical. A script returns a protocol object, typically with lifecycle callbacks and declared inputs/outputs.

Use these invariants:

- initialize all mutable state explicitly;
- treat late-bound inputs as unavailable until the editor supplies them;
- return failure from initialization when required context is missing;
- avoid per-frame table/object allocation in hot paths;
- use delta time rather than assuming a fixed frame rate;
- detach data listeners and release resources in the protocol's cleanup path;
- keep input and output names stable because they are editor-facing API.

Verify the exact current callback and type signatures against the official API before generating code. Scripting evolves rapidly.

## Protocol selection

Choose one protocol per responsibility:

- **Node Script:** create custom scene behavior or procedural rendering.
- **Converter Script:** transform a bound value into another value.
- **Listener Action Script:** run custom logic when a state-machine listener fires.
- **Transition Condition Script:** compute a custom transition predicate.
- **Path Effect Script:** generate or modify path geometry.
- **Layout Script:** implement custom layout behavior.
- **Util Script:** share reusable functions and types.
- **Test Script:** exercise Util logic in the editor test runner.

Keep protocol code thin. Move pure logic into Util scripts so it can be unit tested.

## Inputs, outputs, and data binding

Declare inputs for values or objects supplied by the editor. Use `late()` when the value must be bound later. Model inputs can point to typed view model instances.

Use data binding when the script only needs to read a view model property. Use a view model input or `context:viewModel()` when the script must read, write, fire triggers, or subscribe.

Access patterns include:

- immediate context view model;
- root view model;
- parent/nested data context;
- typed nested view model by property name;
- number, boolean, string, enum, color, list, trigger, image, and artboard properties.

Validate every lookup before dereferencing. Log a precise diagnostic once rather than failing each frame.

When listening to a property or trigger, retain the exact callback reference and remove that listener during cleanup. Anonymous replacement callbacks cannot remove the original listener.

## Events and context

Context can expose view models, named assets, scheduling, and runtime/editor services. Request only what the script needs.

Handle pointer, keyboard, focus, gamepad, and reported events only in protocols that support them. Do not assume web-only input semantics. Normalize pointer coordinates into the intended artboard/local space.

Prefer a view model trigger or property update for communication with runtime code. General Events are a legacy path for new designs.

Keep networking, storage, authentication, analytics, and business transactions in the host application. Rive scripts should remain deterministic and portable across supported runtimes.

## Debugging and tests

Use the script diagnostics/compiler before previewing. Then inspect the Debug panel and console output.

For nontrivial logic:

1. Extract pure functions into a Util script.
2. Create a Test script with normal, boundary, invalid, and regression cases.
3. Run all tests after each change.
4. Exercise the protocol in an artboard with realistic bindings.
5. Test missing/late inputs, repeated initialization, teardown, and rapid property changes.
6. Check runtime support and execute on the actual target runtime.

Keep debug logging behind a flag or remove it before release. Never log user secrets or application tokens.

Review AI-generated scripts. The Rive AI Agent can generate scripts and layouts, but the editor documentation explicitly warns that generated code can be incorrect or suboptimal.

## Shaders

WGSL shaders are an advanced rendering path. Before using one:

- verify current renderer and runtime support;
- define the visual value that cannot be achieved with ordinary fills, strokes, blends, or path effects;
- bound texture sizes and uniform updates;
- provide a fallback for unsupported or low-end devices;
- test compilation, precision, color space, resize, and device loss;
- measure rather than assume performance.

Vector Feathering currently requires the Rive Renderer; other advanced rendering features may have similar constraints in future releases. Re-check the feature matrix.

## Review checklist

- [ ] Native editor feature was considered first
- [ ] Correct protocol selected
- [ ] Inputs and outputs typed, named, and documented
- [ ] Late/missing bindings handled
- [ ] Coordinate spaces and delta time correct
- [ ] Property and trigger listeners removed
- [ ] No unbounded allocation or logging in frame callbacks
- [ ] Pure logic covered by Test scripts
- [ ] Compiler diagnostics clean
- [ ] Actual target runtime exercised
- [ ] Feature support and fallback verified

Official anchors: [scripting start](https://rive.app/docs/scripting/getting-started), [protocols](https://rive.app/docs/scripting/protocols/overview), [data binding](https://rive.app/docs/scripting/data-binding), [unit testing](https://rive.app/docs/scripting/debugging/unit-testing), [WGSL shaders](https://rive.app/docs/scripting/wgsl-shaders).
