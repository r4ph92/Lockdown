# Known tool quirks and pipeline conventions
Observed in earlier sessions (dates given). Tools change: if a quirk blocks you, retest it once, and update this file when it no longer holds.

## Unreal MCP
- Graph DSL: statements after an `(if ... (else ...))` only follow the true branch; the else path does not rejoin. Put shared follow-up in a helper function and call it at the end of both branches. An `if` with no else does rejoin. (2026-12-20)
- BP_TerminalController's Unlock does not survive a DSL round trip (`|SetbSolved`, `MenuAnchor|Open` cannot be recreated). Hook the finale from FinaleLightsOut, which round-trips. (2026-12-20)
- Setting bVisible or relativeLocation with set_properties on a running PIE component does not redraw it. To check a look, change the Blueprint and restart PIE. SlateInspector Screenshot shows the real game view with UMG; CaptureViewport does not. (2026-12-20)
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
- Hold pose framing: animation bone translations are ignored on this skeleton (retargeted from the skeleton), and the control rig in ABP_FP_Copy resets them too. The arm is pushed away from the camera by a Transform (Modify) Bone on upperarm_r placed AFTER the control rig, additive in component space, driven by HoldOffset (set per item in the ABP event graph: +Y forward, -X right, +Z up, cm). Tune the look there, no re-export needed. Poses were authored in Blender with the shoulder shifted by the same amount.
- write_graph_dsl on an EVENT graph does not replace the old chain: the previous nodes stay as orphans (ABP_FP_Copy had 288). Before rewriting an event graph, delete every node except the event node, then write.
- ABP_FP_Copy event graph also runs on the editor-placed character (no player camera): guard pawn and GetPlayerCameraManager with IsValid or every MCP call fails with Accessed None. Use Pawn|GetBaseAimRotation for pitch; (Pawn|GetControlRotation pawn) silently becomes a Controller call through GetLastHitBy.
- First-person holds/animations are the user's own (Lockdown_Holds.zip / Lockdown_FBX.zip, Dec 20). They come as animation-only FBX, which the Unreal MCP import cannot take: import them in Blender, copy armature-space bone matrices frame by frame onto the project `root` rig (their file uses the hold pose as rest, so local values do not transfer), then export with SK_Player at 30 fps.
- They were framed for a camera looking 7.69 deg down with 96.7 deg horizontal FOV, so the FP camera's firstPersonFieldOfView is 96.7 (in BP_FirstPersonCharacter) and ABP_FP_Copy rotates both upper arms about the camera by (aim pitch + 7.69). The ModifyBone pair (upperarm_r/upperarm_l) is always on (alpha 1); shoulder positions come from clavicle socket transforms (FP mesh) plus the upperarm parent-space offset read from the body mesh, to avoid reading the bones being modified.
- Montages (A_FP_Flashlight_Repair, A_FP_Crowbar_Swing) play on the FirstPersonMesh anim instance through a DefaultSlot node placed after the hold BlendList, so they share the hold layer (clavicle_r + clavicle_l branch filters) and framing. Playing them on the body mesh puts the arms lower.
- Prop grips (relative to hand_r): flashlight loc (-10.276, 2.515, 1.480) MakeRotator(R -39.80, P -81.74, Y 55.63); crowbar loc (-10.671, 6.351, -6.177) MakeRotator(R 13.86, P -98.26, Y -124.37). The flashlight needed its yaw flipped 180 deg from the README socket numbers; the crowbar uses them as written.
- The repair smacks land at 0.70 s and 1.07 s (FixTap timers) and the swing connects at 0.55 s (SwingImpact).
- DSL calls to a widget's own function read back as `ListView|AddItem` but must be written `Class|WBPInventory|AddItem` (find the real id with find_node_types). PlayerController setters take the value first: `(Class|PlayerController|SetShowMouseCursor true pc)`. (2026-12-20)
- Pickups duplicated from BP_CrowbarPickup inherit their Mesh component from BP_InteractableBase: its mesh cannot be set on the child Blueprint through MCP, so set staticMesh on the placed actor's Mesh component. (2026-12-20)
- Never scan every Blueprint graph in one script: it runs on the editor's game thread and froze the user's editor for minutes. Read only the graphs you need. (2026-12-20)
- No system Python on this PC; Blender's Python (numpy) was used to synthesise WAVs and PNGs. New WAVs dropped into Content/ import only when the editor window has focus. (2026-12-20)
