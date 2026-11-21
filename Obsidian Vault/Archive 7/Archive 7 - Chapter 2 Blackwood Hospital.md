# Archive 7: Chapter 2, Blackwood Hospital

Part of [[Archive 7 - Overview]]. Studio place "Chapter 2".

## Map and scale
- Exterior and interior are one open map, with racetrack-loop hallways. Reuses and upgrades BW_ props.
- Follow his 4 blueprint sheets 1:1 at x1.25 scale (160x144 becomes 200x180 studs). Building 200x180 studs, 22.5-high floors, 45-high lobby, 300x300 property.
- Only edit the Chapter 2 place. May read Chapter 1 and the lobby as quality references.
- Exterior should replicate his reference images. Realistic terrain grass is OK, at most about 30 dead oaks, wet reflective ground, his uploaded decal pack and reference renders.
- Built in passes: exterior first, interior later, one room at a time if needed.
- Oct 31 decals: place ivy, vines and stain decals almost touching the wall so they can't be made to disappear. Make decals visible from two angles, double-sided (a copy on the back, 2 sides only, not 4).
- Oct 31: wants the exterior fence, gate and lamps modelled in Blender (like his aerial reference). Toilet and vending machine remade from his photos.

## Layout
- Ground floor: patient, emergency, exam and chemistry rooms. Open layout. No fountains, no chapel. Front reception desk only.
- Numbered rooms (101, 102...), as many as needed.
- Lobby cage trap and lever. Locked south gate exit unlocks after capture.
- Generators sit in hallways, ready to work and power. Hiding spots are in rooms (under beds etc.).
- Hospital lighting: a few dark corridor spots, neon tubes look off when lights are off.
- Lobby (Oct 31): like his reference renders, green lower walls with white above (parts must not overlap), checkered floor. Minor props (plants etc.) get no detail, just named placeholder boxes at about 0.2 transparency. Don't touch his waiting chairs. Reception desk must be high quality (Blender allowed; computer screens need not be Blender).
- Hospital lights come on and stairs auto-unlock once the generators are repaired.

## Build rules
- Walls, doors and windows: blocks must not overlap and must leave no gaps. At joints one block runs all the way through while the other ends against its side (T-joint). Windows partly blocked by walls should be removed or moved (window bars don't count as blocking).
- Prefers multi-part high-quality pillars and props.

## Stalker
- Look: bald, no eyes or eyelids (slightly caved-in sockets, broad like the old model). Mouth shut with thin metal wire stitches across two small lip bumps. Flat veiny skin. Torn hospital gown covering him (short-sleeve pale blue gown, dark-blue snowflake print, white collar, open back). No Victorian clothes.
- Nov 10 remake: wants a long jaw sculpted closed with stitches (clay-style sculpting). Coat replaced by an oversized high-quality hospital gown.
- Kill: jabs its hands through the chest like a spear (it can no longer eat prey). Pierce kill goes through the torso, then the player ragdolls to the floor (downed crawl plays if not dead). On death the screen just fades to black. Hit animation stays the same as Chapter 1.
- Can't be killed yet. Screeches and starts turning to shadow when it attacks.
- Spawns after a fixed 1-minute grace timer, even before generators work. Spawning is switched off while he tests gameplay; re-enable after.
- Ceiling crawl. Wants jumpscares placed around the hospital.
- Each texture file must be under 20MB.

## Medicine and alarm (Nov 6)
- Pharmacy key is found at a random spot on the second floor and opens the pharmacy where the medicine vial is.
- Taking the vial sets off a quieter alarm, kills the lights into red ambulance-style emergency lights, forces a hunt, and gives the Stalker +20% to all stats on every difficulty (Nightmare one-shots).
- Picking up the medicine is optional. The Stalker chases only the vial carrier. If the carrier dies, the vial resets.
- Lure it upstairs, then drop down so it has to rush the stairs. The Stalker must be able to get through doors to reach upstairs.
- Dropping the vial: the hunt continues and the Stalker resets the vial when it reaches it. Passing to another player: the Stalker switches to that player. A hand-off is just drop plus pickup. 3+ pickups within 20s gives a 10s pickup cooldown.
- Only a player who escapes with the vial in their inventory gets it. A holder can't pick up another.
- If the Stalker is stuck or not moving for about 10s while the vial is active, the vial resets and the Stalker goes back to hunting the remaining players. The vial must always be reachable.
- Escaping always requires trapping the Stalker in the cage.

## Progression (Nov 10, supersedes the generators-first-then-key flow)
1. Grab screwdriver.
2. Complete the required number of generators (shown in a Chapter 1-style objectives UI).
3. Find the generator room key. It opens only the bigger door leaf. Rooms' doors should swing inward.
4. Repair the two big generators using a crafted toolbox (screwdriver + hammer + wrench + toolbox case; placeholder for now) via a hold-E minigame: unscrew panel, connect wires, crank shaft, flip 6 switches, button off-to-on. Both must finish.
5. Pharmacy key upstairs.
6. Two endings: cage the Stalker, or also take the medicine and cage it.
- Caught Stalker is dragged underground by black and purple arms while screaming.
- Alarm = rotating red ambulance lights.
- Operating room unlocks for an item (TBD).
- UI colours should match the hospital vibe. Door prompts kept simple.
- Generator UI is broken; he will give a detailed spec later.

## Generators and consumables (Nov 10)
- Generator count depends on players:
  - 1-2 players: 3 generators (2 real, 1 decoy)
  - 3-4: 5 (3 real, 2 decoy)
  - 5-6: 7 (4 real, 3 decoy)
  - More gas spawns for bigger parties.
- Real generators have a smooth black cable from their side to a big generator (2 real: one each side; 3 random; 4: two each side). Decoys have none.
- Toolbox Case must always spawn accessibly on the first floor.
- Items may spawn in any room except medicine. Key items are guaranteed.
- Screwdrivers spawn scaled to player count (one per player; you can't carry a second). A screwdriver and a Gas Can are used up by each real generator but not by a decoy.
- One extra screwdriver spawns for crafting the Advanced Toolbox. The Advanced Toolbox is kept (not single-use).
- Chapter 2 camcorder must work.

## Workflow
- Where a Blender asset is needed, put a placeholder block in Studio and make the asset in Blender at high quality, then say what to export.
- GPT handles small surface detail (scratches, peeling, marks, cracks). Claude makes the actual item textures.
- Blender exports go under Desktop\Archive 7\Chapter 2 The Blackwood Hospital.
- He imports Blender FBX exports into Studio himself at scale 0.01x.
- Keep the Studio workspace tidy: delete imported models that won't be used, and move ones that will be used (sources and templates) into ServerStorage.
- If Claude can't do colours or decals, he will do them himself. He also edits the place at the same time.
