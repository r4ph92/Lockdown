---
name: ld-direct
description: Ask the Lockdown game designer for game-level decisions, or accept or reject decisions it has taken.
disable-model-invocation: true
---
Task input: $ARGUMENTS

Read .claude/lockdown/brief.md, .claude/lockdown/protocol.md, .claude/lockdown/gotchas.md and .claude/lockdown/decisions.md from the project root. This command never edits the Unreal project or Blender.

## Review mode: "accept D-00N", "reject D-00N", optionally with a note, or "pending"
- pending: list every PENDING entry with its one-line decision and what the user gives up. Change nothing.
- accept: set that entry's status to ACCEPTED and add the user's note if any. Then edit brief.md so it matches: change the lines the decision replaces, including lines under "Standing user decisions", and show the user the exact lines changed. If the decision still depends on unverified facts, say so and name the check.
- reject: set the status to REJECTED and record the user's reason in the entry. Leave brief.md alone.
Several IDs may be given at once. Never accept or reject an entry the user did not name.

## Decision mode: any other input
The input is the question for the designer. With no input, ask for a review of the whole game: lock escalation, scare order, guard role, length and backlog priority.
1. Gather evidence the designer cannot get: if the Unreal editor is reachable, inspect what the question touches (actors, positions, graph events, values) without changing anything. Otherwise say the review is brief-only.
2. Send ld-designer the question, the observed evidence with how each fact was obtained, and the unknowns. Do not suggest an answer.
3. Read the entries it appended to decisions.md and check them: each has the full format, status PENDING, and no earlier ACCEPTED or REJECTED entry was altered. Fix format slips; never change the substance of a decision.
4. Report to the user in plain language: each new decision with its reason and what they give up, the one the designer flagged, and any decision you believe conflicts with verified editor facts, stated as your own view and kept separate from the designer's. End with the exact commands to accept or reject them.
Do not build anything. Building starts from /ld-design once a decision is ACCEPTED.
