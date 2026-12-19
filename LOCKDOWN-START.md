# Project Lockdown | Claude Code
Extract into a temporary directory. Copy the included .claude folder into the repository beside the .uproject, merging folders and skipping any colliding files for review. Keep existing CLAUDE.md, settings and MCP configuration. No global install. Start a fresh Claude Code session in that root with Unreal open on Lvl_Lockdown. Check /mcp for unreal-mcp and, when modeling, blender. Check /agents for ld-designer, ld-pacing, ld-blueprint and ld-qa. Type /ld- to see the five commands.

## First session
1. /ld-audit Trace D1, the card reader and D3 from their actual Blueprint events.
2. /ld-test route
3. If a blocker appears, use /ld-build with the confirmed reproduction and expected outcome. Rerun /ld-test route before adding scares.

## Creative loop
Run each command separately. Review the design before invoking build.

    /ld-design Make the hub desk feel occupied after the silhouette disappears. Use existing audio only.
    /ld-build Implement the ticket immediately above with the agreed timing and no new props.
    /ld-test scares and capture around the hub desk

A sample proposal lives in .claude/lockdown/example.md. It is not active. In another session paste the ticket and last handoff, including evidence. No automated background jobs, shared durable memory or editor locking are installed. Skills guide the lead and reviewers only see text. Editor access, compilation and PIE automation depend on local MCP capabilities.

## Game designer
ld-designer takes game-level decisions and writes them to .claude/lockdown/decisions.md as PENDING. Nothing is built from a decision until you accept it.

    /ld-direct Review the whole game and decide what to cut, keep and build next.
    /ld-direct pending
    /ld-direct accept D-001 D-003
    /ld-direct reject D-002 too much work for the deadline

Accepting a decision updates brief.md, including the standing decisions it replaces.

## Remove
Delete only the installed ld-* skill directories and agent files from this archive, plus its .claude/lockdown documents and this guide. Preserve any pre-existing files.
