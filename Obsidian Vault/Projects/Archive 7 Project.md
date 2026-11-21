# Archive 7 (project hub)

Roblox horror game, formerly "Out of Focus" and "IN FRAME". A library hub with chapter entrances. Only Chapters 1 and 2 are being built for now.

Detailed notes: [[Archive 7 - Overview]], [[Archive 7 - Chapter 2 Blackwood Hospital]], [[Blender Models Index]].

## Current state (as of 2026-11-16)
- Chapter 1 (Blackwood Manor) is built and under tuning. Rules are in [[Archive 7 - Overview]].
- Chapter 2 (Blackwood Hospital) is in build. Layout follows his four blueprint sheets at x1.25 scale. Build rules: [[Archive 7 - Chapter 2 Blackwood Hospital]].
- Lobby: chapter wings stay staged until the admin command `update chN` releases them. Released chapters open only after the previous chapter is completed. In Studio all chapters show with doors open.
- Update-event cinematic is designed (clock ticks, time-stop, shatter, warp, flash) but not built.
- Cosmetic skins for camcorder, flashlight and candle are planned. Do not make them yet, unless Kev asks.
- Planned: cosmetic gamepasses, leaderboards, an ad campaign for release.

## Open items
- Rules GUI with an "I understand" button and an update-log popup on first join after an update.
- Chapter 2 generator and progression spec: Kev will supply the detailed spec for the generator UI.
- Chapter 2 Stalker: the model is to be replaced later. Keep the current jaw and stitch design unless he asks.

## Key references
- Project scope, lore and Chapter 1 rules: [[Archive 7 - Overview]]
- Chapter 2 build rules, Stalker look and workflow: [[Archive 7 - Chapter 2 Blackwood Hospital]]
- What assets exist and where: [[Blender Models Index]]
- Export and import method: [[Blender Export and Import]]
- Studio method: [[Roblox Studio Workflow]]
- [[Archive 7 - UI and Animations]]: where the UI, cinematics and animations live.

## Log
- 2026-11-16: Vault hub created from Kev's stated rules and the existing Archive 7 notes.
- 2026-11-16: reference second pass checked Animation Events, Keyframe Optimization, Decimate modes and UIStroke/CanvasGroup tweens against official pages; notes corrected.
- 2026-11-17: Update 2.1 work. Camcorder is now the Night Vision Camera (no flash) in Ch1 + Ch2. New Loudspeaker item in Ch1 + Ch2 (blast stuns the Stalker 4 s within 55 studs, 1/3 battery, 12 s cooldown; icon rbxassetid://111783927345436). Blender model + 4 reskins (Teacup, Tome, Chronos, Gravekeeper) exported to Desktop\Archive 7\New Items (FBX + Color/Roughness/Metalness PNGs); skins added to Silas's shop. Ch2 Stalker now runs Chapter 1's hunting brain (smell/hearing, crouch, hiding-spot checks, sense pulse, despawn/return). Under-bed hiding lies prone. Update numbering: Update 1 = launch, Update 2 = Chapter 2, patches 2.1, 2.2 (A7Release.Patches). DataStores checked: lobby profile save/load round-trip OK.
- 2026-11-17: update cinematic now fades the clock to black with far ticking and star travel into the flash (no crack); Chapter 2 opening cinematic made once-per-player for real; added UI and Animations note.
- 2026-11-17: Ch2 Stalker made smooth like Ch1: unanchored server-owned body (AlignPosition/AlignOrientation) instead of per-frame PivotTo; eased turning; path points snapped to the floor; same facing and animations. Enclosed-hospital fairness: spawns 55+ studs away and out of sight, sense pulse 45 s, rests 90 s after a down and returns slower, smell x1.4 / hearing x1.25, gives up chase after 16 s, chase speeds eased (Easy .78, Normal .84, Hard .90, Nightmare 1). Backups: ServerStorage.A7_Backups.*_20261117.
- 2026-11-17: Ch2 generators: third-person camera only on small/big generators (workbench keeps its close-up), panel docks right, sphere-cast so the camera can't clip walls, mouse free, Close works. Ch2 intro plays ~1.55x faster (Chapter2EntranceConfig.Pace; same shots). Beds: every upright in-room bed hides (OR recovery bed enabled); tipped and hallway beds never do (Chapter2BedRules). GPT made 4 health/stamina HUD mockups (concepts only, nothing changed in game).
- 2026-11-17: Ch2 pass 2: Cables icon set (image id 140038373347204; upload 139863096920776 was a Decal id). Two-route objectives after power (RECOMMENDED second floor for Silas's medicine, OR cage the Stalker and leave). Carry cables (ServerStorage.Chapter2CarryCable + Chapter2CableClient): hold E on a repaired small generator to clip Cables on (only after the generator room is unlocked), carry the physics cable, hold E on a big generator to plug in; G drops, anyone can pick up the end. Generator room doors press E. One workbench per generator room (Workbench_GenRoomA/B). Loot: items go to spots of the same kind, pre-power items ground floor, caps on extras, 1 spare Gas Can, Cables = real generators. Stalker hitbox fix (GPT diff, Ch1+Ch2): melee reaches through furniture/props, walls/doors still block. Lore text: Curator -> Silas, "Camcorder" skins/perks -> Night Vision Camera.
- 2026-11-17: Update plan: Update 1.0 = launch (Ch1 + lobby, music, perks, XP), 2.0 = Chapter 2, 2.1 = fixes (Kev says when), 3.0 = Chapter 3 + fixes. `update chN` should apply all earlier updates; `reverseupd` undoes everything the last command applied.
- 2026-11-17: GPT full audit of lobby/Ch1/Ch2 saved as [[Archive 7 - Audit 2026-11-17]]; Claude applied the safe Critical/High fixes (see that note). Camcorder renamed to "Night Camera" in all player-facing text (internal id stays Camcorder). Infinite respawns still on for testing.
- 2026-11-18 — Overnight batch: Robux Store (game passes VIP 299R, 2x Perks 99R, Glitched Set 199R, Broken Set 199R; coin packs 1k/35R, 3k/99R, 7.5k/229R, 20k/549R; STORE button + "+" on coins in lobby), Glitched/Broken skin sets for candle/flashlight/Night Camera/loudspeaker, Silas holds reskins/supplies as rotating 3D models, admin Stalker controls (off/freeze/normal/spawn) in both chapters, GPT bug-fix batch applied (XP/level display, instant teleports, Ch2 rain/thunder, Ch2 hide ragdoll, Reduced Motion + captions, overview mouse, Ch2 loot floors, cable collision, footsteps), Silas sick flow, update log/version label, hearing spheres + Stalker despawn, hold-to-heal bars, megaphone shockwave, quality settings, leaderboard editor. Full summary doc to follow.
- 2026-11-18: Hide + overview animations made (key poses only, Blender-previewed, built from _build/anims/a7anims.py) and published to group 910030041: Closet_Enter/Idle/Exit/KickedOut, Bed_Enter/Idle/Exit/KickedOut, Ch1 poses (SitExhausted, ClimbTree, Victory, TalkA, TalkB, ReachOut), Ch2 poses (ClimbAmbulance, SitBumper, HoldVial, HandsOnKnees, LookBack, Wave). Animation objects live in ReplicatedStorage.A7HideAnims and A7OverviewPoses in both chapter places; KeyframeSequences in Chapter 1 ServerStorage.RBX_ANIMSAVES. Root motion is inside the anims; HRP anchored at the spot's StandPoint (bed StandPoint = foot end).
- 2026-11-18: Gap fixes: all 7 Ch1 wardrobes (doors now meet in the middle, at the sides and top; doors grouped as DoorL/DoorR models; hinges brass) and the cellar CellarGlasswareCabinets mesh (doors meet at middles/joints/top; re-exported as Remakes_Nov15/Chapter1/CellarGlasswareCabinets/CellarGlasswareCabinets_GapFix_20261118.fbx). Backups in Chapter 1 ServerStorage.A7_Backups_20261118.
- 2026-11-18: GPT's hiding + overview scripts applied in Chapter 1 and 2 (A7HideMotion module, A7HideTransitionClient, A7OverviewScene, stages A7OverviewStage_Ch1/Ch2). Claude changed bed entry to the foot end, made wardrobe hinges swing with the doors, fixed seated-pose heights and re-laid both overview stages (Ch2 now outside the hospital gate, Ch1 out on the manor drive). Hiding no longer damages; kicked out after the time limit with a 30 s lock on that spot. Script backups: ServerStorage.A7_Backups_20261118 (*_BeforeHideAnims). Not playtested.
- 2026-11-21: Added Codes tab, A7_Codes system and 4 XP Boost game passes (see Codes and XP Boosts).
