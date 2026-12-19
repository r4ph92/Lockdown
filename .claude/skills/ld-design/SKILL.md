---
name: ld-design
description: Design one Lockdown feature or scare and produce an implementation ticket without edits.
disable-model-invocation: true
---
Task input: $ARGUMENTS

Read .claude/lockdown/brief.md, .claude/lockdown/protocol.md and .claude/lockdown/gotchas.md from the project root. Apply only the requested scope.

Read-only. Read .claude/lockdown/decisions.md. A ticket must follow every ACCEPTED decision and must not build a PENDING or REJECTED one: if the topic depends on a PENDING decision, stop and tell the user to review it with /ld-direct. If the topic raises a game-level question that no decision covers (scope, difficulty, scare order, what the guard is for, cutting or adding a feature), say so and recommend /ld-direct before continuing. If no topic, choose one small candidate and label it a proposal. Inspect the relevant location and existing events. For horror, ask ld-pacing and ld-blueprint independently to review the same evidence. For mechanics substitute ld-qa for ld-pacing. Resolve disagreements by preserving progression first and using the smallest testable change.
Output a self-contained ticket with ID, player experience, verified dependencies, unknowns, proposed assets, exact trigger and exclusions, timeline, state ownership, interruption/reset behavior, non-goals, three observable tests and rollback, and the IDs of the decisions it relies on. Separate tuning guesses from measurements. Include a copyable /ld-build instruction. Do not implement. See .claude/lockdown/example.md for the desired specificity.
