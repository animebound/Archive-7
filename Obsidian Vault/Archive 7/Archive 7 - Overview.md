# Archive 7: Overview

Roblox horror game, formerly "Out of Focus" / "IN FRAME". Grew out of [[Next game concept]]. Uses Kev's Roblox Studio and Blender MCP servers. Only Chapters 1 and 2 are being built for now.

Related: [[Archive 7 - Chapter 2 Blackwood Hospital]]

## Hub / Lobby
- Hub is a library, hexagon-or-more polygon from above, main area about 250x250 studs, hallways 50-100 studs to chapter entrances. Shelves packed full, worn wood. Dark candlelit atmosphere with floating candelabras (green wind VFX, bobbing). Floor glossy and wet.
- Spawn on a raised round platform with a table, then curving mansion-style stairs widening lower down, a huge landing, and huge stairs across the room.
- One entrance per chapter. Chapter 1 is always open (hole in the shelves). Later chapters unlock via a pull-a-book hidden-door animation. Each later chapter has a themed wing behind its shelf door with locked party pads:
  - Ch3 uprooted tree (green-ish pads)
  - Ch4 gothic arch (purple)
  - Ch5 brass vault + Chronos lever (blue-ish, no floating items)
  - Ch6 portcullis + winch (brown-orange)
  - Ch7 Ruined Archive (red, floating books use green wind)
  - Wide clear walkway down the middle, pads at the sides.
- Chapter 1 queue pads, doors and cinematic live only inside each chapter area, not the main hub.
- Difficulties Easy / Normal / Hard / Nightmare. Nov 9: no party-size locks any more; any party size can play any difficulty. Nightmare is locked until that chapter's Hard is completed.
- Ch1 fuses scale with player count: 1-2 players = 1, 3-4 = 2, 5-6 = 3. Difficulty sets hunt grace (Easy 3 min, Normal 2, Hard 1, Nightmare 0) plus more hunts and damage. Ch1 objectives show on every difficulty except Nightmare.
- Respawns per player: Easy 3, Normal 2, Hard 1, Nightmare 0.
- Leaderboard has Solo Escapes / Team Escapes tabs.
- Nov 9: wanted all player data reset (new datastore) for everyone.
- Host-run pad lobby: host sets party size and difficulty, presses Enter, pads teleport to the chapter place.
- Loading screen (Nov 8): a normal real-progress one, not a fixed 30s. It loads only what is visible or essential (UI, textures, scripts), loads unseen or locked areas later, and does not hold players once nothing is left to load. The title screen appears right after.
- Logo: "ARCHIVE" in pale yellow text with a red "7" decal.
- Shopkeeper: Silas, Duke of Blackwood (see Lore). Sits at an antique roll-top desk near spawn. E to talk; camera glide and whoosh; shop has titles, items and perks tabs (perks bought only from him). Inventory button under username. Coins are earned from quests.
- Titles replace the default "Survivor" rank on the overhead tag. The overhead tag also shows device icon and level.

## Chapter 1: Blackwell Manor
- Built from his blueprint image. Players scaled about 1.4x instead of shrinking the oversized house. Entry: party walks to the entrance, screen blacks out, teleported inside, camera eases into forced first person.
- Breaker turns power on, but rooms stay dark until players flip in-room light switches. Darkness raises Stalker return chance. Switching on about 70-80% of lights blows the fuse (all off). Spawn at least 2 fuses. Loot locations randomised each game.
- Exit requires three steps: Hammer, then Crowbar, then Front Door Key.
- Stalker: blind, hunts by smell and line-of-sight (about 30-50 studs). Footsteps carry 100 studs (150 sprinting). Must get within about 30 studs of a crouching player. Despawns after one kill; 10% chance to resume hunting after a minute (+0.5%/s, or +1%/s in darkness). Patrols with footsteps when not hunting. Sprints only when not being looked at; slightly faster than a sprinting player but eases off right behind them. Camcorder and light sources slow it (camcorder -60% to it, -40% to player).
- Damage per swipe: Easy 20, Normal 35, Hard 50, Nightmare 75 (drag-out hit similar).
- In-run inventory: bottom row of square slots (DOORS-like, not a copy). Light items take a slot: candle (default), flashlight + batteries (R reloads), camcorder (Z reloads). Battery charge bar with icons.
- Death screen: Respawn or Spectate, 30s timer, shows respawns remaining.
- HUD: own avatar has a flat bubble health bar and stamina bar underneath. Teammates show avatar and health only.
- Admin command bar (Kev only) to give money and titles. Default Roblox backpack disabled in lobby and Chapter 1.
- Nov 7 rules: Stalker sense pulse every 30s outlines all players (not the Stalker, no wood-bang sound). Flashlight slows Stalker 20% and player 8%. About 45s Stalker grace after a player respawns. When it appears it only locks the camera about 0.5s with a red outline glow; jumpscares never highlight it. Music box plays from the gramophone (hold E to toggle, no electricity needed, audible house-wide but quieter far away). A quiet last-stand theme plays for everyone when one player is left with nobody able to respawn (solo: on last life). Mirror reflections must be dark.
- Completion badge (id 975067610854979) unlocks Chapter 2.
- Chapter 1 horror direction (Nov 8): genuinely scary enough to make players paranoid, not a joke, and not constant. Stalker stays spawned about 1 minute or more at a time, with a stop-and-listen after losing a player, then checks recent hiding spots. The candle must never go out on its own from flicker or waver; it relights automatically.
- Chapter 1 outro (Nov 10): the intro scene reversed (walk out the front door and down the drive). Survivors use their own avatar walk animation in intro and outro. No UI during it; the Overview fades in near the end. Exterior ground must load as soon as one player exits the house.
- Chapter 1 outro should play the intro song too, and the gramophone should turn off or fade into the background.

## Lore
- Silas, Duke of Blackwood (not "Curator") is the shopkeeper: a wealthy man of science with a terminal wasting disease (bedridden, coughs black bile). His research made him immortal, but he is still sick, tired and alone, guarding his memories in the Archive. Model: has eyes, short neck, fitted tailored coat, realistic hands, gold on his outfit. Pants or lies down when sick (not built yet).
- The Stalker: a cosmic anomaly of shadow drawn to Silas's unnatural existence. It hates immortality, feeds on fear and trauma, and hunts him across time, destroying everything he loved. It evolves from a tall veiny zombie-like blind form into near-immaterial inky shadow, and finally a "god of shadows".
- Chapters are Silas's memories:
  1. Manor: maid dead in the cellar; Stalker repelled by moonlight.
  2. Hospital: immortality serum made by accident; Stalker attacks in a storm, can't kill him, starts turning to shadow.
  3. Forest: Stalker's habitat; researchers trapped in a treehouse, Duke as bait.
  4. University: unstable blue solution is time travel, not a cure; Stalker's anti-time barrier pulls him back; university razed.
  5. Experimental Facility: time machines fail repeatedly; facility destroyed.
  6. Catacombs: graves of the dead; a dead researcher's note on killing the Stalker; catacombs collapse.
  7. The Archive: hexagonal library sanctuary over a giant time machine. Stalker breaks the shields, rips out the power source, absorbs souls, and beats the Duke into a coma.
- Players are "The Echoes": souls from ruined timelines, pulled from their deaths by the Duke and sent into his memories to retrieve items (including the Immortality Potion from Ch2) to cure him and rebuild the Archive. End goal: rebuild the power source, build 6 themed cannons from memory fragments, and defeat the Stalker in Chapter 7.

## Progression and systems
- Nov 9: XP bar and levels. Each run gives about 800 XP early (3-5 levels). Level 10 is about 1.5k XP; higher levels need more. XP scales with chapter and difficulty: Nightmare x3, Hard x1.8, Normal x1, Easy x0.8.
- Levels 5-10 unlock 3 perks and a Bandage Kit. From level 20 the rest (titles etc.) unlock slowly. Level 100 gives a free "No-Life King" title.
- Quests window: tabs per area (Lobby, Chapter 1...), each with its own quests.
- Shop items must be hoverable without an error (error only on click).
- Nov 6: Chapter 2 has a Medkit item (Chapter 1 has none, only bandages). Players must not climb walls or furniture in either chapter.
- Downed and bleed-out (Ch1 and Ch2): solo with a bandage or medkit you can revive. Otherwise after the bleed timer you get the respawn / back-to-lobby screen, and "terminated" if the respawn window runs out. Downed players fall forward and crawl very slowly with arms out sideways (legs not working), leaving small red blood pools. Bleed-out and crouch animations to be made with key poses only.
- Rules GUI (be kind, no bullying, no w+s, no exploiting) with an "I understand" button. An update-log popup on first join after an update (X top right), reopenable from an "Updates" tab where XP used to be (near inventory and quests).

## Update events and chapter release
- Nov 13 decisions: Chapters 2-7 lobby wings and the Silas-desk reskins (candle, flashlight, camcorder) stay staged in ServerStorage until the admin command `update ch2` (ch3 and so on) is typed. That releases globally to every server and saves everyone's data. `reverseupd` undoes one update. An announcement command shows "display name: Message".
- Released chapters show in the lobby for everyone but only open for players who finished the previous chapter. This replaces the temporary all-chapters-unlocked switch.
- Nov 16: in Studio all chapters show with doors open regardless of completion. In the live game, doors stay closed until `update chN` is run AND the player completed the previous chapter.
- Update cinematic (Nov 15-17): clock ticks, then slows to a stop with real time-stop (player movement and animations slow and freeze, mid-jump hangs in the air). World goes grey, then fades. Clock grows while the bell disappears and ticking speeds up (quieter bell bongs). Nov 17: the clock no longer cracks; it fades into nothingness (black), a clock ticks very far away, then stars on a black background with one small dot far away (bigger than the other stars), stars come towards you, the ticking gets louder until the far dot becomes a white flash over the whole screen, which fades away, then the welcome message and update log. All cinematic sounds at 0.1 volume or quieter. Ticks must line up exactly with the hand. See [[Archive 7 - UI and Animations]].
- Chapter 2 opening cinematic (Nov 17 fix): counts as seen the moment it starts, the save retries and also saves on leaving, and it never plays if the player's save hasn't loaded, so the same player can't get it twice.
- Update event plan (Nov 13): loud bells, clock PNG ticking faster for 10-15s, fade to black, then warp-speed effect. Later decided: no teleport or force-rejoin; content just appears for everyone.

## Music plan
- Chapter 1: random cutscene songs, as before.
- Chapter 2 intro: Hollow World 1 / 2 as a random pick, like Chapter 1's random cutscene songs. Believes the intro songs also play for the outro, and wants Chapter 2 to do the same. "The Last Man Standing" works in Chapter 2 as in Chapter 1.
- Chapter 3 uses "Blackwood's Dream". Chapter 4 "The Duet". Chapter 5 both "Jester's Insanity" tracks. Chapter 6 "Last Wish". Chapter 7 "The Tragedy" from the start and throughout (quieter), then "Victory" as the ending.
- Chapter 7 boss defeated: "Victory" fades in slowly, and the lobby music then changes to Victory too, only for that player.
- Lobby chapter zones: walking into a chapter's wing (before the party pads) changes the atmosphere to that chapter's colour (Ch1 red and dark-ish) and plays only ONE of that chapter's songs. Walking back into the main lobby fades the lobby music back in.
- Wants to be told if any uploaded song is left unassigned.

## Cosmetics plans (build later, not yet)
- Camcorder skins and flashlight skins, same idea as the candle skins.
- A gamepass will be needed to change the colour of the candle and flashlight light.
- Cosmetic-only gamepasses planned soon.

## Temporary switches
- Nov 11: wanted every chapter unlocked in the live game for now (no lock requirements, like Studio playtests). Will be re-locked later.
- Daily login rewards disabled for now.

## Production notes
- Audit with Claude on Chapters 1-2 (lobby excluded): Stalker model to be replaced later. Heartbeat minigame = holding breath. Wants server-authoritative speed and stamina without lag, persistent respawn counts on rejoin, and suspiciously fast runs flagged and invalidated. Tappable spectate and hotbar on phone (PC uses Q/E with locked mouse). Analytics funnels for retention. Aims for at least 1,000 peak players, even conservatively. He will test phone and console himself.
- Plans to spend 5k Robux on ads for the Archive 7 release.
- Plans to add leaderboards. Runs finished too quickly get flagged for review and don't count toward times.
- Blender exports go to per-chapter folders on his Desktop. He imports and uploads assets himself. GPT handles fine wall textures (scratches, cracks).
- Nov 11: Blender assets must be high detail. His flashlight, candle and camcorder reskins are the reference for "how things should look". Rejected a simple low-detail batch and had it all remade.
