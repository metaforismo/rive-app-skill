# Editor operations

## Contents

- Control-surface selection
- Safe file workflow
- Interface map
- Canvas-editor automation
- High-value shortcuts
- Collaboration and recovery
- Operational verification

## Control-surface selection

Use the Rive desktop MCP when it is available and the user has a Rive desktop Early Access file open. It offers semantic scene operations and is more reliable than coordinate automation for large edits.

Use the Rive web editor through the explicitly requested browser when the user relies on an existing signed-in session. Use the Browser skill for the in-app browser. Do not substitute another browser after the user explicitly selected one.

Use documentation or runtime code for read-only knowledge and integration work. A browser tab is not required when no editor state must be inspected or changed.

## Safe file workflow

Before editing:

1. Identify the workspace, project, file, active artboard, and current mode.
2. Confirm whether the request targets an existing file or permits a new one.
3. Create a named revision or duplicate before migrations, hierarchy rewrites, bulk renames, or destructive cleanup.
4. Capture the starting state: file name, artboard list, active animation/state machine, and visible warnings.
5. Keep a small action log for long browser-driven sessions.

Rive autosaves. Treat every editor change as persistent even when there is no Save button.

Revision restore is non-destructive: editing a historical revision creates a new latest entry. Still verify the selected revision before restoring.

## Interface map

- **Toolbar:** create, rig, manipulate, choose the main artboard, preview, export, publish, and share.
- **Left sidebar:** hierarchy, assets, data/view models, animations, scripts, and AI Agent.
- **Inspector:** properties and options for the current selection.
- **Viewport/Stage:** artboards and scene work; may also show scripts or other panels.
- **Timeline:** appears for a selected timeline in Animate mode; contains playback, keys, and interpolation.
- **State Machine graph:** replaces the timeline when a state machine is selected.
- **Home:** recent files, personal/project files, marketplace/community content, and Learn Rive cards.

Remember that panels are contextual. Missing controls often mean the wrong object, artboard, mode, animation, or state machine is selected.

## Canvas-editor automation

The web editor may expose only a small accessibility tree because major UI regions are canvas-rendered.

1. Take a screenshot to orient.
2. Prefer semantic DOM locators where the snapshot provides a unique control.
3. Otherwise use coordinate interaction based on the latest screenshot.
4. After each click, drag, keypress, or paste, inspect the cheapest reliable state: a selected border, changed panel, updated value, toast, or fresh screenshot.
5. Do not batch blind actions. Canvas state can change the meaning of the same coordinate.
6. Use keyboard shortcuts only after confirming focus is in the editor rather than a text field or script editor.
7. Keep pointer operations away from account, billing, sharing, delete, and publish controls unless the request explicitly includes them.
8. If the browser disconnects, reconnect through the Browser skill. Do not inspect credentials or session storage.

When a file is complex, use search, hierarchy selection, the dependency graph, and stable names rather than visual clicking through nested shapes.

## High-value shortcuts

These are current editor defaults; open **Editor > Show Shortcuts** to verify or search the live mapping.

| Purpose | Shortcut |
| --- | --- |
| Select / translate / rotate / scale | `V` / `Q` / `W` / `E` |
| Rectangle / ellipse / pen / artboard | `R` / `O` / `P` / `A` |
| Bones / group / freeze-origin | `B` / `G` / `Y` |
| Switch Design/Animate mode | `Tab` |
| Edit selected path vertices | `Enter` |
| Select parent / first child | `Esc` / `Enter` |
| Duplicate | `Cmd/Ctrl+D` |
| Group / ungroup | `Cmd/Ctrl+G` / `Cmd/Ctrl+Shift+G` |
| Search | `Cmd/Ctrl+K` |
| Reveal keys for selection | `U` |
| Play default state machine | `Shift+Space` |
| Fit selection | `F` |
| Pan | right-drag or `Space`+drag |
| Move playhead | `,` or `.`; add `Shift` for 10 frames |
| Nudge | arrow keys |

On macOS, `Cmd` usually replaces `Ctrl`; Windows uses `Ctrl`. Avoid shortcuts during browser automation when focus is uncertain.

## Collaboration and recovery

- Use stable naming so designers and developers refer to the same contract.
- Create named revisions at milestones: baseline, interaction complete, runtime candidate, and release.
- Use components and libraries for shared work rather than manual duplication.
- Verify changes after concurrent editing; autosave does not eliminate semantic conflicts.
- Prefer a restored revision over manually undoing a long, uncertain sequence.
- Keep personal experiments in a separate file or artboard until accepted.

## Operational verification

Before leaving the editor:

- Confirm the intended file and artboard are still active.
- Confirm autosave/revision state has settled.
- Re-open the main state machine or default animation and preview it.
- Check for accidental keyed values caused by editing in Animate mode.
- Check hierarchy for unintended duplicates, hidden objects, or orphaned elements.
- Record the exact names needed by runtime code.
- Capture a clean screenshot without account details if evidence is needed.

Official anchors: [interface overview](https://rive.app/docs/editor/interface-overview/overview), [keyboard shortcuts](https://rive.app/docs/editor/keyboard-shortcuts), [revision history](https://rive.app/docs/editor/fundamentals/revision-history), [Rive MCP](https://rive.app/docs/editor/ai/mcp).
