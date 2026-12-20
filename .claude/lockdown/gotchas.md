# Known tool quirks and pipeline conventions
Observed in earlier sessions (dates given). Tools change: if a quirk blocks you, retest it once, and update this file when it no longer holds.

## Unreal MCP
- New World Partition actors cannot be saved through MCP: save_actor fails and no file is written. Ask the user to press Ctrl+Shift+S in the editor, then confirm the new files with git status. Never report such actors as saved before that. (2026-12-16)
- AssetTools.duplicate fails silently. Create the asset with BlueprintTools.create or DataAssetTools.create instead, then verify it exists. (2026-12-04)
- set_actor_transform with only a location resets rotation. Always pass the full transform, read back afterwards. (2026-12-16)
- No tool deletes a Blueprint graph. BP_Guard has an empty leftover graph named GetUp; leave it alone.
- No audio import tool, and Unreal cannot import mp3. Convert to wav (mono 48 kHz worked), drop it into Content/, and let auto-import run when the editor has focus.
- Gameplay key presses could not be sent from MCP (E for the crowbar hit was untestable). Probe PIE control and input simulation before relying on them, and label results by the mode actually used. (2026-12-16)
- The player capsule ignores the Visibility trace channel, so guard-focus checks use distance, not a line trace.
- Guard MoveTo to a head-bang point fails unless the point is about 85 cm from the wall face.
- An actor tag "Disabled" on BP_Guard makes it destroy itself on BeginPlay. Check for it before concluding the guard is broken.
- The UI font lacks symbol glyphs. Use ASCII (/\, (O), [ ]) or a textured plaque.

## Blender to Unreal
- Model in metres at real scale; front faces Blender +X.
- Export FBX to SourceAssets\FBX as SM_<Name>.fbx, with a SM_<Name>_preview.png beside it. Keep .blend sources in SourceAssets\Blend.
- Import with StaticMeshTools.import_file into /Game/Lockdown/Meshes (subfolders Props, Props/Dressing, Puzzle, Doors, Lights, Events).
- Textures go to SourceAssets\Textures and /Game/Lockdown/Textures. Normal maps are OpenGL, ORM is packed.
- Paper clues use the M_PaperTex master with one MI_ per page. Flat-colour props use instances of M_PropColor.
- After import, check scale, pivot, collision and material slots in the level before placing copies.
- Blueprint graph DSL after the 2026-12-20 engine update: read-back text is no longer writable as is. Bool variables read back as `(|GetbX)` / `(|SetbX v)` but must be written `(Variables|<Category>|GetX)` / `SetX` (the `b` is dropped; the category is `Default` unless the variable has one, e.g. `Variables|Inventory|GetHasFuse`). Calls to the blueprint's own functions with arguments need `self` first: `(CallFunction|EquipItem self 2)`; without it the argument is silently dropped. `elif`/`else` must be the last form inside the `if`. Parent calls (`|Parent:BeginPlay`) cannot be written, so graphs containing them need node edits (create_node, connect_pins), not a DSL rewrite. A failed write leaves the graph untouched.
- A failed write_graph_dsl inside a ProgrammaticToolset script aborts the whole script even inside try/except, and steps after it may or may not have run: check state before repeating them.
- StartPIE reports "PIE ended before warmup completed" although PIE is running (seen after the update); capture with a separate call afterwards. Do not time.sleep inside a tool script: it freezes the editor.
- First-person arms: ABP_FP_Copy (in /Game/FirstPerson/Anims) copies the body pose, then a Layered blend per bone from clavicle_r overlays the hold pose (HoldAlpha, HoldIndex set in its event graph from the character's HeldItem; alpha drops to 0 while FlashlightFaultState is 3 so the tap plays). CrowbarProp is a child of FlashlightProp (offset -20,-4.8,1.5), so it shares the hand attach; hiding the parent does not hide it. To replace an imported animation: import under a temp name, repoint the sequence player nodes (node.sequence), delete the old asset, move the new one to the final name.
