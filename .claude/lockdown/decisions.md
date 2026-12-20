# Lockdown | Design decisions
Written by ld-designer, reviewed by the user. Newest entries at the bottom.

Status meanings:
- PENDING: the designer has decided, the user has not reviewed it. Nothing is built from it.
- ACCEPTED: the user agreed. It is part of the design and brief.md has been updated to match.
- REJECTED: the user refused. Kept as a record so it is not proposed again without a new reason.

Only the user changes a status, through /ld-direct accept or /ld-direct reject.

Entry format:

    ## D-001 | Short title | PENDING
    Date: YYYY-MM-DD
    Decision: what the game will do, in one or two plain sentences.
    Why: the reason, in terms of what the player experiences.
    Replaces: the earlier decision or brief line this changes, or "nothing".
    You give up: what is lost or cut by deciding this.
    Depends on: facts not yet verified in the editor, or "nothing".
    Cost: rough build effort (small, medium, large) and what it touches.
    How to check: one thing to watch for in a playtest.

---

Note on D-001 to D-007 (2026-12-19): these come from a whole-game review for horror and game feel. The evidence was read from the editor (Blueprint graphs and placed actors at revision 60db31c). Nobody played the game for this review, so every timing and every "the player will see/hear" below is a prediction to confirm in a playtest. The overall finding: both scripted scares happen in the first minute, within a few metres of each other, and then nothing scripted happens for the rest of the game; the three locks, the capture and the ending give almost no feedback except a line of text. The decisions below fix that with what is already built, and cut the rest.

## D-001 | A head-banging guard cannot catch you in a locker | ACCEPTED
Date: 2026-12-19
Decision: While the guard is stopped at a head-bang spot and banging, he does not hear breathing and does not react to the gasp. The "He heard you breathing..." capture and the gasp noise are both ignored for as long as the banging lasts. Everything else about hiding stays the same.
Why: The two head-bang spots are about 50 cm from the two hub lockers. A bang lasts 6 to 12 seconds and you can hold your breath for 7. So if he stops to bang while you hide there, you are probably caught whatever you do. Being caught with no possible answer feels like a bug, not like horror. With this change the same moment becomes the best scare in the hub: he is slamming his head on the wall next to your locker, you hold your breath, you run out, you gasp, and he does not turn round. It also gives a rule the player can learn and use: when he is banging, he is not listening.
Replaces: part of the brief line "Within 2.3 m unheld means caught" (it gains one exception). The alternative of moving the head-bang spots away from the lockers was not chosen, because the spots are fussy to place (see gotchas.md: the guard only reaches them at about 85 cm from the wall) and because the bang next to the locker is worth keeping.
You give up: any real danger from the guard during a head-bang. A player who works this out can treat the banging as a free pass, including for the crowbar hit.
Depends on: the forced capture is predicted by two reviewers from the numbers, not seen in play. If a playtest shows the player already survives, this is still harmless to build.
Cost: small. Two checks in the hiding/breath logic that ask "is the guard in his head-bang state".
How to check: hide in the hub south locker, wait for him to bang next to it, do not hold your breath at all. You must not be caught while he bangs, and you must still be caught if he walks past normally within 2.3 m.

## D-002 | Opening: one scare at a time, and the music box scare cannot be missed | ACCEPTED
Date: 2026-12-19
Decision: Three small changes to the first two minutes. (1) Move the lights-out trigger out of the start room and into Corridor A, so it starts just past the doorway (about x -150 to 0, a guess) and no longer contains the music box or the crowbar. (2) Picking up the crowbar starts the music box event if it has not already happened: the box winds down by itself, then the blackout and the figure. Stopping the box by hand still works as now. (3) Give the figure its own weak light behind it, switched on and off with the figure, so it is always visible as a dark shape whatever the corridor lights are doing.
Why: Today the music box sits inside the lights-out trigger. Walking up to the box most likely sets off the corridor lights failing behind your back, seconds before the box's own blackout. Two blackouts on top of each other weaken both. Worse, the box's blackout leaves only the Corridor A lights on, which looks intended to frame the figure at the far end of the corridor; if those four lights were already switched off by the trigger, the figure is probably standing in total darkness and the player waits 25 seconds looking at a black screen. Also, the crowbar can simply be picked up, so the main scare of the game is optional. After this change the order is: music stops, dark, a figure at the end of the lit corridor, lights come back, you have to walk down that same corridor, its lights die one by one around you, and the flashlight is on the floor ahead. Each step is worse than the last, which is what an opening should do. Since the crowbar is needed to finish, everybody gets the scare, and nobody can get stuck because nothing is hidden or locked.
Replaces: the brief route line "stop music box for crowbar, blackout and temporary silhouette" (the crowbar is no longer a reward for stopping the box; the two are tied the other way round). It also replaces the current trigger position.
You give up: the idea of the crowbar as a prize you earn. A player who grabs the crowbar without touching the box sees the box stop "on its own", which is stranger but is not explained anywhere.
Depends on: (a) whether the figure can be seen at all when every light is off, unverified; (b) whether the four Corridor A lights come back at the end of the music box event if they were already off, unverified; (c) the exact size of the trigger in y; (d) whether the box is already playing music when the player first enters the room, which this decision assumes; (e) what the figure looks like next to the real guard. If it looks like the guard, the player learns "the guard vanishes when I look at him", which is false. Rule to keep: the figure never moves and only ever appears during a blackout.
Cost: small. Move one trigger (pass the full transform, see gotchas.md), one wire from the crowbar pickup to the music box event, one light.
How to check: play the opening three ways: box first, crowbar first, and walking straight past both into the corridor then coming back. In all three the figure must be clearly visible within 2 or 3 seconds of the blackout, and the two events must never overlap.

## D-003 | Being caught gets a moment, not just a text line | ACCEPTED
Date: 2026-12-19
Decision: When the guard catches you: the impact sound plays, the screen cuts to black at once, stays black for about 1.5 seconds (a guess), any open screen such as the keypad or a note is closed, you are moved to the cell while the screen is black, and the picture fades back in over about 1 second. The message becomes shorter and less cheerful, for example "You wake up in your cell." No checkpoint, no lost progress, as now.
Why: Capture is the moment the player fears all game, and today it is an instant teleport with "You were caught! Back to your cell...". That reads like a reset button and takes the threat out of the guard. A hard cut to black with a hit sound costs almost nothing and makes the same rule feel like something happened to you. Closing open screens removes a fragile case the reviewers flagged: being caught while the keypad is open.
Replaces: nothing. The standing decision "No checkpoints. Capture returns to spawn with progress kept" is kept: its reason (the map is small) still holds.
You give up: about 2.5 seconds of control per capture.
Depends on: whether a capture with the keypad open currently leaves the player stuck, unverified.
Cost: small. A camera fade and a sound in the capture event, plus closing the keypad widget.
How to check: get caught with the keypad open. You must come back in the cell able to move, look and interact, with no keypad on screen and the mouse cursor hidden.

## D-004 | Last run in the dark when the exit unlocks | ACCEPTED
Date: 2026-12-19
Decision: When the third terminal is correct and D3 opens: a heavy sound plays, and the lights in the hub, Corridor B and the control room go out and stay out. One light stays on (or comes on) above D3 so the open exit is the only lit thing across the hub. The flashlight keeps working. The guard does not change: no alarm, no chase, no speed-up. Lights in the start room, the cell, the lab and the exit side are left as they are.
Why: Today the most important moment of the game is a text line, and the walk to the exit is the easiest walk of the session. A game should end on its hardest and most tense minute. This uses the rule the game is built on, light is a risk: you have to cross 20 metres of dark hub towards one lit doorway, and switching your flashlight on lets the guard see you from much further away (range x1.6). The player already knows that rule by then, so it is fair. It reuses the light-hiding routine from the music box, so nothing new has to be invented.
Replaces: the backlog proposals "siren chase" and "power director", which are cut (see D-007). The standing decision that the guard stays slow, dumb and mostly ambient is kept; that is exactly why the finale changes the lights and not the guard.
You give up: a loud chase ending. Also, a player caught during the last run restarts from the cell and has to cross the dark hub again.
Depends on: (a) the lights can be picked by room, with a tag or a folder, the way the fuse box already switches "tagged lights", unverified for the hub; (b) there is a light near D3 or one can be added; (c) the flashlight is not strictly required, because it could in theory be walked past in Corridor A. That is why the start side is left untouched and the D3 light stays on: a player with no flashlight can still find the exit. Check in a playtest with no flashlight.
Cost: small to medium. One event on the D3 unlock, tags on the hub lights, one light at D3.
How to check: finish the terminals and walk to the exit without ever picking up the flashlight. You must be able to find D3 by its light alone. Then do it again with the flashlight on and see whether the guard notices you; he should, sometimes.

## D-005 | A real ending | ACCEPTED
Date: 2026-12-19
Decision: Walking into the end zone in the exit room takes control away from the player, fades to black over about 2 seconds, plays the music box tune over the black screen, shows the end text, and after about 8 seconds (a guess) returns to the start of the game or quits. The text loses "Thanks for playing" from the first line; keep it as a second, smaller line if wanted.
Why: Today "YOU ESCAPED! Thanks for playing." appears and the game carries on, so the player stands in a room wondering whether it is over. The last thing a player sees is what they remember. The music box is the sound of the first scare; hearing it again over black suggests they did not really get away, and it costs nothing because the sound already exists.
Replaces: the current end text.
You give up: nothing built. The player can no longer walk around after winning.
Depends on: nothing.
Cost: small. Fade, sound, disable input, a delay, restart or quit.
How to check: reach the exit. Within 3 seconds the player must have no control and the screen must be black; nobody watching should ask "is that it?".

## D-006 | Every required action makes a sound, using the sounds already in the project | ACCEPTED
Date: 2026-12-19
Decision: Add sound, and in four places a short camera shake, to the actions that are silent today. Use only the audio already in the project. My matches are guesses, because I have not heard the files; swap them freely.
- Doors D1, D2, D3 and the observation door opening: one of the 8 ambient metal sounds.
- Keypad keys, keycard reader, terminal buttons: the click.
- Wrong keypad code and wrong terminal: the lights-out impact, quieter. Not the "spotted" sound.
- Fuse box restoring power: the pressure ramp, then the ventilation machinery starts and keeps running as background.
- Vent grate pried open: the rare metal sound.
- Camera shake (one small shake, reused): lights-out impact, music box blackout, capture, and each head-bang hit when the player is within about 5 m.
Rule that goes with it: the "spotted" stinger is only ever used when the guard has really spotted you. If the figure in the music box event uses that same sound today, change it to the impact sound.
Why: Sound is most of what makes a horror game frightening, and it is also how the player knows that something worked. Opening a heavy door in silence, or restoring the power in silence, makes the world feel like a menu. Two of these also teach rules: the guard already hears a wrong code and the vent pry, but the player hears nothing, so being hunted afterwards seems random. If the action is loud to the player, the consequence makes sense. Keeping the spotted sound for one meaning matters for the same reason: if it also plays for the figure, the player learns it means nothing.
Replaces: nothing.
You give up: no new sounds, so a "wrong terminal" alarm is an impact, not a siren. If one sound is ever imported, make it a 2-second alarm buzzer for the wrong terminal; the existing OnAlarm event, which nothing listens to, is the place to play it. Player footsteps are the only other import worth making, and only if the check below shows there are none.
Depends on: (a) whether the player's own footsteps make a sound, not looked at. The guard hears walking and sprinting but not crouch-walking; if the player cannot hear their own steps, the game never teaches that rule. (b) Which sound the figure's stinger is. (c) Where the drone and ambient metal sounds play today, not read.
Cost: medium in total, but it is about fifteen very small jobs that can be done one at a time, each one node or two.
How to check: play the whole route with your eyes off the text messages. After each required action, you should know from sound alone that it worked or failed.

## D-007 | What is cut, so the game gets finished | ACCEPTED
Date: 2026-12-19
Decision: Nothing else is added to the game. Cut from the backlog: the siren chase, the power director (a system that switches lights off and on through the session), traps, and any new scare trigger beyond D-002 and D-004. The security cameras stay as decoration only and must never look as if they detect the player. The fake exit door in the lab stays, but gets one line when the player tries it ("Sealed.") so it reads as a dead end and not as a broken door. The crowbar hit on the guard stays as it is, and is removed instead of repaired if it turns out to be buggy when tested.
Why: The game has three scripted moments after these decisions: the opening pair, the head-bang at the lockers, and the dark last run. For a session of ten to fifteen minutes that is enough, as long as each one works every time. Every extra system is something one person has to build, test against the guard, and debug before the deadline. A camera that seems to watch you, or a door that seems to be an exit, promises a rule the game does not have; the player wastes time on it and trusts the real clues less.
Replaces: the backlog proposals listed in the brief ("Extra scares, power director, new triggers, traps and siren chase remain proposals").
You give up: the middle of the game (the lab, storage and the keycard) has no scripted scare of its own; the tension there comes from the guard, the head-bang and the sound work in D-006. If there is time left after everything above is built and playtested, the first thing to reconsider is one small event when the power comes back.
Depends on: what BP_SecurityCamera and BP_LightFlicker actually do, not read. If the camera Blueprint has any detection logic, it should be disabled, not finished. Under the standing decision on unused assets, anything left with no references after this goes through a reference check and is removed.
Cost: small. One text line on the fake door; the rest is work not done.
How to check: ask a first-time player afterwards what the cameras and the lab's east door were for. "Nothing, just the place" is the right answer.

---

Note on D-008 to D-011 (2026-12-19): the user asked what could be added after the opening, so that the feel is not all at the start. Still nothing has been played. After D-001 to D-007 the session has scares at the opening, in the hub (the head-bang next to the lockers) and at the very end (the dark last run), but the lab, the storage room and the control room have none. The answer is one moment per room, three in all, each of a different kind so they do not feel like the same trick: the real guard in the lab, the figure in storage, and a quiet "something has moved" in the control room.

## D-008 | Three additions for the middle of the game, and no more | ACCEPTED
Date: 2026-12-19
Decision: The line "Nothing else is added to the game" in D-007 is replaced by a fixed allowance of three additions: D-009 (lab), D-010 (storage) and D-011 (control room). They are built in that order, only after D-001 to D-006 are built and the game has been played from start to finish once. Each one stands alone, so the user can stop after any of them. Everything else in D-007 stays: the siren chase, the power director, traps and any further trigger remain cut, the cameras stay decoration, the fake door stays sealed.
Why: D-007 already said the middle of the game was the price of cutting everything, and named the power coming back as the first thing to reconsider. The user is right that the middle is thin: from the first step into the hub until the exit unlocks, nothing scripted happens. Three small moments, one in each of the three rooms the player must visit anyway, fill that gap. All three reuse things that are already built (the guard's hearing, the music box blackout, the music box itself), so none of them is a new system. The build order matters more than the list: an opening that works every time is worth more than a fourth scare.
Replaces: the first sentence of D-007, and its line that the middle has no scripted scare of its own. The rest of D-007 is kept.
You give up: some of the safety margin on time that D-007 bought. If the deadline gets close, drop D-011 first, then D-010. D-009 is the cheapest and should be kept.
Depends on: nothing.
Cost: none by itself. It is a rule about order.
How to check: before starting D-009, the opening, a capture, the last run and the ending must all have been seen working in one playthrough.

## D-009 | Lab: prying the vent always brings the guard | ACCEPTED
Date: 2026-12-19
Decision: The noise of prying the vent grate is heard by the guard wherever he is (today it reaches 9 m), so he always walks to the dark specimen room to look. The prompt on the grate warns the player first: "[E] Pry open (loud)". Nothing else about the guard changes.
Why: The guard only patrols the four corners of the hub, so he never comes into the lab unless he hears something, and the dark room is probably more than 9 m from any of his patrol points. That means the lab, where the player spends the most time reading clues, is likely a completely safe room, and the lab locker is never needed. With this change every player gets one certain visit from the real guard in the middle of the game, and they cause it themselves with a loud metal crack (the sound is added by D-006). They then have about 8 to 20 seconds (a guess from his speed and the distances) to crawl into the vent or get into the lab locker, and they hear him arrive in the room they just left. It is the true rule of the game, noise brings him, shown once in a place where the player has a way out. It fits the standing decision that he stays slow and dumb: he is not smarter, he just hears one more thing.
Replaces: the 9 m reach of the vent pry noise.
You give up: the lab as a guaranteed safe room. A player who stands still after prying will be caught and sent back to the cell; the grate stays open, so nothing is lost but the walk.
Depends on: (a) the guard can actually walk from the hub into the dark specimen room, unverified; (b) he cannot catch the player through the wall. The catch is a distance of 1.1 m, and gotchas.md says some guard checks use distance and not line of sight; if the catch has no line-of-sight test, a player lying in the vent just behind the grate could be caught through the wall. If so, either add the test or have him stop a little short of the grate. (c) What he sees through the observation glass, unverified. If he can see the player through the glass and starts a chase he cannot finish, that is acceptable (it ends by itself after 8 seconds), but it must not get him stuck. (d) How long he stays before going back to the hub.
Cost: small. One number and one line of text. The checking in (b) is the real work.
How to check: pry the grate while he is at the far south corner of the hub, crawl into the vent and wait just inside. He must arrive, must not catch you, and must leave again within about half a minute.

## D-010 | Storage: the power comes back, then goes, and the figure is in the room | ACCEPTED
Date: 2026-12-19
Decision: When the fuse goes into the fuse box, the power comes on as now (with the sounds from D-006). About 3 seconds later (a guess) the music box blackout runs a second time: all lights out, flashlight off, impact sound, and the figure stands inside the storage room, about 3 to 4 m from the fuse box, on the side of the door. When the player looks at it, or after 8 seconds (a guess; the first time it is 25), the lights and the flashlight come back and it is gone. This happens once. It is the last time the figure appears in the game.
Why: Restoring the power is the one moment of relief in the session: the lights come on and a locker unlocks. Taking that relief away three seconds later is the strongest thing that can be done with it. The first time the figure is 8 m away at the end of a corridor; this time it is in the same small room, between the player and the only door. Closer and in the way is a clear step up, and stopping there keeps it from becoming a habit. It is placed inside the room, not in the doorway, on purpose: the real guard walks past that doorway on his patrol, and the two must never be seen side by side. Everybody gets it, because the fuse box is required. It is the event that already exists, called a second time with a different spot, so no new system.
Replaces: nothing. It respects the rule from D-002 (the figure never moves and only appears in a blackout) and the rule from D-006 (it uses the impact sound, not the guard's "spotted" sound).
You give up: the figure as a one-time surprise. Also about 5 to 10 seconds in which the player stands in the dark; the guard cannot hear or see anything new during it, but a player who restored the power in the middle of being hunted will find it harsh.
Depends on: (a) the blackout can be run twice. Today it "can happen once" and its position is fixed; it needs a place input and a second use. (b) The lights that the fuse box has just switched on must also go out and come back correctly; the restore only brings back the lights it saved, so the order of the two events matters. Unverified. (c) The layout of the storage room, not known to me: the spot must be visible from the fuse box and must not be where the guard can stand. (d) Whether the guard ever enters storage; he should only do so after a noise.
Cost: small to medium. One input on the existing event, one timer after the fuse box, one position to choose in the editor.
How to check: restore the power facing the fuse box and do not turn round. The lights must come back after 8 seconds anyway. Then repeat and turn round: the figure must be clearly visible at once and gone the moment the lights return.

## D-011 | Control room: the music box is waiting there | ACCEPTED
Date: 2026-12-19
Decision: When the keycard opens D2, the music box is no longer in the start room. It is on the desk in the control room next to the terminals, playing its tune, which can be heard faintly from Corridor B. The player can stop it with [E]: it clicks and goes silent. Nothing else happens. No blackout, no figure, no effect on the guard.
Why: After two loud moments (the guard in the lab, the figure in storage) the game needs a quiet one before the dark last run. An object that has moved by itself to the place the player is about to go is the cheapest unsettling thing there is: one object placed somewhere else and one sound. The player already knows what happened last time this box stopped, so they will stop it, or solve the terminals with it playing, expecting the worst, and the worst does not come. That waiting is the scare. It also sets up the ending from D-005, where the same tune plays over the black screen. Because it does nothing, it cannot teach a false rule and cannot block anybody.
Replaces: nothing.
You give up: an explanation. The game never says who moved it. And a player who is caught and walks back through the start room may or may not notice that the box is gone from there.
Depends on: (a) whether the music box tune is a sound placed in the world that gets quieter with distance, unverified. If it plays at the same volume everywhere, it must be changed for this to work. (b) Whether the box can be moved during play; if not, hide the one in the start room and show a second, plain copy in the control room. (c) There is a flat surface near the terminals to put it on; a security desk model exists in the project, but whether it is placed was not checked. (d) The box must not start its tune again or re-run its event after a capture.
Cost: small. Move or swap one object when D2 opens, start one sound, one extra "stop" on the interact.
How to check: open D2 and stand in Corridor B: the tune should be just audible. Stop the box and wait 30 seconds. Nothing must happen.

---

Note on D-012 to D-014 (2026-12-19): the user played the game as far as the third terminal and asked for more scripted scares set off by walking over a spot, "because it isnt much right now beside the start". That play was of a build that does not yet contain D-009, D-010 or D-011, so the three scares meant for the lab, the storage room and the control room were not there to be judged, and a door bug stopped the dark last run and the ending from being seen. The user's impression is correct for the build they played. Most of the answer is therefore to build what is already accepted. On top of that, two rooms still have nothing even on paper: the first step into the hub, and the lab before the vent. D-013 and D-014 fill those two. Both are quiet on purpose, because the user found the new sounds too intense.

## D-012 | Five scares after the opening instead of three, then the list is closed | ACCEPTED
Date: 2026-12-19
Decision: The allowance in D-008 goes from three additions to five: D-013 (hub) and D-014 (lab glass) are added. Build order: D-009, D-010, D-014, D-013, D-011. Before any of them, play once from the third terminal to the end to confirm the D3 door fix and the ending. After these five, no more scares are added and the time goes to the characters. Nothing in this batch closes a door behind the player.
Why: With all of it built, the player meets something in every room on the route, in this order: the music box and the dying lights (opening), the guard seen for the first time (hub, D-013), the figure behind the glass (lab, D-014), the guard coming for the noise (lab, D-009), the figure in the room (storage, D-010), the music box that has moved (control room, D-011), and the walk in the dark (end). That is seven moments in ten to fifteen minutes, about one every two minutes, and no two in a row are the same kind. More than that and they stop being surprising. The order is chosen so that the work is shared: D-010 needs the blackout to accept a place and a duration, and D-014 then uses exactly the same thing. D-011 stays last because it is the one to drop if time runs out. Doors that shut behind the player were considered, since the doors already have a Close function, and refused: a player caught on the wrong side of a closed door is sent to the cell and can end up unable to get back, which would make the game impossible to finish.
Replaces: the number "three" and the build order in D-008, and the matching line under "Standing user decisions" in the brief. The rest of D-008 and all the cuts in D-007 stay.
You give up: roughly half a day of building and testing (a guess) that would otherwise go to the characters. Also the "door slams behind you" scare, for good.
Depends on: the D3 door fix and the ending have not been seen working yet.
Cost: none by itself. It is a rule about number and order.
How to check: after everything is built, write down the time of each scare during one playthrough. No gap should be longer than about three minutes, and nobody should be able to say "that one again".

## D-013 | Hub: the first time you see the guard, he is walking away | ACCEPTED
Date: 2026-12-19
Decision: A one-time invisible trigger across the hub end of Corridor A (about x 450 to 550, a guess), after the flashlight. When the player walks through it, the guard is sent to a point at the far east side of the hub, near D2 (about x 2450, y 0, a guess), using the same "go and look at that place" function that noises use. No sound is added, no stinger, no text. If he is already chasing or already knocked down, the trigger does nothing and is used up.
Why: Today the first meeting with the guard is left to chance: he may be at the far corner, or he may be standing in the doorway as the player walks in holding a lit flashlight. With this, the first thing the player sees on reaching the hub is a man in uniform crossing the lit room with his back turned, slowly, from the safety of a dark corridor. Seeing the threat before it sees you is what makes the hub feel dangerous for the rest of the game, and it shows what he looks like and how slow he is without a single word. It also protects new players from being caught in their first ten seconds in the hub. It costs one trigger and one call to something that exists. It stays true to the standing decision: he is not smarter, he is only told where to walk once.
Replaces: nothing.
You give up: the chance of a surprise meeting at the doorway on the first entry. If he happens to be on the east side already, the player sees little; that is the price of not teleporting him, which would look wrong.
Depends on: (a) the far point must be more than 16 m from the Corridor A doorway, because he sees a lit flashlight at up to 16 m; (b) what he does on arrival (how long he looks around, which way he faces), unverified; (c) the player shining the flashlight at him will bring him over. That is the real rule of the game (light reveals you) and is left as it is, but check that a new player can still back away in time. (d) The point is reachable for him (see gotchas.md on points too close to a wall).
Cost: small. One trigger box, one function call, one check of his state.
How to check: start a new game five times and walk to the hub. Each time he should be seen moving away or already far, and never be within 10 m of the doorway when the player arrives.

## D-014 | Lab: the figure behind the glass | ACCEPTED
Date: 2026-12-19
Decision: A one-time invisible trigger on the lab floor in front of the observation glass, where the player stands to look at the fuse. When the player walks into it, the existing blackout runs in a short form: all lights out and flashlight off for about 1.5 seconds (a guess), the figure standing in the observation room right behind the glass with its backlight, then lights back and the figure gone. No impact sound and no camera shake on this one; silence is the point. It does not wait for the player to look. If the guard is investigating or chasing at that moment, the trigger waits and fires the next time the player walks through.
Why: The glass is the one place in the lab every player walks up to, because the fuse they need is visible behind it. For a second and a half the room they are looking into is the only lit thing, and something is standing in it. Then they find out that the only way to the fuse is to crawl through a vent into that same room. It is the same pattern as the opening (see it, then be made to go where it was), which is why it works. It also puts the three appearances of the figure in a clear order: far away down a corridor, then close but behind glass, then in the room with you (D-010). Nobody can be harmed or blocked by it, and the guard never enters the observation room, so the two cannot be mixed up.
Replaces: the wording in D-010 that the storage appearance is the second one; it becomes the third and is still the last. The rule from D-002 is kept: the figure does not move and appears only in a blackout.
You give up: some of the shock of D-010, since the player will have seen the figure twice by then. A player who happens to be looking at the floor or reading a note position may miss it; it is not repeated.
Depends on: (a) the blackout accepting a place, a duration and a "no sound" option; the first two are needed by D-010 anyway. (b) Whether the glass lets the backlit figure be seen clearly from the lab side, unverified. (c) Where exactly players stand to look at the fuse; place the trigger after watching one person do it. (d) Whether there is one figure that is moved or a second copy placed; either is fine. (e) The lab is always visited before storage, because the D1 code is in the lab; if a player can open D1 without the lab clues, D-010 could come first, which is acceptable.
Cost: small once D-010's change to the blackout exists. One trigger box, one position behind the glass.
How to check: walk up to the glass to look at the fuse without knowing where the trigger is. The figure must be seen without having to turn the camera, and the flashlight must work again as soon as the lights return.

---

Note on D-015 to D-018 (2026-12-19): the user objected to the music box and the figure coming back in the middle of the game: "i dont want it to feel like i just placed stuff there to fill a room". The objection is right and the fault is in my earlier decisions. I chose D-010, D-011 and D-014 because they reused things already built, and that is exactly what makes them read as the same props dropped into each room: after the second time the player knows the trick. The new rule is: the figure and the music box each appear once, in the opening, and never again. Every later moment uses an object that already belongs to the room where it happens, has a cause the player can see, and works in a way no other moment does. Nothing below has been played.

## D-015 | The figure and the music box appear once each; the three repeats are withdrawn | PENDING
Date: 2026-12-19
Decision: D-010 (figure in storage), D-011 (music box in the control room) and D-014 (figure behind the lab glass) are withdrawn and what was built for them is removed: the timer after the fuse box, the moved or copied music box, the lab glass trigger, any second copy of the figure, and the short blackout function if nothing else uses it after that. D-009 (prying the vent brings the guard) and D-013 (the guard walking away on first entry to the hub) stay. Three replacements are added: D-016, D-017, D-018. The control room gets nothing new. Build order: the removals first, then D-016, D-018, D-017. If time runs short, drop D-017 first, then D-016. After this the list is closed and the time goes to the characters.
Why: A scare works once. The figure at the end of the corridor is strong because the player has never seen it; a second and third visit teach them that it is harmless and that it turns up on a schedule. With this change the session reads: the music box and the figure (opening), the guard seen from behind (hub), a light that answers you (lab, D-016), the guard coming for your noise (lab vent, D-009), something moving by itself on the other side of the glass (observation room, D-017), something falling when the machines start (storage, D-018), the walk in the dark (end). Seven moments, seven different mechanisms, so the last one tells the player nothing about the next. D-009 and D-013 stay because they are not props: they are the real guard following the real rules, once where the player causes it and once where the player only watches. The control room is left alone on purpose. It already has its own event, which belongs to it: a wrong button brings the guard, and the right sequence kills the lights and starts the last run. Adding something there would be filling a room.
Replaces: D-010, D-011 and D-014 entirely; the list and build order in D-012 (the rest of D-012, including the refusal of doors closing behind the player, stays); the matching lines in the brief.
You give up: the work already done on D-010, D-011 and D-014. The figure is seen for a few seconds in the whole game. The music box tune still plays over the black screen at the ending (D-005); that is a sound over black, not an object placed in a room, and I am keeping it, but the user should say if it also feels like a repeat.
Depends on: nothing for the removals. Under the standing decision on unused assets, check references before deleting anything.
Cost: small. Removing three small pieces, about an hour (a guess).
How to check: in one playthrough the figure and the music box object must each be seen exactly once, both before the hub.

## D-016 | Lab: the exit sign goes dark when you try the sealed door | ACCEPTED
Date: 2026-12-19
Decision: The first time the player tries the fake exit door in the lab and reads "Sealed.", the green exit sign above it switches off about one second later and stays off for the rest of the game. No sound, no shake, no other light changes.
Why: A lit green exit sign is a promise, and almost every player will walk to it. Today the door says "Sealed." and the sign keeps glowing, which is a little absurd. If the sign dies a second after the player gives up on the door, it feels as if the building heard them and took the promise back. It is tiny, silent, and caused by the player's own action, so it cannot look like something placed to fill a room: it is the room's own door and sign. It also makes the dead end final, so nobody returns to try again.
Replaces: nothing. It adds to the "Sealed." line from D-007.
You give up: a green light in the lab. Not every player tries the door, so some will never see this; that is acceptable for something this cheap.
Depends on: how the sign is lit (a light, a glowing material, or both), unverified. If it is only a glowing material, the material needs a second, dark version. It must not be one of the lights the last run switches off and on, or the two will fight.
Cost: very small. One delay and one switch on the sealed door's interact.
How to check: try the door, keep looking up at the sign. It must go dark about a second after the text, with no sound, and still be dark after a capture.

## D-017 | Observation room: the gurney rolls past the glass | ACCEPTED
Date: 2026-12-19
Decision: About one second after the player takes the fuse in the observation room, the gurney out in the lab rolls slowly by itself across the floor in front of the glass, about 3 to 4 m in about 5 seconds (guesses), slows down and stops. No sound. It stays where it stopped for the rest of the game. It must stop clear of every doorway and of the guard's way to the dark room.
Why: The observation room exists to watch the lab through glass, and at this moment the player is doing exactly that for the first time from the inside. Something heavy moving on its own, in silence, in the room they must walk back through, is a different fear from anything before it: nothing is dark, nothing appears, nothing is loud. Because D-009 has probably just brought the guard into the lab area, the player also cannot be sure whether he pushed it. They then have to open the door and walk past it. It happens to everybody, because the fuse is required.
Replaces: D-014 as the lab's scripted moment.
You give up: nothing built, but this is the most delicate of the three to build, which is why it is the first to drop.
Depends on: (a) the gurney can be seen through the glass from where the player stands to take the fuse, unverified; (b) the gurney can be moved during play (it must be set as movable); (c) its path and stopping place, to be chosen in the editor: it must not block a door, the vent or the guard's path, and must not push or trap the guard or the player. The simplest way is to let it pass through characters while it moves. (d) The gurney must not be something the guard's navigation needs to walk around; check that he still reaches the dark room after it has moved.
Cost: small to medium. One timed movement started by the fuse pickup, plus the collision check with the guard.
How to check: take the fuse while facing the glass. The gurney must be seen moving without turning the camera. Then pry the vent in a second run with the guard on his way and confirm he is never blocked or pushed by it.

## D-018 | Storage: something falls when the machinery starts | PENDING
Date: 2026-12-19
Decision: When the fuse goes into the fuse box, the power comes back and the ventilation starts as now. About two seconds later (a guess) a small box on a top storage shelf, behind the player as they face the fuse box, drops to the floor as a real falling object. It makes one impact sound at the place where it lands, at the lowered volume, and nothing else. The guard does not hear it. The box must not be able to block the door or the keycard locker, and the player must be able to walk through or past it.
Why: This is the one honest jump in the middle of the game, and it has a cause the player understands a moment later: the machines started, the shelves shook, something fell. That is why it will not look placed. It comes at the moment of relief, when the lights have just come on, in a dead-end room where the player already feels cornered. It uses the storage room's own shelves and its own job in the story, which is the power. It is a different kind of event from all the others: a physical object, close, sudden, and over at once. The guard is deliberately left out, because the storage room has no hiding place and sending him there would be a capture the player could do nothing about.
Replaces: D-010 as the storage room's scripted moment.
You give up: the second appearance of the figure. One sound that is sudden, in a game where the user found sounds too intense; it is a single hit at a single place, not a repeating noise, but lower it further if it annoys.
Depends on: (a) the storage room layout, not known to me: there must be a shelf behind or beside the fuse box position, and a landing spot away from the door and the locker; (b) a small box or crate model that can be switched to a falling object; the existing large crate is too big for this; (c) falling objects can wedge characters in tight places, so the box should let the player and the guard pass through it once it has landed, or be small enough to step past.
Cost: small. One box, one delay after the fuse box, one sound on landing.
How to check: restore the power five times in a row (restarting each time). The box must fall every time, land in roughly the same place, and never stop the player reaching the door or the keycard locker.

## D-019 | The flashlight fails twice and has to be tapped back on | ACCEPTED
Date: 2026-12-20
Decision: Requested directly by the user and built the same day, not a designer proposal. About two minutes after the flashlight is picked up (100 to 140 s of game time, random), it flickers for about a second and goes out. F does nothing while it is out. The player presses R: the character taps the flashlight once or twice (random) and it lights again. This happens at most twice per level, the second time about two minutes after the first fix. The first time only, the HUD shows "[R] Tap the flashlight" until it is fixed.
Why: the user's request. The light is the player's only safety, so losing it for a moment at an unplanned time adds pressure between the scripted scares.
Replaces: nothing. It adds to "F toggles light" and to the flashlight rules in brief.md.
You give up: the tap is a click sound, a small camera shake and a spark of light. Since 2026-12-20 it also plays a two-handed animation (A_FP_FlashlightTap_1 or _2, one or two slaps) with a flashlight prop in the right hand that shows only during the tap; the animation overrides the whole body, so the legs freeze in the shadow for about a second. The second failure has no hint, so the player must remember R.
Depends on: unplayed. The failure waits and retries (every 15 to 20 s) if the light is off, the player is in a locker, or a blackout is running, so it never overlaps a scripted blackout. The guard does not hear the taps.
Cost: small. BP_LockdownCharacter (seven functions, five variables, IA_FixFlashlight on R in IMC_Lockdown) and one text line plus SetFixHint in WBP_InteractHUD.
How to check: pick up the flashlight and wait two minutes with it on. It must flicker, die, show the hint, ignore F, and come back after R. Wait again: the second failure shows no hint. After that it must never fail again.
