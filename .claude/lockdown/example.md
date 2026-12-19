# RADIO-01 | Proposed only
The player stops the music box. On returning to the hub, a radio at the empty security desk clicks twice, like someone trying to answer. The player can keep walking. The real guard stays audible.

Verify the desk, a suitable visible source, sound assets and existing music-box completion signal. Confirm whether chase and blackout state are readable. No new global system. If no radio exists, propose a desk intercom or ask before making a prop.

Proposed timing for a first playtest
- Arm after silhouette clears and lighting returns. A player already inside the desk approach volume must still qualify. Recheck on overlap and restoration.
- Once eligible and outside chase, mark consumed before playing. At 0 s play a quiet spatial click at the desk. At 0.65 s play a shorter reply. Then leave the mix alone. No forced camera, HUD, AI noise event, door change or extra stinger.
- If chasing at entry, defer until a later safe entry. If chase, catch or blackout interrupts playback, cancel the reply and stop the local component. Keep consumed through capture, reset on fresh run. Prefer a placed actor flag if the level persists. Verify lifetime first. Use game-time timing so reading a note cannot queue up both sounds at once.

Tests: approach during restoration and hear one pair. Re-enter after capture and hear no repeat. Trigger chase between clicks and hear the guard cue without the reply. Ask a blind tester where the sound came from and whether they thought the desk required E. If misleading, soften or cut it.
Rollback by removing only the new instance, its bindings and any exclusively owned new assets after reference checks.
