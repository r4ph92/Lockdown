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
