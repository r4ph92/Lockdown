---
name: ld-audit
description: Inspect Lockdown progression and rank blockers without editing the project.
disable-model-invocation: true
---
Task input: $ARGUMENTS

Read .claude/lockdown/brief.md, .claude/lockdown/protocol.md and .claude/lockdown/gotchas.md from the project root. Apply only the requested scope.

Read-only. Default to critical path. For each relevant gate trace the producer, stored flag or inventory item, consumer, and visible player feedback. Cite actor path and graph/event or mark unknown. Resolve D1/storage, card/control room and D3 first. Check early fuse acquisition, wrong terminal recovery, item persistence after capture and exit reachability. Distinguish required lore from optional reading. If supported inspect graph links, not just object names.
Send the dependency trace to ld-qa for sequence breaks and any ambiguous state transition to ld-blueprint. Return a small gate table and top three issues ranked by ability to block completion, with one reproducible next test each. Do not start PIE, create files or fix issues.
