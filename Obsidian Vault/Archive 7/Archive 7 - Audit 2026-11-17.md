# Archive 7 — read-only code and systems audit

Snapshot date: 2026-11-17. Audit target: the connected **Edit** DataModels for Archive 7 lobby (138596056856913), Chapter 1 (103351078834914) and Chapter 2 (93577414058494), universe 10772175093.

**39 findings: 2 Critical, 13 High, 21 Medium, 3 Low. No Studio scripts, instances, game settings, saves or published places were changed. No play session was started.** The Obsidian project hub was read only as context; notes did not override the task. This is an audit of the connected source snapshot, not proof of what is currently published.

The most urgent fixes are repeated review payouts, the missing Toolbox Case fallback material, Chapter 2's production infinite respawns, loss of critical items on disconnect, and the Stalker's key-door/progression mismatch. Patch candidates are in FIXES.json; none have been applied.

## Scope and evidence

| Place | Scripts inventoried before backup exclusions | Full-source reads attempted | Successful reads | Current/root/template sources selected for detailed system tracing |
|---|---:|---:|---:|---:|
| Lobby | 339 | 134 | 134 | 102 |
| Chapter 1 | 511 | 273 | 263 | 139 |
| Chapter 2 | 312 | 147 | 147 | 146 |
| Total | 1162 | 554 | 544 | 387 |

The 387 current/root/template sources contain 53,789 lines. Additional successful reads include dated snapshots using names other than Backup/_Before and animation authoring utilities. Ten unreadable paths were dated Chapter 1 ServerStorage snapshots whose embedded dotted hierarchy names could not be resolved by script_read; no current/executable-location source read failed. Detailed retrieval/class/disabled-state coverage is in SCRIPT_COVERAGE.md, and complete returned source is retained in audit_sources.json.

Named ServerStorage Backup/_Before/A7_Backups trees were ignored as requested. No runtime require of such a backup was identified. Searches were repeated from map/staged/Stalker roots at depth 10; no extra current scripts appeared. StarterGui and StarterPack contained no scripts in these three snapshots. Runtime-created remotes were traced to constructors, so their absence from Edit-mode tree listings was not automatically reported as missing.

All 20 distinct FIXES.json target scripts were re-read at the end: unchanged from the captured source. All three consoles were also re-read and unchanged. Because another editor is active, re-match every old substring against fresh source before applying any suggestion. A matching substring is an edit precondition, not a test pass.

### Console observations

- Lobby: 104 log lines; 89 asset-not-found failures, 12 asset-permission failures, and two TexturePack/AssetUpload InvalidArgument failures. These include live-edit/upload history.
- Chapter 1: 17 log lines; eight asset-permission failures. Existing logs also show sandboxed Studio test data, the private-run gate being disabled only in Studio, five hiding spots, nine loot items, and successful animation/preload messages from a prior run.
- Chapter 2: 68 log lines; 59 asset-not-found failures and eight asset-permission failures, including two rejections for the Loudspeaker icon 104413735753359.
- The returned logs contain no current Luau stack trace. This does **not** clear latent errors: the studios were in Edit, and no fresh runtime execution was permitted. Full log snapshots are in audit_inventory.json and audit_revalidation.json.

## (A) Systems map per place

Path shorthand: SSS = ServerScriptService; SS = ServerStorage; RS = ReplicatedStorage; RF = ReplicatedFirst; SPS = StarterPlayer.StarterPlayerScripts. Braces expand names with the shown prefix. SCRIPT_COVERAGE.md supplies exact paths for every selected source, including helpers and disabled scripts.

### Lobby — Archive 7

| System | Main scripts/modules | What it does |
|---|---|---|
| Loading, warnings and device profile | ReplicatedFirst.A7_LoadingScreen (+ LoadingUI), A7LoadingWarnings, A7LoadingBackdrop, A7_LoadingMusic, A7_DeviceProfile | Replaces core loading, preloads lobby assets and establishes initial device/quality presentation. |
| Menu and local settings | StarterPlayerScripts.A7_LobbyUI (+ MenuEffects); ReplicatedStorage.A7UI.{Theme,Settings} | Builds the title/menu/settings UI, sound groups and lobby quality/culling controls. |
| Chapter registry and unlocks | ReplicatedStorage.A7{Chapters,Config,ChapterEntrances,ChapterColors}; SSS.A7_{PlayerProgress,ChapterBadgeGate}; SPS.A7_{ChapterUnlocks,ChapterSelect,ChapterZones} | Routes chapters and derives server-owned completion/unlock state and chapter-selection presentation. |
| Release, scheduled updates and undo | SSS.A7_ReleaseServer; RS.A7Release; RS.A7ReleaseCinematic; SPS.A7_ReleaseClient | Persists a versioned release batch, stages/reveals wings, synchronizes clock events and reverses the last update command. |
| Rules and update acknowledgements | SSS.A7_ReleaseServer; SPS.A7_ReleaseClient; RS.A7Release | Tracks rules/update/reveal seen flags separately from chapter gameplay progress. |
| Party pads and countdowns | SSS.A7_PartyPads; SPS.A7_PadPanel; SPS.A7_TeleportScreen | Hosts parties of 1–6, validates difficulty/access, flushes loadouts, reserves chapter servers and presents teleport state. |
| Rejoin offers | SSS.A7_Rejoin; SS.A7RejoinStore; lobby/party UI | Stores a two-hour reserved-server rejoin offer and verifies some party presence before teleporting. |
| Wallet, inventory and shop | SSS.A7_Economy; SPS.A7_ShopUI; RS.A7{Titles,Supplies,CandleSkins}; RS.PerkData.{Catalog,Artwork} | Loads/saves shared A7Profile_v4 and validates coin purchases/equips on the server. |
| Quests, XP, levels and streaks | SSS.A7_Economy; RS.A7{Quests,Levels}; SPS.A7_LobbyObjectives; RS.A7UI.ObjectiveChecklist | Awards level unlocks and derives permanent/daily/weekly objectives and login rewards from profile/run receipts; daily login rewards are currently disabled by attribute. |
| Perk/loadout selection | SSS.A7_Economy (A7_PerkLoadout); SPS.A7_PerksUI; RS.PerkData | Selects one saved perk/supply and freezes it before the party teleport. |
| Cosmetic reskins | RS.A7CandleSkins; SSS.A7_Economy; SPS.A7_ShopUI; SS.CandleSkins models | Owns/equips candle, flashlight, night-camera and Loudspeaker skins; availability follows release state. |
| Silas shopkeeper | SSS.A7_SilasNPC; SPS.A7_SilasClient; RS.A7UI.NPCDialogue | Plays Silas's authored idle/candle animations and private NPC dialogue. |
| Silas medicine choice | SSS.A7_SilasMedicine; SPS.A7_SilasMedicineClient | Reads hospital medicine receipts, presents Give/Keep and derives sickness/request/shop-lock state. |
| Shelf/wing reveal cinematics | SSS.A7_Cinematic{Director,Server}; RS.A7{Cinematics,CinematicConfig,CinematicAssets}; SPS.A7_CinematicClient; RS.ShelfDoors | Presents private chapter-door scenes while server scripts retain progression authority. |
| Theme doors and decay gates | SPS.A7_ChapterThemeDoors, A7_LobbyDecayGate; staged CatacombWheelController and VaultLever | Opens themed wing entrances and hides/blocks unreleased or unearned areas. |
| Tags, title effects and device icons | SSS.A7_PlayerProgress; SPS.A7_{OverheadTags,TitleFX}; RS.A7Titles | Publishes level/title/device badges and their client presentation. |
| Native proximity chat and bubbles | SSS.A7_NativeChatRange; SPS.A7_ChatAppearance; RS.A7Chat{Config,Bubbles} | Keeps Roblox filtering/delivery while applying proximity gates and custom visual bubbles. |
| Lobby motion, music and ambience | SPS.{CandleFlicker,FloatingSway,Music,A7_LobbyAmbience,A7_HospitalAmbience,A7_PortalFluidSpin,A7_ElectricCapsule}; SSS.A7_GrandClockServer; SPS.GrandClockClient | Runs the library's floating decor, themed light/mist effects, music and clock. |
| Admin, whitelist and reviews | SSS.A7_{Admin,Whitelist,RunReviews}; SPS.A7_{AdminClient,RunReviewUI,RunReviewNotice}; RS.A7UI.RunReviewPanel; SS.A7RunReviewStore | Restricts admission/admin tools, reviews flagged runs and applies moderation/reward decisions. |
| Fastest-run boards | SSS.A7_FastestRuns; SPS.A7_FastestRunsTabs; SS.A7RunReviewStore | Reads chapter/difficulty/Solo-Team ordered stores and renders the central board. |
| Analytics | RS.A7Analytics; SSS.A7_AnalyticsServer; SPS.A7_AnalyticsClient | Tracks lobby/onboarding events and whitelisted/rate-limited client presentation moments. |
| Input, avatar, collision and prompt policy | SSS.A7_NoPlayerCollision; SPS.A7_{NoBackpack,NoReset,MenuAvatarVisibility,PromptUI}; DeleteLeaderboard; RbxCharacterSounds | Hides stock inventory/list/reset/audio, manages intro visibility and draws custom prompts. |
| Sandbox and authoring libraries | SS.A7StudioSandbox; Archive7Builder, A7_{ImportMaterialProcessor,AppearanceRepairV3,WingKit,LobbyAreaImports,ApplyWingTextures,RotKit,CH05ImageIds,ItemSkinData} | Isolates selected Studio stores and provides on-demand build/import/material/skin tools; these builder modules are not automatic gameplay duplicates. |

### Chapter 1 — Blackwood manor

| System | Main scripts/modules | What it does |
|---|---|---|
| Loading and cinematic handoff | RF.Chapter1{Loading,IntroCamera,CinematicLighting,LoadingMusic}; loading child modules; A7Loading{Warnings,Backdrop}; SSS.Chapter1Intro | Preloads the manor, conceals interior during exterior shots and synchronizes party entry/first-person control. |
| Private-run admission and retries | SSS.A7_PrivateRunGate; SSS.A7_ItemSpawnCheck; SS.A7_ItemSpawnGuard; SPS.A7_ItemSpawnStatus | Admits lobby parties and validates/repairs initial loot, with one reserved-server retry. |
| Respawns, wipe and spectating | SSS.Chapter1Respawns; SPS.Chapter1DeathScreen; SPS.A7_SpectatorRules | Owns per-player life counts, death deadline, spectator state and party wipe. |
| Inventory, pickups and drops | RS.Chapter1Items; SSS.Chapter1Items; SS.Chapter1{Game,Drops}; SSS.A7_ItemReplication; SPS.Chapter1{ItemsClient,Hotbar}; SPS.A7_ItemPoses | Allocates random reachable loot, validates item actions/transfers and draws first-person/third-person equipment. |
| Manor objective progression | SSS.Chapter1World; SS.Chapter1FrontDoor; SPS.Chapter1Objectives; RS.A7UI.{ObjectiveChecklist,ChapterTitle} | Scales fuses, powers room switches and advances red/skeleton keys, guest room, hammer/nails, crowbar/boards and exit key. |
| Candle life and fire | SSS.Chapter1{CandleDurability,Fire}; RS.Chapter1Items | Drains/burns candles and handles nearby flame damage/presentation. |
| Movement, stamina and traversal | SSS.Chapter1{Movement,Traversal,NoJump}; SPS.Chapter1{HUD,NoJump,TouchLayout,CrouchPose,PeekPose} | Owns speeds/stamina/speed checks, crouching, contextual traversal/fall damage and touch layout. |
| Threat, hiding and revives | SS.Chapter1Threat; SSS.Chapter1{Survival,Medic}; SSS.Chapter1_HideSpots; SS.Chapter1Heartbeat; SPS.Chapter1{SurvivalClient,HeartbeatClient} | Registers wardrobes/beds, runs heartbeat/breath exposure, down/bleedout/revive and noise. |
| Stalker hunting and navigation | SSS.Chapter1Stalker; SS.Chapter1StalkerNavigation; RS.Chapter1HorrorConfig; SPS.Chapter1StalkerAnimator | Runs blind smell/hearing patrol, investigate/chase/melee/check states, light slowing, sense pulse and despawn/return. |
| Scare scheduling and choreography | SSS.Chapter1{Scares,HorrorEvents}; SS.Chapter1{Scare,ScareDirector,VictimVoice}; RS.Chapter1ScareView; SPS.Chapter1{ScaresClient,HorrorClient,FatalJumpscare,AmbientScares}; SPS.A7_JumpscareLock | Chooses private apparitions, validates view/replies and presents nonfatal/fatal Stalker scenes. |
| Dread and screen feedback | SPS.Chapter1{DreadDirector,ChaseDread,StalkerPulse,HitFlash,PerkConsequences}; SPS.A7ScreenFX; RS.A7ScreenFXConfig; RS.A7CameraLock | Adds proximity/chase dread, flashes, damage/low-health feedback and coordinated camera locking. |
| Perks and starting supplies | SS.Chapter1Perks; SSS.Chapter1PerksServer; RS.PerkData; RS.A7{Supplies,CandleSkins}; SPS.Chapter1PerksClient; SPS.A7_PerkBadges | Validates saved loadouts, grants starting gear and implements gameplay tradeoffs and cosmetic equipment. |
| Run ledger and rewards | SS.Chapter1{RunStats,RewardRules,RunRewards}; SSS.Chapter1StatsTracker; RS.A7Levels | Tracks contributions/revives/chases/survival and commits idempotent run coin/XP receipts. |
| Progress, badges, integrity and telemetry | SSS.A7_{Quests,AwardChapterBadge}; SS.Chapter1RunIntegrity; SS.A7RunReviewStore; RS.A7{Chapters,Analytics}; SPS.Chapter1FlagWarning | Saves chapter/Hard clears, gates badge writes, records suspicious runs and publishes analytics/review evidence. |
| Escape/outro, results and return | SS.Chapter1Game; SPS.Chapter1{EscapeClient,EndScreen,EndMusicBox}; SSS.Chapter1ReturnLobby; SPS.A7_TeleportScreen | Marks individual escape, stages the exterior outro, freezes a results roster and returns players after reward writes. |
| Audio, weather and mirror rendering | SPS.Chapter1{Ambience,PlayerSounds,AmbientSounds,Lightning,LastStand}; SSS.Chapter1{Lightning,Gramophone}; SPS.MansionMirrorClient; RS.MansionMirrorRenderer; RS.Chapter1{Fx,LightningProfile} | Runs manor soundscape/lightning/LMS/music-box themes and local mirror reflections. |
| Avatar and input UI policy | SPS.Chapter1{PlayerAnims,IntroAccessoryVisibility,KitchenLighting,InteractionState,MouseUnlock,LMSPrompt}; SPS.A7DownedAnimations; SPS.A7_{NoBackpack,DotCrosshair,CutsceneGhosting}; SSS.A7_CutsceneCollision; RbxCharacterSounds | Coordinates procedural poses, visibility, prompt/input state, menus and stock-system replacements; near-field and guest-room helpers are disabled. |
| Native chat and administration | SSS.A7_NativeChatRange; SPS.A7_ChatAppearance; RS.A7Chat{Config,Bubbles}; SSS.Chapter1Admin; SPS.Chapter1AdminPanel | Provides filtered proximity chat and server-checked test/end-run admin actions. |
| Sandbox and on-demand authoring | SS.A7StudioSandbox; Chapter1_{RoomTrim,PlaceImports,Dressing,LootNodes,DoorRebuild,SwapCurtains}; A7_SwapRemakes; A7_NewAnimations.AnimBuilder | Contains authored scene/loot/material/animation utilities and isolated test-store forwarding; only required/explicitly invoked modules execute. |

### Chapter 2 — Blackwood Hospital

| System | Main scripts/modules | What it does |
|---|---|---|
| Loading, entrance and intro | RF.Chapter2{Loading,LoadingMusic,IntroCamera}; child LoadingUI/LoadingEffects; A7Loading{Warnings,Backdrop}; SSS.Chapter2Intro; SS.Chapter2Entrance; RS.Chapter2{EntranceConfig,CameraSafety} | Loads hospital/exterior, operates sliding entrance/barriers and hands synchronized cinematic control to gameplay. |
| Player setup, respawn and spectator lifecycle | SSS.Chapter2{PlayerSetup,Respawns}; SPS.Chapter2DeathScreen; SPS.A7_SpectatorRules | Sets normalized avatars, initial position/readiness, life counts, rejoin/death state and wipe decisions. |
| Hospital progression and objective routes | SSS.Chapter2Hospital; RS.Chapter2HospitalConfig; SS.Chapter2HospitalUtil; SPS.Chapter2Objectives; RS.A7UI.{ObjectiveChecklist,ChapterTitle} | Binds tagged map objects, chooses real/decoy generators and publishes the power/medicine/cage routes. |
| Generator repair mini-games | SS.Chapter2Repair; RS.Chapter2RepairConfig; SPS.Chapter2RepairUI; SPS.Chapter2RepairPose | Validates session tokens, range and staged bolts/wires/fuel/cord/crank/switches/power actions, with a third-person generator camera. |
| Advanced Toolbox workbench | Chapter2Hospital.bindWorkbench; Chapter2Repair.openBench and Craft handler; Chapter2RepairUI | Consumes Hammer, Screwdriver, Wrench and Toolbox Case to produce the Advanced Toolbox needed by big generators. |
| Carry-cable connections | SS.Chapter2CarryCable; Chapter2Hospital.connectCable/plugCable; SPS.Chapter2CableClient | Consumes cable coils, carries/drops/picks up a physical cable end and connects each repaired small generator to a big one. |
| Doors, generator-room safe repair and stairs | Chapter2Hospital.bindDoor/onOpen/onClose; Chapter2HospitalUtil.SwingDoor; SSS.Chapter2PharmacyGate | Enforces key/power locks, double-leaf door motion, generator-room repair safety and Pharmacy gating. |
| Medicine, forced hunt and Silas receipt | Chapter2Hospital.bindMedicine/huntTick/exit loop; SS.Chapter2CuratorTrust; SS.Chapter2Threat | Keeps one medicine vial/token, starts carrier-focused alarm hunts, handles lost/dropped vials and persists the carrier's escape receipt. |
| Cage capture and escape geometry | Workspace.Chapter2.Interior.Cage.CageTrap; SS.Chapter2Entrance; exterior BlackwoodRollupController; Chapter2Hospital exit volumes | Drops/resets the trap, captures the Stalker, opens escape geometry and validates each player's exit. |
| Inventory, item use and view models | RS.Chapter2Items; SSS.Chapter2Items; SS.Chapter2{Game,Drops}; SSS.A7_ItemReplication; SPS.Chapter2{ItemsClient,Hotbar}; SPS.A7_ItemPoses | Owns supplies/gear, server-validated use/reload/Loudspeaker actions and item rendering/transfers. |
| Loot allocation and startup guard | Chapter2Hospital.shuffleLoot/spawnSupplies; SSS.A7_ItemSpawnCheck; SS.A7_ItemSpawnGuard; SPS.A7_ItemSpawnStatus | Allocates reachable, mostly floor-appropriate supplies and validates initial progression items. |
| Medkits, bandages and revives | SSS.Chapter2{Medkits,Medic,Survival}; SS.Chapter2Threat; SPS.Chapter2SurvivalClient | Provides consumable Medkit healing/revive, Field Medic teammate bandaging and downed self/teammate revive. |
| Hiding spots and breath/heartbeat | SSS.Chapter2_HideSpots; Chapter2Survival; SS.Chapter2{BedRules,Heartbeat}; SPS.Chapter2{HeartbeatClient,HidePose,SurvivalClient} | Registers upright in-room beds/cabinets, lays bodies prone and manages breath, hiding pressure and heartbeat failures. |
| Stalker AI, rig and scares | SSS.Chapter2Stalker; SS.Chapter2{Threat,ScareDirector,VictimVoice}; RS.Chapter2{HorrorConfig,ScareView,Fx}; SS.Chapter2_StalkerModels.Stalker_Ch2.StalkerAnimations | Runs the hospital-adapted blind hunting brain, physics alignment movement, animation, doors, pulse, medicine targeting and loudspeaker stun; old procedural motion is disabled. |
| Movement and traversal | SSS.Chapter2{Movement,Traversal,NoJump,PlayerGroup}; SPS.Chapter2{HUD,NoJump,TouchLayout,CrouchPose} | Owns speed/stamina/sanity checks, contextual stair drop/jump, crouch intent and player/no-climb collision groups. |
| Hazards, candle weather and power ambience | SSS.Chapter2{HospitalHazards,Fire,CandleDurability,Weather,Lightning,FloorStains}; RS.Chapter2{Weather,LightningProfile}; SPS.Chapter2{Rain,Ambience,HospitalUI,HospitalMist,Lightning,ExtraSounds} | Handles rain/shelter/relighting, wet slips/mud/glass noise, tube hum, stains, mist and alarm/emergency-light presentation. |
| Perks, supplies and cosmetic skins | SS.Chapter2Perks; SSS.Chapter2PerksServer; RS.PerkData; RS.A7{Supplies,CandleSkins}; SPS.Chapter2{PerksClient,PerkConsequences}; SPS.A7_PerkBadges | Loads/validates saved loadouts and applies perk effects/gear/skins; several copied effects need hospital integration fixes. |
| Run rewards, progress and boards | SS.Chapter2{RunStats,RewardRules,RunRewards,Boards}; SSS.Chapter2StatsTracker; SSS.A7_{Quests,AwardChapterBadge}; RS.A7{Levels,Chapters} | Awards server ledger contributions/coin-XP receipts, chapter/Hard clears and fastest-escape ordered records. |
| Run flags and analytics | SS.A7{RunFlags,Analytics}; SSS.Chapter2Telemetry; SPS.Chapter2FlagWarning | Records suspicious runs and chapter funnel/custom events; flagged runs are not yet wired to the lobby review queue. |
| Escape/results/return | SS.Chapter2Game; SPS.Chapter2{EscapedScreen,EndScreen}; SSS.Chapter2ReturnLobby; SPS.A7_TeleportScreen | Shows individual escape/results, saves a roster and returns the group/spectators after persistence. |
| Audio, dread and visual feedback | SPS.Chapter2{PlayerSounds,AmbientSounds,Music,ChaseDread,StalkerPulse,HorrorClient}; SPS.A7ScreenFX; SPS.A7_JumpscareLock; RS.A7{CameraLock,ScreenFXConfig}; GrandClockClient | Renders local soundscape, last-stand music, camera/scare feedback and damage overlays. |
| Avatar and menu/input policy | SPS.Chapter2{PlayerAnims,IntroAccessoryVisibility,HospitalCharacters,MouseUnlock}; SPS.A7_{NoBackpack,DotCrosshair,CutsceneGhosting}; SPS.A7DownedAnimations; SSS.A7_CutsceneCollision; RbxCharacterSounds | Coordinates player poses/tags/blood trails, visibility, stock-system replacement and spectator/menu cursor behavior. |
| Native chat and admin controls | SSS.A7_NativeChatRange; SPS.A7_ChatAppearance; RS.A7Chat{Config,Bubbles}; SSS.Chapter2Admin; SPS.Chapter2AdminPanel | Uses filtered Roblox chat with proximity styling and checked administrative end-run controls. |
| Authored prop controllers | Workspace.Chapter2.Interior.BrokenElevator.ElectricalFailure; exterior BlackwoodRollupController | Animates electrical/elevator prop effects and the rear-yard shutter. |
| Sandbox and on-demand build libraries | SS.A7StudioSandbox; Chapter2_{BuildTools,PlaceImports,TextureIds}; Chapter2FrontDoor; A7_SwapRemakes; A7_NewAnimations.AnimBuilder | Contains isolated test-store forwarding and legacy/on-demand authoring/import/animation helpers; these are distinct from automatic run systems. |

### Shared contracts checked

- Shared wallet/progress store: A7Profile_v4; profile keys p_<UserId>. Quests/cleared state, run receipts, XP and loadouts are shared across places. Additional stores hold releases, seen flags, Silas medicine, run flags/reviews and ordered times.
- Chapter lifecycle: A7_State, A7_Downed, A7_Escaped, chapter Run.StartTime/Finalizing/Ended; intro readiness and per-place movement ownership.
- Chapter 2 progression: PowerOn, GeneratorRoomOpened, StalkerCaptured, ForcedHunt/ForcedHuntTarget, AlarmActive, medicine token and the saved Silas receipt.
- Item authority: server-owned Tools and item definitions; server checks prices/ownership, tool ownership, action eligibility, repair tokens/range/timing, and most pickup/door interactions.
- Existing protections that should be retained: failed-profile-load save suppression in the lobby, atomic run-reward receipts, bounded contribution/revive awards, server movement/stamina, strict admin IDs, native filtered chat, validated repair sessions, and server-side medicine receipt generation.
- False positives avoided: runtime-created remotes are not automatically missing; disabled Chapter2StalkerMotion is not actively fighting the new animations; StudioShowAll is correctly IsStudio-gated; STALKER_ENABLED is true. Stable internal Camcorder/CuratorTrust save/model IDs are not player-facing lore mistakes.

## (B) Problems found

Severity reflects effect and reach, not whether the problem happened in the retained console. “Confirmed in source” means the code/dataflow mismatch was traced; it does not mean it was reproduced in a playtest.

### Critical

#### C01 — Accepted review grants can pay repeatedly

**Place / path / lines:**

- Lobby / ServerStorage.A7RunReviewStore:157–168
- Chapter 1 / ServerStorage.A7RunReviewStore:157–168 (same helper; lobby is the consumer)
- Lobby / ServerScriptService.A7_RunReviews:60–89

**What is wrong:** `takeGrant()` returns nil from the UpdateAsync transform with the comment 'removes the key'. A nil transform result cancels an UpdateAsync write; it does not delete the stored record. The function nevertheless returns `taken`, and applyGrant adds its coins again.

**Why it matters:** A player with an approved grant can receive the same currency on later joins; concurrent lobby joins can also take the same grant. This is an economy integrity defect without needing a client-supplied coin amount.

**Concrete fix:** Consume to a persisted empty/sentinel record using an atomic transform that resets its local result on each callback, then pay through an idempotent profile receipt. FIXES.json includes the immediate sentinel correction; the durable receipt redesign in H10 remains necessary.

**Evidence level:** Confirmed in source.

#### C02 — Missing Metal palette entry breaks Chapter 2 required loot

**Place / path / lines:**

- Chapter 2 / ServerStorage.Chapter2Game:80–88,122–124,178–184,386–401
- Chapter 2 / ServerScriptService.Chapter2Hospital:807–817,840–844
- Chapter 1 / ServerStorage.Chapter1Game:63–71,92–96,152–156 (latent fallback)

**What is wrong:** The fallback Toolbox Case includes a `Metal` part, but MAT has no Metal key. `p.Material, p.Color = MAT[s[1]][1], MAT[s[1]][2]` indexes nil. Inspecting Chapter2_ImportedSources found no Item_ToolboxCase; Chapter2.Imported is empty and a named search found no matching model.

**Why it matters:** spawnSupplies calls visual through spawnPickup. The required crafting ingredient errors, the initialization sequence stops before A7_LootSpawnComplete is set, and the Advanced Toolbox/power route cannot be completed. Loudspeaker/Wrench/Advanced Toolbox fallbacks have the same latent palette issue if their imports are absent.

**Concrete fix:** Add a Metal palette entry in both Game modules, for example `Metal = {Enum.Material.Metal, rgb(110,110,114)}`. Keep a model-validation pass before enabling the run; do not depend on the startup recovery module to fix an exception in model creation.

**Evidence level:** Confirmed in source.

### High

#### H01 — Infinite respawns enabled in production by default

**Place / path / lines:**

- Chapter 2 / ServerScriptService.Chapter2Respawns:58–71

**What is wrong:** TestingInfiniteRespawns defaults to true when the attribute is absent; `infinite()` has no IsStudio check. The inspected script had no TestingInfiniteRespawns attribute, so its default branch will execute.

**Why it matters:** Every difficulty, including Nightmare, gets a displayed count of 99 and never spends a life. Difficulty rewards and intended horror tension become inconsistent.

**Concrete fix:** Gate the test behavior with `RunService:IsStudio()` inside infinite(), and default the attribute to false if test respawns are no longer desired. FIXES.json uses the guard so an existing true attribute cannot enable it in live servers.

**Evidence level:** Confirmed in source.

#### H02 — Disconnects can remove indispensable team items

**Place / path / lines:**

- Chapter 1 / ServerScriptService.Chapter1Items:236–254 (death setup); ServerStorage.Chapter1Drops:143–163
- Chapter 2 / ServerScriptService.Chapter2Items:24–42; ServerStorage.Chapter2Drops:148–168
- Both / ServerStorage.A7_ItemSpawnGuard:1,18–20,111–116,172–193

**What is wrong:** Items drop on Humanoid.Died, but neither chapter drops carried tools on PlayerRemoving. The spawn guard is startup-only and deliberately never recreates collected tickets.

**Why it matters:** A disconnect/quit with a key, fuse, generator tool, Toolbox Case, Advanced Toolbox or unconnected Cables can make the remaining team's run unwinnable. The medicine has special recovery, but the other critical items do not.

**Concrete fix:** Before clearing player caches, run the existing idempotent dropAll on the departing character while its Backpack and last safe position are available. Add a server-owned critical-item ledger for missing-character/failed-drop recovery; test leaving while holding each progression item. The simple normal-character drop hook is in FIXES.json.

**Evidence level:** Confirmed in source.

#### H03 — Chapter 1 dead players can rejoin alive for free

**Place / path / lines:**

- Chapter 1 / ServerScriptService.Chapter1Respawns:60–62,125–145,150–153
- Chapter 2 / ServerScriptService.Chapter2Respawns:56–57,163–178 (existing comparison)

**What is wrong:** Chapter 1 retains respawnsLeftByUser but not the state of a player who leaves Dead or Out. onPlayer always calls spawnCharacter, which sets Alive without decrementing the remaining count.

**Why it matters:** A party member can bypass the respawn cost and even return alive with zero remaining lives, as long as another player keeps the run server alive. Chapter 2 already has leftDead handling.

**Concrete fix:** Track the departed state by UserId. Rejoining Dead/Out with zero lives must spectate; otherwise spend one life before spawning, as Chapter 2 does. Preserve escaped/finalized state too; do not reset a participant simply because the Player instance changed.

**Evidence level:** Confirmed in source.

#### H04 — Chapter 2 lacks the lobby/private-run admission gate

**Place / path / lines:**

- Chapter 2 / ServerScriptService.Chapter2Respawns:40–51; ServerScriptService.Chapter2Intro:175–218
- Chapter 2 / live script inventory: no A7_PrivateRunGate; script_search found none
- Chapter 1 / ServerScriptService.A7_PrivateRunGate:44–66 (comparison)

**What is wrong:** Chapter 2 defaults new joins into a normal run and never requires a reserved server, lobby source, or server-owned party membership. SourcePlaceId appears only in perk selection, not admission.

**Why it matters:** The scripted chapter-release/progression/party restrictions only exist in the lobby. Direct chapter joins can bypass them if the experience's external access configuration permits such joins; public joins may also mix unrelated parties.

**Concrete fix:** Use a shared server admission module for both chapters: verify reserved-run identity and a short-lived server-issued party/run ticket before spawning or recording rewards. Check Creator Dashboard place-access settings separately; they were outside this read-only Studio audit.

**Evidence level:** Confirmed missing code; external place-access settings not verified.

#### H05 — Stalker key-door opening can bypass gates and strand cable progression

**Place / path / lines:**

- Chapter 2 / ServerScriptService.Chapter2Stalker:344–382
- Chapter 2 / ServerScriptService.Chapter2Hospital:452–454,538–558
- Chapter 2 / Workspace.Chapter2.Interior.Doors.RoomDoors.Door_GENA_Leaf1 (RequiredKey=Generator Room Key; child C2_DoorPassThrough.PassThrough=true)

**What is wrong:** The Stalker breaks any tagged locked door except PermanentlyLocked/RepairLocked, setting Locked=false. Only the player's locked-door branch sets GeneratorRoomOpened. If the Stalker opens that door first, later player interaction skips that branch and cable attachment keeps rejecting the party. The same generic path can open powered stairwell doors before power.

**Why it matters:** A normal AI path can make the logical generator-room gate stay closed after its physical door is open. It can also undermine the Pharmacy/power/key sequence.

**Concrete fix:** Centralize door transitions. Progression-key and power gates must remain navigation blockers until legitimately unlocked; ordinary room locks may be broken. If design permits breaking a generator-room gate, the same central transition must publish its progression state. Do not merely set every unlock flag whenever AI opens any door.

**Evidence level:** Confirmed in source.

#### H06 — Lobby profile writes are stale snapshots without session ownership

**Place / path / lines:**

- Lobby / ServerScriptService.A7_Economy:90–124,127–146,335–453,576,609–613

**What is wrong:** Every server loads its own complete profile, then saves that table through merge(old,data). Ownership is unioned but coins and most XP/current selections come from the stale in-memory table. There is no session lock/versioned operation ledger.

**Why it matters:** Two overlapping lobby sessions or rapid reconnects can lose spending or award free ownership: two sessions load 1000; one spends 250, the other 300; the later write can retain both purchases but leave 700 rather than 450. UpdateAsync alone does not make a stale full-profile replacement safe.

**Concrete fix:** Use one session owner per player and immutable idempotent transaction IDs for purchases, quest claims, login rewards and review grants. Compute currency deltas against authoritative old data inside UpdateAsync, or route all profile changes through a session-locked profile service. Serialize saves within a session.

**Evidence level:** Confirmed in source.

#### H07 — Shutdown returns before profile saves finish

**Place / path / lines:**

- Lobby / ServerScriptService.A7_Economy:137–146,604–608

**What is wrong:** BindToClose starts save threads and waits a fixed 5 seconds live (1 second Studio), without checking completion. save can make three network calls plus backoff and can exceed that time.

**Why it matters:** The shutdown callback can finish while currency, purchases, claims or loadout changes are still unsaved. This is especially likely during throttling/outages.

**Concrete fix:** Wait for a tracked pending-save count, with a deadline inside Roblox's shutdown window, instead of a fixed sleep. Add failure visibility and durable transaction retry. FIXES.json includes a 25-second bounded join of the existing save tasks.

**Evidence level:** Confirmed in source.

#### H08 — Chapter 2 intro failsafe leaves inconsistent respawn/start state

**Place / path / lines:**

- Chapter 2 / ServerScriptService.Chapter2Intro:120–130,229–246
- Chapter 2 / ServerScriptService.Chapter2PlayerSetup:35–38

**What is wrong:** The normal Done path sets C2_IntroSeen and starts Chapter2Run.StartTime, but failsafe does neither. It marks finished and enables gameplay, then future PlayerSetup character setup anchors the character and sets gameplay readiness false because C2_IntroSeen is still nil. A later Done is ignored because finished is already true.

**Why it matters:** A slow/erroring intro can leave a solo run without a start time and leave a respawn stuck in cutscene state. Other players' successful Done may mask the timer problem.

**Concrete fix:** Make normal completion and failsafe call one server completion function that sets C2_IntroSeen, A7_InCutscene, A7_GameplayReady and a once-only StartTime, then consistently places/unanchors the current character. The missing two fields are safe additions in FIXES.json.

**Evidence level:** Confirmed in source.

#### H09 — Chapter 2 Stalker rig change broke multiple dependent systems

**Place / path / lines:**

- Chapter 2 / ServerStorage.Chapter2Perks:277–294
- Chapter 2 / ServerScriptService.Chapter2StatsTracker:10–17
- Chapter 2 / ServerStorage.Chapter2Heartbeat:10–16,70–85
- Chapter 2 / StarterPlayer.StarterPlayerScripts.Chapter2SurvivalClient:403–408
- Chapter 2 / ServerScriptService.Chapter2Stalker:77–85

**What is wrong:** These readers still require HumanoidRootPart; Survivor's Instinct additionally requires a Humanoid with Health>0. The inspected Stalker_Ch2 template has RootPart and AnimationController, with RootPart as PrimaryPart and no Humanoid.

**Why it matters:** Survivor's Instinct cannot activate, chase duration/reward tracking never counts the near check, heartbeat never speeds up with proximity or emits the broken-heart noise in range, and the survival client's distance remains infinity.

**Concrete fix:** Use one shared Stalker root/presence interface: PrimaryPart or RootPart, plus present/captured state. Remove Humanoid health as the existence test for this AnimationController rig. FIXES.json includes the local root corrections and a guarded perk tick rewrite.

**Evidence level:** Confirmed in source.

#### H10 — Review decisions and payouts are not durable transactions

**Place / path / lines:**

- Lobby / ServerScriptService.A7_RunReviews:60–89,103–127
- Lobby / ServerStorage.A7RunReviewStore:117–128,144–168
- Lobby / ServerScriptService.A7_Economy:477–541

**What is wrong:** A review is removed before recording its grant/time/history, and most downstream success values are ignored. applyGrant considers AdminAPI.addCoins success to mean coins are safe, but that API only changes memory and spawns save; it does not wait for a successful commit.

**Why it matters:** A datastore failure or server crash between these steps can permanently lose the review or payout. Correcting C01's consumption bug exposes the intended take-before-pay crash window; it does not solve it.

**Concrete fix:** Keep a review status/decision ID in durable storage, write an idempotent reward receipt to the profile, and acknowledge the grant only after that receipt exists. Retry history/board publication from the durable decision. Report failure instead of claiming acceptance unconditionally.

**Evidence level:** Confirmed in source.

#### H11 — Chapter 1 automatic startup retry is rejected by its own admission gate

**Place / path / lines:**

- Chapter 1 / ServerStorage.A7_ItemSpawnGuard:143–166
- Chapter 1 / ServerScriptService.A7_PrivateRunGate:49–56

**What is wrong:** SpawnGuard retries by teleporting the party from Chapter 1 to a fresh Chapter 1 reserved server. The destination gate only accepts SourcePlaceId equal to the lobby.

**Why it matters:** The recovery path for a missing progression item sends the team into a run that immediately redirects/kicks them back to the lobby.

**Concrete fix:** Issue a server-owned retry ticket bound to the original run/party, and admit that specific same-chapter retry. Keep the normal lobby-source requirement for other joins. Updating the lobby's rejoin record to the new reserved server should be part of the same transition.

**Evidence level:** Confirmed in source.

#### H12 — Chapter 2 can indefinitely trap users behind failed persistence

**Place / path / lines:**

- Chapter 2 / ServerScriptService.Chapter2ReturnLobby:27–36
- Chapter 2 / ServerStorage.Chapter2Game:590–613
- Chapter 2 / ServerScriptService.Chapter2Hospital:969–993

**What is wrong:** Spectator return loops until reward status Saved with no deadline; end-of-run travel also requires Saved. Medicine completion requires saved=true before endRun. A prolonged datastore outage can hold an escaped carrier/team or a spectator indefinitely.

**Why it matters:** A network/service failure becomes an unbounded gameplay lock. Chapter 1 has a bounded fallback for some return paths; Chapter 2 does not.

**Concrete fix:** Persist an outbox/reward intent and let lobby reconcile it. Offer a clearly labelled bounded return/retry action after a timeout while retaining the debt. Apply the same rule to medicine receipts and run rewards; do not silently discard earned rewards to solve the lock.

**Evidence level:** Confirmed in source.

#### H13 — Chapter loaders can wait forever before the intro starts

**Place / path / lines:**

- Chapter 1 / ReplicatedFirst.Chapter1Loading:33–53,68–104,109–117,159–162
- Chapter 2 / ReplicatedFirst.Chapter2Loading:33–53,114–121,164–167
- Both / ReplicatedFirst.ChapterNIntroCamera: final readiness loop

**What is wrong:** Chapter 1 retries failed exterior assets indefinitely: the pending loop has no attempt/deadline limit even for permanent permission/not-found failures. Chapter 2 bounds the asset retry to two attempts, but both loaders still have unbounded geometry/manifest/required-instance waits and background errors leave assetsReady=false.

**Why it matters:** A single permanently unavailable Chapter 1 exterior asset can prevent the intro forever. Missing/renamed geometry or interrupted streaming can strand either chapter behind its loading cover. Server intro failsafes are scheduled only after Ready/start and cannot rescue a client that never sends Ready.

**Concrete fix:** Bound each readiness stage, log the exact missing dependency, and provide retry/return-to-lobby controls. Keep player movement locked until essential collision geometry exists rather than blindly skipping load safety.

**Evidence level:** Confirmed in source.

### Medium

#### M01 — Admin removals and chapter locks are merged back into the save

**Place / path / lines:**

- Lobby / ServerScriptService.A7_Economy:105–123,494–529

**What is wrong:** merge unions old.items/titles/perks/cleared/candleSkins and restores old quests missing from new. removeItem/removeTitle/removePerk/resetPerks and lockChapter delete only from the in-memory new table.

**Why it matters:** Commands appear to work briefly but old ownership/progress is restored during save; a later publish or rejoin resurrects it.

**Concrete fix:** Represent revocations/resets explicitly with versioned tombstones, or apply these admin operations atomically to authoritative data under the same session lock. Keep concurrent chapter receipt preservation without unioning intentionally removed records.

**Evidence level:** Confirmed in source.

#### M02 — Approved reviews restore coins/time but not chapter progress or XP

**Place / path / lines:**

- Lobby / ServerScriptService.A7_RunReviews:64–85,115–119
- Lobby / ReplicatedStorage.A7Chapters:4–5
- Chapter 1 / ServerStorage.Chapter1RunRewards:24–31

**What is wrong:** Accepting a review writes a board time and coin/badge grant only. Badge awards are disabled by A7Chapters.BadgesEnabled=false; there is no chapter-completion quest, Hard-clear, XP or objective receipt restoration.

**Why it matters:** A wrongly flagged legitimate escape can remain locked out of the next chapter/Nightmare even after an admin approves it. The Overview's lost XP also remains lost.

**Concrete fix:** Store the original server reward/progress payload with the review and apply a single reviewed-run receipt covering coins, XP, completion and Hard-clear. Respect the same idempotency as a normal run.

**Evidence level:** Confirmed in source.

#### M03 — Chapter 2 flags never enter the review workflow

**Place / path / lines:**

- Chapter 2 / ServerStorage.Chapter2Game:501–510
- Chapter 2 / ServerStorage.A7RunFlags:32–49
- Lobby / ServerScriptService.A7_RunReviews:14,36–43

**What is wrong:** Chapter 2 only writes a warning record to A7_RunFlags_v3. Lobby reviews read A7_RunReviews_v3. No live Chapter 2 script pushes the detailed pending review record used by the lobby.

**Why it matters:** Chapter 2's 'too fast' and speed-strike false positives withhold rewards without appearing in the admin accept/decline system.

**Concrete fix:** Use the shared review queue for both chapters, include chapter number and individual escape time, and have acceptance route to that chapter's board/progress/reward payload.

**Evidence level:** Confirmed in source.

#### M04 — Sixth Sense has no Chapter 2 route caller or valid room map

**Place / path / lines:**

- Chapter 2 / ServerStorage.Chapter2Perks:156–183
- Chapter 2 / ServerScriptService.Chapter2Stalker:291–326
- Chapter 2 / ReplicatedStorage.PerkData.Catalog:21–22

**What is wrong:** senseRoute is defined but never called in Chapter 2. roomAt also expects Interior.Rooms containing Floor/Ceiling children; inspecting Interior confirmed that folder does not exist in the hospital layout.

**Why it matters:** A purchasable perk advertises room-entry warnings but cannot emit them in Chapter 2.

**Concrete fix:** Bind the hospital's actual room volumes to a shared room resolver, and call senseRoute when a route is assigned/advanced. Rebuild the room cache if map data arrives later. Until wired, do not advertise the effect for Chapter 2.

**Evidence level:** Confirmed in source.

#### M05 — Hospital darkness-dependent mechanics never see darkness

**Place / path / lines:**

- Chapter 2 / ServerScriptService.Chapter2PlayerSetup:9
- Chapter 2 / ServerScriptService.Chapter2Hospital:91–109
- Chapter 2 / ServerStorage.Chapter2Perks:27–31,287
- Chapter 2 / ServerScriptService.Chapter2Stalker:736

**What is wrong:** Dark is only set to false. PowerOn and AlarmActive turn hospital lights off, but no live script derives Dark from them.

**Why it matters:** Scavenger's advertised blackout speed/damage tradeoff never applies; dark-specific Stalker return pacing also never applies.

**Concrete fix:** Publish Dark from the same syncPower function that owns the normal lights, using `PowerOn ~= true or AlarmActive == true` (or an explicitly specified room/light threshold). A simple global-power implementation is in FIXES.json.

**Evidence level:** Confirmed in source.

#### M06 — Medkit self-heal bypasses Field Medic's restriction

**Place / path / lines:**

- Chapter 2 / ServerScriptService.Chapter2Medkits:14–18,41–43,55–59
- Chapter 2 / ReplicatedStorage.PerkData.Catalog:15–16

**What is wrong:** The self Medkit remote invokes use(p,p,tool), which validates eligibility but never calls Perks.canSelfHeal. It can fully heal/revive a Field Medic despite the server rejecting their bandage self-revive.

**Why it matters:** The loadout's main tradeoff is inconsistent and bypassable through a second healing system.

**Concrete fix:** Apply Perks.canSelfHeal when by==target before consuming/extending bleed time, and repeat it when completing the use. Keep teammate Medkit policy explicit. FIXES.json includes the missing start guard.

**Evidence level:** Confirmed in source.

#### M07 — Startup spawn guard contradicts the hospital loot budget

**Place / path / lines:**

- Chapter 2 / ServerStorage.A7_ItemSpawnGuard:130–139
- Chapter 2 / ServerScriptService.Chapter2Hospital:719–728
- Chapter 2 / ReplicatedStorage.Chapter2HospitalConfig:30–34

**What is wrong:** Hospital spawns RequiredGenerators+1 Gas Cans and RequiredGenerators cable coils. The guard seeds TotalGenerators*2 Gas Cans and RequiredGenerators+1 cables, then repairs the 'missing' extras.

**Why it matters:** The recovery system reintroduces large supply surpluses after intentional loot tuning: solo expects 3 cans but the guard demands 6; six players expect 5 but the guard demands 14.

**Concrete fix:** Use one shared required-supply budget for allocation and validation. The current design's numbers are RequiredGenerators(count)+1 cans and RequiredGenerators(count) cables; FIXES.json aligns the guard.

**Evidence level:** Confirmed in source.

#### M08 — Accessibility hooks and settings are not usable across chapters

**Place / path / lines:**

- Lobby / ReplicatedStorage.A7UI.Settings:1–23,147–170
- Chapter 1 / StarterPlayer.StarterPlayerScripts.A7ScreenFX:83–84; Chapter1Lightning:64; Chapter1FatalJumpscare:191
- Chapter 2 / StarterPlayer.StarterPlayerScripts.A7ScreenFX:83–84; Chapter2Lightning:93

**What is wrong:** Only the lobby has the Settings module, and it explicitly applies per session/lobby objects. No current source sets A7_ReducedMotion, A7_ReduceFlashes or A7_ScreenFXEnabled, despite chapters reading them. No saved/teleported settings flow was found.

**Why it matters:** Players cannot control those effects in the audited code, and lobby music/SFX/graphics choices do not survive the chapter teleport. Mobile quality starts and chapter-specific effects also lack the shared policy.

**Concrete fix:** Create a shared settings schema/service/UI in every place with saved preferences, reduced camera motion, reduced flashes, subtitle/text size and input options. Apply it to all effect producers, not only the shared damage overlay.

**Evidence level:** Confirmed in source.

#### M09 — Two independent crouch authorities can disagree

**Place / path / lines:**

- Chapter 1 / ServerScriptService.Chapter1PerksServer:7–9; Chapter1Traversal:10–13; Chapter1Movement:160–165
- Chapter 2 / ServerScriptService.Chapter2PerksServer:9–13; Chapter2Traversal:12–17; Chapter2Movement:48–55
- Chapter 2 / ServerScriptService.Chapter2Survival:369; Chapter2Stalker:211–218

**What is wrong:** Clients independently send Crouch to PerkData.Input and CrouchPose to the chapter net. Chapter 1 uses A7_ServerCrouch for speed/senses but a separate attribute for visible pose. Chapter 2 uses A7_CrouchPose for speed and A7_ServerCrouch for senses, so its two authoritative gameplay states can disagree.

**Why it matters:** A client can request stealth crouch while reporting a standing pose; delayed/lost intent or spam can also desynchronize honest players' noise, speed and pose.

**Concrete fix:** Have one rate-limited server movement state resolve standing/crouching/sprinting and publish both visual and sensory state from that result. Remove the duplicate client pathway; never let a separate cosmetic remote drive stealth.

**Evidence level:** Confirmed in source.

#### M10 — Dropping a Loudspeaker resets its cooldown

**Place / path / lines:**

- Both chapters / ServerStorage.ChapterN{Drops,Game}: transfer/spawnPickup tool reconstruction
- Chapter 1 / ServerScriptService.Chapter1Items:416–424; ServerStorage.Chapter1Drops:95–108; Chapter1Game:355–434
- Chapter 2 / ServerScriptService.Chapter2Items:190–201; ServerStorage.Chapter2Drops:96–112; Chapter2Game:454–465

**What is wrong:** BlastReadyAt belongs to the Tool instance. Dropping rebuilds a pickup and then a new Tool with Charge preserved but no BlastReadyAt.

**Why it matters:** Drop/pickup or player handoff can bypass the 12-second stun cooldown. Battery cost still limits uses, so this is not unlimited free charge.

**Concrete fix:** Preserve cooldown and other item-instance state through the transfer schema, with a stable server item ID. Decide whether cooldown belongs to the speaker, the player or both, and enforce it in one location.

**Evidence level:** Confirmed in source.

#### M11 — Cage winch bypasses the hospital's normal interaction validation

**Place / path / lines:**

- Chapter 2 / Workspace.Chapter2.Interior.Cage.CageTrap:88–99,131–135,178–181
- Chapter 2 / ServerStorage.Chapter2HospitalUtil:58–80 (validated prompt helper)

**What is wrong:** The winch uses a separate raw Triggered handler with no Game.canAct/alive/ended check, explicit range/occlusion validation or server-timed hold verification. It does not use U.Prompt.

**Why it matters:** Dead/downed/spectator or stale interaction requests can operate a progression-critical mechanism. The normal UI hiding prompts is not server authorization. Engine prompt distance checks do not replace liveness/state/hold validation.

**Concrete fix:** Route it through the same validated prompt service (including state transitions/drop/reset busy lock), and require an active, living participant, power, range and a completed server-timed hold.

**Evidence level:** Confirmed in source.

#### M13 — Rejoin checks a party member's place, not the reserved run

**Place / path / lines:**

- Lobby / ServerScriptService.A7_Rejoin:21–28,36–45,55–68
- Lobby / ServerStorage.A7RejoinStore:3–4,8–22

**What is wrong:** partyStillThere accepts any other party member found in the same placeId. It discards the returned job/server identity and the record lives for two hours; no chapter-side run-end heartbeat/clear was found.

**Why it matters:** A friend playing a different Chapter 1/2 server can make an old rejoin offer appear valid, sending the user back to an empty/stale run. Solo disconnects never get an offer because there is no other member to find.

**Concrete fix:** Maintain a short-lived run heartbeat keyed by run ID/reserved-server identity with ended/participant state; validate that specific run. Clear/expire records on finalization and migration, not merely when another member is absent.

**Evidence level:** Confirmed in source.

#### M14 — Chapter 2 leaderboard records the last exit time and current roster size

**Place / path / lines:**

- Chapter 2 / ServerStorage.Chapter2Game:496,516–517,540–545
- Chapter 2 / ServerStorage.Chapter2Boards:7–16
- Chapter 2 / ServerScriptService.Chapter2Hospital:983–993

**What is wrong:** markEscape saves each player's A7_EscapeDuration, but endRun records the final team's dur for everyone and uses #Players:GetPlayers() to choose Solo/Team.

**Why it matters:** An early escape is credited with a later teammate's time, and a team run with disconnects may be posted on the Solo board.

**Concrete fix:** Use the player's saved escape duration and the locked InitialPartySize for board mode. Freeze these values before spawning the async datastore task. FIXES.json corrects the call.

**Evidence level:** Confirmed in source.

#### M15 — Shop and several control remotes lack a general rate budget

**Place / path / lines:**

- Lobby / ServerScriptService.A7_Economy:335–453
- Lobby / ServerScriptService.A7_PartyPads:310–354
- Chapter 1 / ServerScriptService.Chapter1PerksServer:7–9; Chapter1Traversal:10–13
- Lobby / ServerScriptService.A7_ReleaseServer:510–522

**What is wrong:** Ownership/price checks are generally server-side, but the shop has no per-player limiter. Repeated equip calls still rebuild/publish attributes and JSON; equipSkin additionally starts saves on every request. Several older intent remotes also have no rate limit.

**Why it matters:** A client can produce excess replication/CPU/datastore traffic without spoofing a price. This is a resource-exhaustion risk, not evidence that ordinary shop buys accept arbitrary currency amounts.

**Concrete fix:** Add bounded per-action token buckets, ignore already-equipped selections, coalesce saves and clean buckets on leave. Keep high-frequency aim/view traffic in separate budgets. Chapter 1 should share the newer Chapter 2 limiter pattern.

**Evidence level:** Confirmed in source.

#### M16 — Lobby graphics caches retain streamed-out instances

**Place / path / lines:**

- Lobby / ReplicatedStorage.A7UI.Settings:38–49,72–91,107–108,131–133

**What is wrong:** original, emitters, beams and lights keep strong instance references. DescendantAdded appends, but there is no corresponding removal/deduplication for those collections. Only the decor culling list removes an unparented item, and it leaves original references intact.

**Why it matters:** Long lobby sessions with streaming or wing release/reversal can retain objects and expand future graphics-setting passes. No runtime memory growth was measured in this read-only audit.

**Concrete fix:** Use weak-key lookup records or explicit DescendantRemoving/Destroying cleanup and deduplicated indices. Restore local overrides before objects stream out; test repeated wing staging/streaming cycles.

**Evidence level:** Confirmed in source.

#### M17 — Carried cables have a high server physics ceiling

**Place / path / lines:**

- Chapter 2 / ServerStorage.Chapter2CarryCable:9–15,41–51,64–82,120–129

**What is wrong:** Each required cable can grow to 110 unanchored collision-enabled parts linked by BallSocketConstraints, all explicitly server-owned. Connected cables leave the full chain simulating; up to four real generators means roughly 440 links plus end constraints.

**Why it matters:** This is a credible CPU/network/contact hotspot in a co-op hospital, especially if players walk over piled cables. It is a design/performance risk, not a measured bottleneck.

**Concrete fix:** Use a low-segment physical end plus visual rope/spline, disable player collision for decorative links, and freeze/replace the chain after connecting. Profile six-player worst-case tangles before choosing a budget.

**Evidence level:** Confirmed in source.

#### M18 — Hiding-spot usability repeatedly rescans model descendants

**Place / path / lines:**

- Chapter 2 / ServerScriptService.Chapter2Survival:289–295
- Chapter 2 / ServerStorage.Chapter2BedRules:5–18

**What is wrong:** The 0.1-second survival loop calls BedRules.IsUsable for every registered bed/cabinet. Every call searches every descendant to choose the base part and repeats tag/ancestry tests.

**Why it matters:** The cost scales with bed count/model complexity even when no player is hiding. This is avoidable server work on top of AI/pathfinding and physical cables.

**Concrete fix:** Cache each model's base part and static eligibility at registration. Re-evaluate orientation/flags only on meaningful changes, or use a slower validation cadence; retain an immediate check when entering a spot.

**Evidence level:** Confirmed in source.

#### M19 — Recovery-point polling clones item models and creates overlap probes

**Place / path / lines:**

- Both chapters / ServerStorage.ChapterNDrops: safePosition and final 1-second loop
- Chapter 1 / ServerStorage.Chapter1Drops:51–80,165–172
- Chapter 2 / ServerStorage.Chapter2Drops:52–81,170–177

**What is wrong:** Every player's 1-second recovery check calls Game.visual to clone/build a full item just to obtain bounds, then can create/destroy multiple probe Parts while doing raycasts/overlap queries.

**Why it matters:** This allocation/physics broadphase work happens even when nobody is dropping anything. It can compound server spikes and unnecessary instance churn.

**Concrete fix:** Cache collision bounds per item/skin once. Update last-safe ground using a cheap ray/volume test; reserve full drop-clearance probes for an actual drop/death, and reuse a pooled query part if exact geometry is needed.

**Evidence level:** Confirmed in source.

#### M20 — Melee obstruction check fails open after 24 skipped props

**Place / path / lines:**

- Chapter 1 / ServerScriptService.Chapter1Stalker:252–266
- Chapter 2 / ServerScriptService.Chapter2Stalker:150–164

**What is wrong:** meleeRaycast skips furniture parts up to 24 iterations, then returns nil even if the final ray still hit a prop and the wall behind it was never tested. meleeClear treats nil as unobstructed.

**Why it matters:** Dense furniture/stacked meshes can allow a hit through an untested wall, contrary to the stated furniture-only hitbox change. The same ray helper is used by Chapter 2 floor projection.

**Concrete fix:** On exhaustion return the last RaycastResult/block as obstructed, or perform a robust filtered query with a conservative cap. FIXES.json preserves the final hit instead of reporting clear space.

**Evidence level:** Confirmed in source.

#### M21 — Console reports many unavailable assets, including the Loudspeaker icon

**Place / path / lines:**

- Lobby / get_console_output:104 lines; 89 not-found, 12 permission failures, 2 TexturePack upload failures
- Chapter 1 / get_console_output:17 lines; 8 permission failures
- Chapter 2 / get_console_output:68 lines; 59 not-found, 8 permission failures
- Chapter 1 / ReplicatedStorage.Chapter1Items:61; Chapter 2 / ReplicatedStorage.Chapter2Items:42
- Lobby / ReplicatedStorage.A7UI.Theme:601; Chapter 1 / Theme:456; Chapter 2 / Theme:470

**What is wrong:** The consoles contain rbxassethash not-found/permission failures. Chapter 2 specifically rejects rbxassetid://104413735753359, which is the Loudspeaker icon referenced by item definitions and the shared UI themes.

**Why it matters:** Icons/textures may fail to render and preload can incur retries. Edit-session upload failures and older play logs do not prove exactly which published server assets will fail, but the numeric icon link is directly traceable.

**Concrete fix:** Audit each failed asset under the experience/group's ownership and permissions; replace wrong/deleted IDs. The relevant vault note names 111783927345436 as the intended Loudspeaker icon, but that ID's availability was not tested here. Recheck a fresh live session after correction.

**Evidence level:** Observed console failures; numeric icon source link confirmed; hash-to-instance mapping incomplete.

#### M22 — Keeping medicine promises a later-run benefit with no consumer

**Place / path / lines:**

- Lobby / ServerScriptService.A7_SilasMedicine:3–7,49–61,102–109
- Lobby / StarterPlayer.StarterPlayerScripts.A7_SilasMedicineClient:105–117
- Chapter 2 / ServerStorage.Chapter2CuratorTrust:16–37

**What is wrong:** Keep sets kept.Chapter2=true and removes pending medicine. Across all three places, no current script reads that stored kept flag to grant or consume medicine in a subsequent run; A7_MedicineKept has no reader either.

**Why it matters:** The choice is presented to the player, but its promised carried-forward gameplay value is not implemented. The server also refuses a later Give while Pending is false; that finality may be intended, but should be clear.

**Concrete fix:** Define the keep-choice effect and implement a server-owned consume-once ledger/loadout grant, or rewrite the choice text to describe only the currently implemented consequence. Keep future Chapter 5/time-machine content explicitly labelled as future content.

**Evidence level:** Confirmed gap in the three audited places; future places not inspected.

### Low

#### L01 — Dormant player-facing Curator wording remains

**Place / path / lines:**

- Chapter 2 / ServerStorage.Chapter2CuratorTrust:74–79

**What is wrong:** BindCurator creates ObjectText='Curator' while the action text says 'Offer Medicine to Silas'. No current caller was found, and it asserts lobby-only, so this is dormant rather than an observed current prompt.

**Why it matters:** If this helper is reused later, the old role name leaks back into player-facing copy. Internal save IDs and Camcorder item keys should remain stable.

**Concrete fix:** Change just the displayed ObjectText to Silas. Do not mass-rename CuratorTrust/Camcorder persistence keys, model names or internal item identifiers.

**Evidence level:** Confirmed in source.

#### L02 — Old hospital wiring/placement implementations remain beside the live one

**Place / path / lines:**

- Chapter 2 / ServerScriptService.Chapter2Hospital:130–~300,773–805

**What is wrong:** buildWires retains the old automatic overhead-wire implementation, and an unconditional return leaves an old loot-placement algorithm unreachable. The current path uses CarryCable and the newer allocation logic.

**Why it matters:** This is not two active wiring systems, but it makes future fixes easy to apply to dead code and obscures the true progression route.

**Concrete fix:** After the new cable/loot route is verified, remove unreachable reference code from runtime scripts and retain history in source control/explicit backups.

**Evidence level:** Confirmed in source.

#### L03 — Studio and disabled code needs clearer release classification

**Place / path / lines:**

- Lobby / ServerScriptService.A7_ReleaseServer:30–31; inspected StudioShowAll=true
- Chapter 1 / Chapter1NearFieldVisibility and Chapter1GuestRoomPrompt: inspected Disabled=true
- Chapter 2 / Chapter2StalkerMotion: inspected Disabled=true; Chapter2Stalker:14

**What is wrong:** StudioShowAll is correctly guarded by IsStudio; the old motion script is disabled; STALKER_ENABLED is true. These are not current live-unlock/disabled-monster bugs. Dated ServerStorage snapshots are numerous and have inconsistent names.

**Why it matters:** Unclear archival naming increases audit/maintenance cost and can cause a future editor to enable an obsolete controller. The real unsafe respawn switch is separately H01.

**Concrete fix:** Keep one explicit release checklist/manifest of live controllers and test-only flags. Move historical snapshots into consistently named excluded backup storage or source control; do not delete assets as part of this audit.

**Evidence level:** Confirmed in source.

### Short exact-code examples

These excerpts illustrate the patches; FIXES.json contains the full, exact replacement blocks with place/path/severity/why. Apply all related fixes for a system, then test. C01's sentinel patch stops repeat consumption but does not make the larger review workflow crash-safe (H10). H02's drop hook covers an extant character; missing-character recovery still needs a durable critical-item ledger.

| Finding | Old | New |
|---|---|---|
| C02, both Game modules | `local MAT = {` | Add `Metal = {Enum.Material.Metal, rgb(110, 110, 114)},` inside MAT. |
| H01, Chapter2Respawns | `return script:GetAttribute("TestingInfiniteRespawns") == true` | `return RunService:IsStudio() and script:GetAttribute("TestingInfiniteRespawns") == true` |
| H09, Chapter2StatsTracker | `stalker:FindFirstChild("HumanoidRootPart")` | `(stalker.PrimaryPart or stalker:FindFirstChild("RootPart"))` |
| M05, syncPower | No Dark update | `run:SetAttribute("Dark",run:GetAttribute("PowerOn")~=true or run:GetAttribute("AlarmActive")==true)` |
| M07, spawn guard | `["Gas Can"]=C.TotalGenerators(count)*2,Cables=C.RequiredGenerators(count)+1` | `["Gas Can"]=C.RequiredGenerators(count)+1,Cables=C.RequiredGenerators(count)` |
| L01, dormant BindCurator prompt | `p.ObjectText="Curator"` | `p.ObjectText="Silas"` |

For C01, the essential semantic correction is that UpdateAsync's transform must persist an empty record rather than return nil. The supplied replacement also resets the local “taken” value on every retry and declines an already-empty grant, so competing consumers cannot reuse it.

## (C) Missing systems / gaps

These are gaps in the three audited places, not claims that every named feature is wholly absent.

| Priority | Gap | Existing foundation and concrete next step |
|---|---|---|
| P0 | Durable profile/transaction ownership | Wallet and UpdateAsync exist, but no session lock/durable operation journal. Unify purchases, reviews, quests and run awards behind one idempotent profile service (C01, H06–H10). |
| P0 | Critical-item continuity through disconnects | Death drops/startup repair exist. Add disconnect drops, stable item IDs and an in-run lost-item recovery ledger; retain consumed-item history so recovery cannot duplicate spent tools (H02). |
| P0 | Shared run admission/migration authority | Chapter 1 gate and lobby rejoin exist. Add short-lived server party tickets, reserved-run heartbeat/end state, and validated same-chapter retry migration for both chapters (H03–H05, H11, M13). |
| P1 | Persistent settings and accessibility in every place | Lobby music/SFX/graphics controls and some reduced-effect readers exist. Add a shared saved menu with reduced motion/flashes, subtitles for informative sounds, text/UI scale, high contrast and hold/toggle options (M08). |
| P1 | Mobile/controller parity verification | Touch layout, gamepad repair cursor and heartbeat controls are implemented. Missing evidence is an end-to-end input matrix: item use/Loudspeaker, cable drop/pickup, fuel/wires/crank, give-up, revive, spectator and menus on touch/gamepad. Cable drop currently binds keyboard G and a touch button; add an intentional controller binding. |
| P1 | Onboarding for sensory rules and complex interactions | Rules/warnings/objective checklists exist. Add short contextual first-use demonstrations of noise/smell, pulse, crouch/hiding heartbeat, cable attachment and craft ingredients rather than another long opening dialog. |
| P1 | Recovery UI and service-outage handling | Load/teleport/save retries exist but some are unbounded. Add stage-specific timeout, retry and safe-return states with retained reward debts; show “not saved yet” clearly (H12–H13). |
| P1 | Shared anti-exploit policy | Most remotes validate state, ownership and range; movement sanity checks exist. Add shared type/finite-value/rate/state guards, central crouch/interaction authority and durable review evidence for both chapters. Avoid relying only on a minimum finish time. |
| P1 | Complete perk parity | Perk catalog/loadouts exist. Establish a per-chapter effect matrix; fix rig-root/Sixth Sense/darkness/Medkit holes and expose unavailable effects accurately (H09, M04–M06). |
| P1 | Matchmaking/party edge-case contract | Host transfer, countdown cancellation, failed teleports and late intro joins exist. Define readiness after partial teleports, host loss during saving, original party size, escaped rejoin, all-disconnected run expiry and region/server migration. |
| P1 | Moderation/report/appeal flow | Roblox filtered chat, whitelist/admin checks and admin review/ban exist. No player-facing contextual report/appeal flow or Chapter 2 review handoff was found; make suspected-run decisions recoverable and auditable before relying on permanent bans. |
| P2 | Cosmetic gamepass fulfillment | Coin cosmetics are present. No MarketplaceService/pass-entitlement/receipt integration was found in the current sources. If cosmetic-only passes are sold, add validated entitlement, retry/idempotency, refund-safe inventory reconciliation and clear cross-place ownership. |
| P2 | Complete medicine Keep branch | Give/Keep persistence exists, but no later-run consumer of kept medicine appears in these places. Finish the promised effect or make its current consequence/future availability explicit (M22). |
| P2 | Analytics verification and operational views | Lobby and chapter analytics already exist. Add schema/version consistency, failed-load/save/teleport metrics, objective abandonment by input type, perk trigger rates and a reviewer queue health view; avoid calling analytics “missing.” |
| P2 | Content/localization/version discipline | Shared theme/registry exists but is copied among places. Add a packaged/versioned shared source workflow, automated remote/attribute/interface checks and a player-text localization table. Keep lore names separate from stable save IDs. |

### Verification still needed before release

A controlled follow-up test should cover: new/returning/failed-load profiles; two overlapping lobby sessions; approved review joins twice; all difficulties; solo and six players; each critical-item holder disconnecting; death/out/escaped rejoin; the Stalker approaching locked generator/stair doors; all intro timeout paths; a permanent asset failure; datastore/teleport failure; touch/gamepad repairs and cable drop; all perk triggers; and worst-case cable physics/streaming memory. No such session was started during this audit.

## (D) Ideas to add — ranked by impact vs effort

P1 = highest-value next content after correctness/recovery fixes; P2 = subsequent content; P3 = larger experiments. “Low/Medium/High effort” is relative implementation scope, not a calendar estimate. All paid ideas below are cosmetic; do not sell stats, revives, objective skips, hunt protection or better loot.

### Gameplay

- **A first-run Echo training alcove — P1 / High impact / Low–Medium effort.** Let players test quiet walking, sprint noise, a hiding heartbeat and one cable interaction safely; reuse the real server mechanics so the tutorial stays truthful.
- **Contextual missing-item hints — P1 / High impact / Low effort.** Show the exact next requirement only after a player attempts an action: which generator needs fuel, where Cables attach, and whether the team already carries the needed tool.
- **Diegetic co-op ping wheel — P1 / High impact / Medium effort.** Use short icon/voice/text callouts for key, cable, danger and 'follow me', with server rate limits and subtitle equivalents; make communication useful without voice chat.
- **Optional memory seals — P2 / Medium impact / Medium effort.** Add one optional room-scale objective that changes the debrief/lore fragment, not the required escape route; rotate clues so repeat runs have a reason to explore.
- **Shared handoff affordances — P2 / Medium impact / Medium effort.** Let players clearly offer a carried tool/cable end to a teammate with an explicit take prompt, while preserving item ID, charge and cooldown.

### Stalker

- **Readable sensory reactions — P1 / High impact / Low–Medium effort.** Give the blind hunter distinct listening, sniffing and false-alarm tells so players can learn which action exposed them and whether a light actually slowed it.
- **Fair hunt director — P1 / High impact / Medium effort.** Budget pressure per player, respect recent downs/intro/repair safety, and offer a quiet exploration beat after an intense chase; expose the reasons in server diagnostics.
- **Evidence-based search memory — P2 / High impact / Medium effort.** Remember the last heard room and a few recent hiding spots rather than omniscient live positions; let a well-timed distraction create a believable wrong turn.
- **Chapter-specific investigation behaviors — P3 / Medium impact / High effort.** Manor: listen behind a door; hospital: inspect a rattling trolley or humming tube. Share sensing/path authority but vary the unsettling animation/audio tells.

### Horror / atmosphere

- **Quiet-to-threat audio contrast — P1 / High impact / Low effort.** Protect long sparse moments, then use one localized warning sound instead of stacking every dread layer; respect sound-level and reduced-effect settings.
- **Unreliable but fair environment echoes — P1 / High impact / Low–Medium effort.** A light switch briefly reveals a different era, a reflection lags, or a corridor object shifts only out of view; keep collision/escape routes stable.
- **Sensory subtitle layer — P2 / Medium impact / Medium effort.** Translate meaningful offscreen events into optional directional captions, e.g. a distant latch or Stalker sniff, without exposing hidden target information.
- **Hunt aftermath — P2 / Medium impact / Medium effort.** After a hunt, leave a temporary stitched shadow, disturbed dust or altered music-box note in that room, telling a small story without another jumpscare.

### Progression / cosmetic monetisation

- **Silas's cosmetic collection preview — P1 / High impact / Low–Medium effort.** Show owned sets on the actual candle, flashlight, night camera and Loudspeaker with one clear preview/equip action; include earned variants and cross-place consistency.
- **Cosmetic-only themed pass bundles — P2 / Medium impact / Medium effort.** Sell matching item appearances, lobby emotes, title frames and debrief borders; keep every gameplay capability and loot rule identical.
- **Memory-page cosmetic milestones — P2 / Medium impact / Medium effort.** Reward chapter mastery/co-op milestones with appearance variants and archive illustrations; show a clear route to each reward without daily-pressure loss mechanics.
- **Perk practice and honest effect cards — P2 / Medium impact / Low effort.** Let players compare perks in the training alcove and see which effects triggered in the debrief; avoid selling a perk with effects silently absent in a chapter.

### Social

- **Ready check and stable party card — P1 / High impact / Low–Medium effort.** Show who is ready/loading/saving, original party size, the selected chapter/difficulty and rejoin availability before the countdown; reuse it during partial teleport recovery.
- **Team memory debrief — P1 / Medium–High impact / Low effort.** Highlight one real contribution from each player—revive, generator, distraction or medicine carry—so success feels shared rather than rewarding only the fastest exit.
- **Private lobby photo keepsake — P2 / Medium impact / Medium effort.** Offer an optional cosmetic group portrait in the library after a clean escape, with earned props/titles; avoid revealing unowned skins as purchases.
- **Spectator Echo moments — P3 / Medium impact / High effort.** Give spectators rare non-authoritative atmospheric interactions, like making a harmless page flutter; keep them unable to solve objectives, reveal the hunter or farm rewards.

### Lore delivery

- **Short interactive memory fragments — P1 / High impact / Low–Medium effort.** On a few meaningful objects, reveal a 5–10 second image/line from Silas's earlier life; make each fragment stand alone and skip cleanly in co-op.
- **Silas reacts to the team's last memory — P1 / High impact / Low effort.** Use a small set of post-run lines keyed to real achievements and the medicine decision, reinforcing that players are Echoes exploring his memories.
- **An optional library memory index — P2 / Medium impact / Medium effort.** Collect discovered fragments by chapter/person/object and let players reread them together; keep essential objectives understandable without reading the index.
- **Cross-era visual motifs — P2 / Medium impact / Medium effort.** Repeat one emblem, damaged item or stitch pattern in manor/hospital/Silas's desk, with subtle changes that suggest the anomaly follows him across time.

## Artifact and verification notes

- AUDIT.md: systems map, ranked findings, gaps and prioritized ideas.
- FIXES.json: 21 exact-string patch candidates. It is a JSON array with the requested fields `place, path, old, new, severity, why`; it is not an executor. Review related findings before applying.
- SCRIPT_COVERAGE.md: source/class/line/disabled-state inventory and exclusions.
- audit_sources.json: complete script_read returns for 554 attempted paths, including ten read errors in dated snapshots; no named backup source was intentionally read.
- audit_inventory.json: initial inventories, remote listings and consoles.
- audit_script_properties.json: read-only enabled/run-context/attribute inspections for current non-ModuleScript sources.
- audit_read_status.json: retrieval statuses; audit_revalidation.json: final patch-target and console rechecks.
- VERIFICATION.json and verify_audit.py: reproducible offline artifact/schema/patch-precondition checks and output hashes.
- audit_findings.json: structured companion to section B.

Verification performed: complete source retrieval requests; current-system dependency and remote/attribute read/write tracing; selected instance/property inspections (including missing Toolbox Case import, Stalker rig, generator-room key and pass-through modifier); console reads; final re-read of all 20 distinct patch targets; exact old-substring uniqueness checks; JSON/schema and sequential offline patch-precondition checks. No Luau compiler/interpreter was available locally, so the candidate Luau replacements were **not compiled or executed**. No gameplay, rendering, published asset access, datastore round-trip, network performance, mobile/controller or visual layout tests were performed. The audit deliberately did not call mutation, play, save, publish, external messaging or paid generation tools.

Performance entries identify source-level hotspots, not measured frame/memory regressions. Creator Dashboard access/permissions, actual published code, later chapter places, external assets, dynamic runtime geometry and complete visual/UI behavior remain outside the verified scope.


## Applied on 2026-11-17 (by Claude)
- Fixed: C01 review grants paid repeatedly (lobby + Ch1 A7RunReviewStore), C02 missing Metal palette (Chapter1Game, Chapter2Game), H02 items dropped on disconnect (Chapter1Drops, Chapter2Drops), H05 Stalker no longer breaks key/stairwell doors (Chapter2Stalker), H07 shutdown waits for saves (A7_Economy), H08 intro failsafe finishes the intro (Chapter2Intro), H09 Stalker root refs (StatsTracker, Heartbeat, SurvivalClient, Perks), H13 Ch1 loader bounded retries, M05 Dark attribute, M07 spawn guard budget, M14 leaderboard time/party size, M20 melee fail-closed (both Stalkers), L01 Curator -> Silas.
- Left on purpose: H01 infinite respawns (Kev wants them while testing; switch off before release).
- Still open: H03, H04, H06, H10, H11, H12 and most Medium items need bigger redesigns.
