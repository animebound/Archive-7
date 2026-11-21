# Roblox Studio Workflow

How to make changes to Kev's Roblox games safely. This applies to all of his games. Project-specific rules are in each project hub.

## Before any change
1. Read the project hub's "Current state" and "Open items".
2. Confirm which Studio place you are in. Each game has its own place and placeId, listed in its hub. Never edit a different game's place.
3. Make a backup. Put a copy in ServerStorage under a name with the date, such as `Backup_YYYY_MM_DD_<topic>`. Keep the original structure so it can be restored by copying back.
4. Check which windows and scripts are involved. Use script search and grep to find the right ones before editing.

## Making changes
- Edit from the code. Do not start play sessions. Kev playtests himself.
- Keep each change small and named. One topic per pass makes it easy to undo.
- Use unions for shapes built from parts (see [[Standing Rules]]).
- Keep the Workspace tidy: delete unused imports, and move reusable sources into ServerStorage.
- Put any imported Blender FBX at scale 0.01 (Kev does the import).

## After a change
- Confirm scripts compile. State what was checked and what was not (no playtest means visual checks are not done).
- Add a dated entry to the project hub's Log: what changed, which backup holds the old version, and what still needs testing.
- Tell Kev what to test and where.

## Known limits
- Some settings cannot be set by script (for example Lighting.Technology). Tell Kev to set them by hand.
- Remote Studio tools can only act on the Studio that is open on his PC. If no Studio is connected, say so rather than guessing.

## Publishing
- Kev saves and publishes the place himself (Ctrl+S, then File > Publish to Roblox). Do not assume a change is live until he has published.
- Some features in the live game need a data check before publishing (for example profile resets). Do not run data wipes without his explicit yes.
