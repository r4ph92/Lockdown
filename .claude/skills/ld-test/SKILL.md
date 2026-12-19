---
name: ld-test
description: Run focused Lockdown playtests or a full critical path regression without asset edits.
disable-model-invocation: true
---
Task input: $ARGUMENTS

Read .claude/lockdown/brief.md, .claude/lockdown/protocol.md and .claude/lockdown/gotchas.md from the project root. Apply only the requested scope.

Read .claude/lockdown/tests.md. Default to route. Pick relevant cases and ask ld-qa for one additional failure path. Use a fresh PIE session if supported and safe. Never take over an existing session. Use real input where possible. Separate any debug setup from end-to-end proof. No persistent project edits. Stop only the session you started.
For each case record starting state, steps actually performed, expected, observed, evidence and verdict. Mark blocked tests with the missing capability and concise manual reproduction. Rank failures by progression impact. End with the smallest failing sequence and one scoped /ld-build prompt if justified. Never auto-fix during a test.
