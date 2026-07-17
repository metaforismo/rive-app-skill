# Interaction, layouts, and data

## Contents

- Architecture decision guide
- Responsive layouts
- State machines
- Listeners and events
- View models and data binding
- Converters and advanced data
- Contract checklist

## Architecture decision guide

Place behavior in the smallest universal layer that owns it:

| Need | Prefer |
| --- | --- |
| Direct object-to-object spatial relationship | Constraint |
| Responsive reflow and sizing | Layout |
| Visual animation sequencing and modes | State machine |
| User interaction inside the Rive scene | Listener + view model change |
| Shared/runtime-controlled values | Data binding/view model |
| Reusable transformation of bound data | Converter |
| Custom procedural or algorithmic behavior | Luau script |
| App navigation, persistence, networking, business rules | Runtime/application code |

Avoid duplicating the same rule in several layers. Define the source of truth and bind the other layers to it.

## Responsive layouts

Layouts build responsive UI components that fit, fill, wrap, or reflow based on available space.

1. Establish the runtime container sizes and breakpoints.
2. Create layout containers and set direction, sizing, min/max bounds, padding, gaps, alignment, distribution, wrapping, and overflow.
3. Configure child participation, fixed/flexible sizing, and self-alignment.
4. Use N-slicing for stretchable framed visuals.
5. Use scrolling and scroll constraints for overflow experiences.
6. Add layout animation only when reflow needs temporal interpolation.
7. At runtime, select `Fit.Layout`; ordinary `Contain` does not activate editor-authored responsive layout.

Test exact minimum and maximum widths, long text, empty content, large lists, portrait/landscape, device-pixel-ratio changes, and resize during animation.

## State machines

A state machine consists of a graph, states, transitions, and layers. Each artboard has at least one by default.

Design the graph from behavior, not from a collection of timelines:

- name states by user-visible meaning: `idle`, `hovered`, `pressed`, `disabled`, `success`;
- keep a deterministic entry/default state;
- make transition direction and interruption rules explicit;
- use exit states for one-shot or blended work that should stop tracking;
- use layers for independent concerns, not as a way to hide a tangled graph;
- keep hit targets separate from decorative paths when necessary.

For every transition, verify trigger/condition, duration, exit time, interruption, reset behavior, and reverse path. Test rapid repeated interactions and data changes during a transition.

## Listeners and events

Listeners react to pointer actions, semantic actions, view model property changes, and legacy/general events. Pointer actions include down, up, enter, exit, move, and click.

For new work:

- update a view model property from the listener;
- use a trigger property for an ephemeral notification;
- subscribe to property changes at runtime;
- add a semantic Tap listener alongside Click when the target is actionable;
- add semantic Increase/Decrease for adjustable controls.

General Events and direct runtime event listeners are deprecated as the primary designer-developer channel. Existing files remain supported. Prefer view model values because they carry current state and work through nested/component boundaries more reliably.

Listeners can change properties, play actions, or target components/artboards. Keep actions small and named. Avoid hidden cycles where a property-change listener writes the same property indefinitely.

## View models and data binding

A view model is a typed blueprint; a view model instance contains concrete values. Treat it as the public contract between Rive and runtime code.

Common property types include:

- number;
- boolean;
- trigger;
- string;
- enum;
- color;
- nested view model;
- list;
- image;
- artboard/component.

Recommended design process:

1. Name the domain object, for example `CheckoutButton`, `PlayerHUD`, or `WeatherCard`.
2. Define properties and types before wiring visuals.
3. Add intentional defaults and representative instances such as `default`, `loading`, `error`, and `long-content`.
4. Bind properties to visual values, state-machine conditions, blend parameters, semantic state, scripts, or other model properties.
5. Decide whether the binding is one-way or must allow editor/runtime changes to propagate back.
6. Test empty, extreme, and rapidly changing values.
7. Hand off exact case-sensitive names and ownership rules.

Prefer a string binding to a text run over runtime hierarchy lookup. Prefer a color property to hard-coded runtime paint mutation. Prefer a nested model/list to naming many indexed properties.

## Converters and advanced data

Use built-in or custom converters to adapt one value before it reaches its target. Examples include number-to-string formatting, range mapping, boolean inversion, enum mapping, and color derivation.

Use enums for finite modes rather than magic numbers. Document every enum value and fallback.

Use lists for dynamic repeated content. Define an item view model, empty state, maximum expected size, ordering behavior, and mutation semantics. Test insert, remove, reorder, replace, and item-property updates.

Use stateful components when repeated component instances need their own data context and internal state. Verify that instance-local values do not leak across siblings.

Use property groups for local keyable/bindable values that do not belong in the runtime-facing view model.

Migration guidance:

- convert legacy state-machine inputs to view model properties through the editor migration action;
- replace runtime Event listeners with property subscriptions or triggers;
- replace direct text-run mutation with a bound string;
- retain legacy paths only where target-runtime compatibility requires them, and document the debt.

## Contract checklist

- [ ] One named owner for every value
- [ ] Stable view model, instance, property, and enum names
- [ ] Type and default for each property
- [ ] Direction: runtime-to-Rive, Rive-to-runtime, or both
- [ ] Valid range, empty case, and failure behavior
- [ ] Listener cycles ruled out
- [ ] State-machine transitions driven by documented values
- [ ] Semantic visual state bound to the same source of truth
- [ ] List and nested model mutation tested
- [ ] Legacy inputs/events explicitly identified
- [ ] Runtime subscription cleanup specified
- [ ] `Fit.Layout` and resize handling specified for responsive artboards

Official anchors: [layouts](https://rive.app/docs/editor/layouts/layouts-overview), [state machines](https://rive.app/docs/editor/state-machine/state-machine), [listeners](https://rive.app/docs/editor/state-machine/listeners), [data binding](https://rive.app/docs/editor/data-binding/overview), [migration](https://rive.app/docs/editor/data-binding/migration-guide).
