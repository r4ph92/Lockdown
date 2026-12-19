# Lockdown | Design baseline
User GDD, 2026-12-19, based on ea5a1c7. Verify in editor. UE 5.8 first-person solo school project, Blueprints only. Map /Game/Lockdown/Maps/Lvl_Lockdown. Keep current English UI until a language decision. Aim for a short, finishable session. Scripted dread leads. The guard adds pressure. Symbol-linked clues should remain legible. Light reveals you.

## Route to verify
Cell lore note → crouch through panel → Corridor A lights fail → lit flashlight on floor → stop music box for crowbar, blackout and temporary silhouette. Hub connects lab and other rooms.
- △ D1 keypad in hub. Yellow jars in dark specimen room plus office desk note yield 3852. Whiteboard 4791 and sticky 1234 are decoys.
- Fuse visible behind glass. Noisy crowbar pry in dark room → vent → observation room → take fuse → inside button. Check whether this can precede D1.
- Storage behind D1 is inferred. Fuse box restores power, opens keycard locker with card and torn page 1. Other pages on office cabinet and hub pillar.
- ○ Control room behind card reader is inferred. Terminals B C A. Wrong sequence attracts guard via alarm.
- □ D3 exit. Exact unlock condition unspecified. Trace the event before adding another puzzle.
- Seven collectible notes reported. Count and verify which pages join the journal.

## Contracts to preserve unless explicitly changed
BP_InteractableBase, HUD [E], E closes note, Tab cycles journal, F toggles light. Verify crouch and sprint in IMC_Lockdown. Note pickup pauses world, keypad runs live. Flashlight flickers within 10 m of guard and dies in blackouts. Detection drives non-red vignette.
Hub north/south and lab west lockers. Hold RMB up to 7 s, gasp on exhaustion. Within 2.3 m unheld means caught. Catch returns to spawn with progress kept. Verify how actors survive respawn.
BP_Guard is a former prisoner in uniform. Patrol/investigate/chase 100/160/300 vs walk 350. Narrow 10 m sight plus beam. Detection 0.35 investigate, 1 chase with stinger. Decays unseen. Chase ends after 1.5 s unseen or 8 s total. Catch 1.1 m. Retreat farthest for 40 s after chase/catch. Two head-bang spots, 6–12 s. Noises every 8–18 s. Close side/rear crowbar hit outside chase downs him for 15 s. Verify input.
Greybox with teal lab finishes, Blender props and paper textures. Drone, tension, spotted, impact, music box and metallic sounds reported. Camera behavior unknown. Guard simulation only, knockdown untested. Extra scares, power director, new triggers, traps and siren chase remain proposals.

## Standing user decisions
- No checkpoints. Capture returns to spawn with progress kept; the map is small.
- No red vignette. It was removed at the user's request; do not re-add it without asking.
- Keypad entry stays real-time. Only note reading pauses the world.
- Remove unused assets rather than leaving them in the project, after a reference check.
- The guard stays slow, dumb and mostly ambient. Horror comes from scripted events, not the chase.
- Scares in the backlog are proposals until the user approves each one.
