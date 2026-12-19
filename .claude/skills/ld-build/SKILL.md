---
name: ld-build
description: Implement one explicitly requested Lockdown change and check its behavior.
disable-model-invocation: true
---
Task input: $ARGUMENTS

Read .claude/lockdown/brief.md, .claude/lockdown/protocol.md and .claude/lockdown/gotchas.md from the project root. Apply only the requested scope.

Only implement a concrete user request or supplied ticket. If given only an unknown ID, look for the ticket in context or project notes and request missing scope if necessary. Never select backlog work yourself.
1. Inspect the actual actors, graphs, references and existing errors. Identify the smallest write set and record previous values and a recovery method. If target has conflicting unsaved work, leave it untouched until reconciled. Identify available compile, save and test operations.
2. For multi-asset changes send the proposed event flow to ld-blueprint and the expected experience to ld-qa independently. Address blockers before writing. Keep review proportional.
3. Implement in small steps. For props use Blender only if needed, verify units, pivot, materials and collision with a separate export, then inspect scale and sightlines in Unreal. For Blueprint changes reuse existing events, guard repeated activation and cancel pending callbacks on interruption. Avoid permanent changes to shared defaults for a local effect.
4. Compile changed Blueprints and affected dependents, inspect error output and read back changed links. Stop cascading edits on failure. Correct your own errors or undo only your changes where safe. Save only verified intended packages. Check resulting file changes.
5. Run relevant tests from .claude/lockdown/tests.md when supported. Ask ld-qa to challenge results for risky changes. Report compile, save and gameplay separately. Where an operation is unsupported supply exact manual steps from inspected graph names and leave it pending.
6. Finish by comparing what you built with .claude/lockdown/brief.md. List the exact lines that are now wrong or missing (new mechanics, changed values, items verified or disproved) as a proposed edit, and list any new tool quirk for gotchas.md. Apply those edits only after the user agrees.
