# Rive App skill for Codex

[![Validate skill](https://github.com/metaforismo/rive-app-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/metaforismo/rive-app-skill/actions/workflows/validate.yml)

A production-oriented Codex skill for creating, operating, reviewing, and shipping Rive experiences. It covers the complete path from a clean artboard to a tested `.riv` integration—not merely a few editor clicks.

![Rive editor learning tracks](docs/assets/rive-editor.png)

## What it covers

- Rive web and desktop editor operations
- artboards, vector paths, assets, text, components, and libraries
- timelines, keyframes, easing, draw order, and animation mixing
- bones, meshes, joysticks, constraints, trim paths, and solos
- responsive layouts, scrolling, N-slicing, and layout animation
- state machines, states, transitions, layers, and listeners
- view models, typed properties, instances, converters, lists, and data binding
- Luau scripts, protocols, debugging, unit tests, and WGSL shaders
- semantics, semantic actions, reduced motion, and screen-reader testing
- optimization, runtime compatibility, export, embed, caching, and handoff
- Web, React, React Native, Flutter, Apple, Android, Unity, Unreal, and C++ integration guidance

The skill treats view models as the default modern designer–developer contract. It explicitly distinguishes current features from legacy inputs/events, plan-gated exports, Early Access accessibility, and renderer-dependent features.

## Install

Clone the repository and copy or symlink the skill folder into your Codex skills directory:

```bash
git clone https://github.com/metaforismo/rive-app-skill.git
mkdir -p ~/.codex/skills
cp -R rive-app-skill/skills/rive-app ~/.codex/skills/rive-app
```

Then invoke it explicitly:

```text
Use $rive-app to build a responsive checkout button with idle, loading,
success, and error states, then prepare a React runtime handoff.
```

Codex can also trigger it automatically for Rive editor, `.riv`, animation, state-machine, data-binding, scripting, accessibility, export, and runtime tasks.

## How the skill is organized

```text
skills/rive-app/
├── SKILL.md
├── agents/openai.yaml
└── references/
    ├── editor-operations.md
    ├── authoring-and-animation.md
    ├── interaction-and-data.md
    ├── scripting.md
    ├── publishing-and-runtimes.md
    ├── quality-and-troubleshooting.md
    ├── tutorial-curriculum.md
    └── official-sources.md
```

`SKILL.md` contains the operating workflow and routes Codex to one or more focused references. This progressive-disclosure design keeps ordinary tasks compact while preserving deep guidance for specialist work.

## Example requests

- “Use the logged-in Rive editor to create an accessible animated toggle.”
- “Review this Rive state machine for interruption bugs and accidental loops.”
- “Migrate legacy state-machine inputs and Events to a view model contract.”
- “Add a responsive Layout and verify `Fit.Layout` in React.”
- “Write and unit-test a Rive Converter Script in Luau.”
- “Prepare this `.riv` for iOS, Android, Flutter, and web handoff.”
- “Audit this Rive file for semantics, reduced motion, and low-end performance.”
- “Teach me Rive using every in-editor Rive 101 track and a capstone.”

## Research basis

The skill was built from:

- direct inspection of the signed-in Rive web editor and its ten visible first-party learning tracks on 2026-07-17;
- the complete [official Rive documentation index](https://rive.app/docs/llms.txt);
- first-party editor, data-binding, scripting, accessibility, optimization, export, feature-support, renderer, and runtime documentation.

The official source map is date-stamped and includes a refresh procedure because Rive’s APIs and Early Access features evolve quickly. Runtime versions and plan/feature availability should always be rechecked before a production change.

This repository is independent and is not affiliated with or endorsed by Rive. “Rive” is a trademark of its respective owner. The screenshot shows the Rive editor learning catalog and excludes account details.

## Validate

```bash
python3 tests/validate_skill.py
python3 /path/to/skill-creator/scripts/quick_validate.py skills/rive-app
```

The repository validation checks frontmatter, naming, progressive-disclosure links, stale placeholders, metadata, and source coverage. The second command uses Codex’s canonical `skill-creator` validator when available.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Source-backed updates are welcome, especially for runtime migrations and feature-support changes.

## License

MIT. See [LICENSE](LICENSE).
