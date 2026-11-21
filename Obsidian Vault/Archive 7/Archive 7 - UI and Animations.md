# Archive 7: UI and Animations

Map of where the game's UI and animations live (Studio places: Archive 7 lobby, Chapter 1, Chapter 2). Part of [[Archive 7 Project]]; rules in [[Standing Rules]].

## Shared UI
- Theme and shared parts: ReplicatedStorage.A7UI (Theme, Settings, ObjectiveChecklist, NPCDialogue, RunReviewPanel). Gold-on-dark glass cards, gold strokes.
- Prompts use the Archive 7 card look in every place (A7_PromptUI in the lobby, Chapter2PromptUI with an icon per action).
- Roblox backpack hidden everywhere (A7_NoBackpack). Chat bubbles restyled only (A7_ChatAppearance).

## Lobby UI (place: Archive 7)
- A7_LobbyUI: title menu, lobby HUD, settings and credits.
- A7_ShopUI: Silas's shop, INVENTORY, QUESTS; A7_PerksUI: perk slot and perk inventory.
- A7_ReleaseClient: rules window ("I understand"), update log (X top right), UPDATES button under INVENTORY/QUESTS, announcements, the update cinematic and the "Welcome to the ... update!" title.
- A7_PadPanel: party pad panel that slides up from the bottom. A7_TeleportScreen: teleport screen.
- A7_SilasClient / A7_SilasMedicineClient: Silas dialogue and the medicine quest. A7_OverheadTags + A7_TitleFX: overhead tags and title effects.
- A7_FastestRunsTabs: Solo/Team tabs on the fastest escapes board. Admin only: A7_AdminClient (backtick bar), A7_RunReviewUI.

## Chapter UI (Chapter 2 names shown; Chapter 1 has the same set)
- Chapter2HUD (health bubble + stamina), Chapter2Hotbar (bottom square slots), Chapter2Objectives, Chapter2DeathScreen (respawn / spectate), Chapter2EndScreen (two-page results sheet), Chapter2HeartbeatClient (hiding heartbeat), A7ScreenFX (damage, low health, bleed-out, healing, death), A7_DotCrosshair, Chapter2FlagWarning (run-validity warning), A7_PerkBadges.

## Cinematics
- Update cinematic: ReplicatedStorage.A7ReleaseCinematic, played by A7_ReleaseClient; length set in ReplicatedStorage.A7Release.CinematicSeconds (24s). See [[Archive 7 - Overview]] for the sequence.
- Chapter 2 shelf reveal: A7_ChapterUnlocks (lobby). Plays once per player ever; saved in datastore A7_PlayerSeen_v2 by ServerScriptService.A7_ReleaseServer.
- Chapter reveals 3-7 and finales: ReplicatedStorage.A7Cinematics + A7CinematicConfig, client A7_CinematicClient, server A7_CinematicDirector. Studio-only preview panel ("Cinematics preview" button).

## Animations
- Player animations (KeyframeSequences): ReplicatedStorage.Chapter1Anims and Chapter2Anims: Walk, Run, UseKey, BandageSelf, Revive, Hammer, Pry, ReloadBattery. Played by Chapter2PlayerAnims (and the Chapter 1 equivalent).
- Downed set (both chapters): ReplicatedStorage.A7_AnimKeyframes: A7_Downed_Fall, A7_Downed_Idle, A7_Crawl.
- Chapter 1 Stalker: ReplicatedStorage.Chapter1StalkerClips: Attack, Idle, Run, Walk.
- Chapter 2, waiting to be uploaded: Workspace.AnimationsToUpload (Stalker_Ch2_Spear_Kill_Scene, Stalker_Ch2_Hit_Scene, and an unpublished copy of the player set).
- Procedural: A7_ItemPoses (upper-body item poses on all characters), Chapter2CrouchPose. Chapter2StalkerMotion is switched off (Nov 16).
- Lobby motion: CandleFlicker, FloatingSway (floating items bob and tilt), GrandClockClient (lobby clock shows the player's local time).
- Animation rule: sparse keyframes (e.g. frames 0, 60, 120, 180) and let easing curves shape the motion; fix only what Kev asks and keep his poses.
