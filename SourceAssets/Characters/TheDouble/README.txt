LOCKDOWN    /    THE DOUBLE
First-person kill animation and skeletal character

Start with SK_Double.fbx. Import it as a new skeletal mesh with its own skeleton for testing. The rig uses the 88 pose bones of the supplied full SK_Player model plus its root object. Keep the same axis and unit settings for all three FBXs.

Use T_Double.png as the sRGB Base Color for M_Double. Set Two Sided on for the loose strips, lids and badges. Start with roughness 0.66 and metallic 0. The texture uses an overlapping atlas. The Blender material adds subtle bump from the colour map. An Unreal material asset is not included.

Import the A_ files as animations only against the Double skeleton. For a stationary stalker pose, sample the first frame. Play the attack once. It ends at the kill, with no recovery. The opening has the monster looking over its shoulder. Face the character's forward axis at the player even though the body is facing away.

CHOOSE ONE CLIP
A_Double_Lunge.fbx
Forward travel is baked into the pelvis. Keep the actor stationary. The mesh advances 214 cm while the root and collision capsule stay in place. This version matches the preview, with the camera 255 cm in front of the actor at a height of 157 cm. Test your own camera distance before using.

A_Double_Lunge_InPlace.fbx
Use this one if a Blueprint moves the actor. It removes forward travel and retains the lateral shift and crouch. To reproduce the preview, move along the actor's forward axis from the starting position using these cumulative distances. Interpolate between keys.

Frame      Seconds     Forward cm
 0          0.000          0
14          0.467          0
19          0.633          3
23          0.767         10
25          0.833         18
28          0.933         50
32          1.067        106
36          1.200        162
39          1.300        202
42          1.400        214

TIMING
30 fps. Frame numbers start at zero here. Blender frames run from 1 through 43.
Frame 10    0.333 s    Eye contact
Frame 23    0.767 s    Launch
Frame 38    1.267 s    Grab cue
Frame 40    1.333 s    Cut to black

For the instant-kill design, lock the outcome when your sight check succeeds. Keep the camera active long enough to see the attack before displaying the death screen. These are suggested timing cues. The FBX files contain no Unreal notifies, perception, damage, collision or input logic.

The_Double.blend contains both actions, the packed texture and a studio camera. The corridor is preview scenery only. The head turn is intentionally unnatural. Cloth and chain details use bone weights without independent simulation.

Verified in Blender 4.3.2 by reimporting the model and playing both animation files against it. No project-specific Unreal testing was possible.
