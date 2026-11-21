# Reincarnated as a Slime: Voice of the World (project hub)

Tensura-inspired Roblox RPG. Kev calls the current build "Reroll: SecondLife". The town is called Stormhaven, not Tempest (the original name is copyrighted).

## Hard rules for this game
- Only edit the Studio place "Reincarnated as a slime: Voice of the world" (placeId 125427224276006). Never touch the "Appraiser" or "Game" Studio windows.
- Do not start play sessions. Kev playtests himself.
- Do not use Tensura character names or likenesses (Rimuru, Veldora, Benimaru, Milim and others). Protected characters are declined even as fan art. Offer original Tempest-style NPCs instead.
- Series skill and race names still in use (Great Sage, Raphael, Predator, Gluttony, Beelzebuth, Megiddo, Kurenai) need Kev's choice of replacements before renaming, because they are saved on profiles (a RENAMES migration is needed).
- Every building must be high quality, as detailed as the original asset-pack houses. Copying the original house models is fine.
- Do not restyle the UI until Kev has sent examples. He is redesigning fonts and colours from a direction doc.
- Do not change Stormhaven's town layout unless he asks.
- Do not wipe player data without his explicit yes.
- Ask before taking any Toolbox or store models.

## Core design (summary)
- Opening: human-life tutorial, then the reincarnation screen and a naming miracle. Race spin is a visible slot-style spin with a ticking sound that slows. Clicking spin twice skips it. No race traits show while spinning.
- Races: the spin rolls races from Common to Mythic. Special races come only from the spin, never from boss drops. Every race needs at least five evolutions. Evolutions can never be rolled in the spin.
- Skills: 300+ skills in tiers (Common, Extra, Unique, Ultimate). Skills sit on keys Z, X, C and 1-4 (C must not open anything). Loadout presets use F1-F3.
- Combat: Deepwoken-style soulslike. M1 wind-ups, F blocks and parries, dodge with V or Shift, parry recoil, hitstun, stamina and posture.
- World: about 10,000 x 10,000 studs, laid out like the Magic Continent map. Regions open by level, not by time. Monsters sit further out as they get stronger (Slime, Goblin, Bat, Wolf, Shellsaur, Ogre, Orc Soldier, High Orc). Monsters of different species keep 190+ studs apart, except slimes with some goblins.
- Bosses: HP table is Direwolf 2,500 (level-band values are the master-doc source of truth), with rewards by damage share. A boss gives a unique skill only when a predator skill devours it.
- Economy: Gold for quests and shop. Souls for Harvest Festival and soul amplifier. Memory Shards: 100 hidden, XP and every 10 give a Skill Reroll, all gives 5 Race Spins and "Keeper of Memories".
- Social: guild (Social tab), party of up to 4, Sunday 8 PM UK boss, arena duels, mentorship, rivalry, trade and guild chat channels.
- Admin: a clickable admin console (F2 or /help) with a Target box, searchable Skills and Races lists, and a Spawn menu. Admin commands cover give, set level, title, TP, name and subordinate actions.

## Current state (as of the last log entry)
- Most systems are built and checked for compile errors and clean console runs. Full playtests are not done. Kev will playtest.
- Built: admin console, race spin, EP system, guild, daily login, daily quests, session recap, world boss, Sunday boss, arena, mentorship, rivalry, titles, Adventurer's Guild, Alfatron (renamed Megiddo, large area cast), Disintegration area, Holy Ark, Merciless cinematic (design), Storm Dragon evolution with a fixed pose.
- Not built: armour and accessory slots, controller layout, race reroll (he asked to remove it from the menu), full VFX pass, voice recordings, character-chat bubble, party map pins, guild perks at levels 3, 6, 8, 9, 10, guild hall, vault and banner.
- Animations: Kev is remaking R6 animations himself in Blender (R6IK rig). He needs timing guidance. Do not rework his poses (see [[Standing Rules]]).
- Storm Dragon (Workspace.MorvanesCave.StormDragon): never change its part positions or rotations. Only animate on top. His pose is saved as ServerStorage.Backup_2026_10_14_DragonEvo.StormDragon_KevPose_2026_10_14.

## Open items
- Rename decisions for series skill and race names (needs Kev's choice).
- Merciless cinematic, Harvest Festival VFX (Kev will provide pictures), boss meshes (needs his reference images), Harvest Festival audio (needs his audio ID).
- Lighting.Technology set to Future by hand.
- Tutorial: do not build until Kev asks.
- Balance: player-facing numbers need Kev's playtest. Do not tune further without his feedback.

## Backups
Each pass has a dated backup in ServerStorage named `Backup_YYYY_MM_DD_<topic>`. Restore by copying the backup back over the live script. Latest passes include Backup_2026_10_13_Audit, Backup_2026_10_13_Batch5, Backup_2026_10_13_SwordFix and Backup_2026_10_12_Social.

## Log
- 2026-09-28 to 2026-10-18: feedback rounds, combat rework, skills UI, guild and social loop, admin console, balance passes. Full detail is in the slime-votw memory file; this hub is the summary.
- 2026-11-16: Vault hub created.
