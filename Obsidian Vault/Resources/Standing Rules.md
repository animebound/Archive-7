# Standing Rules

Rules Kev has set across all projects. They apply until he changes them. Each one shows where it came from.

## Working method
- Back up before any change to live scripts or assets. Store backups in ServerStorage (Roblox) or as a dated `_backup_` file (Blender).
- When a fix conflicts with something Kev wants, do it anyway and say so in the reply. Back up first.
- Fix only what he asked. Do not redesign or rework animations, poses or builds unasked. Suggest changes instead.
- Ask before taking anything from the Roblox Toolbox or Creator Store. He does not want Toolbox scripts or free store models in his games.
- No playtesting by Claude. Edit from the code and say what could not be verified. Kev plays the games himself.
- Do not use his PC for 3D work or computer control unless he asks in that session. Models go to the cloud container unless he says otherwise.
- Do not copy protected or copyrighted characters, names or logos. Use original replacements and confirm names with him before renaming saved content.

## Building quality
- High detail, no shortcuts. Blender assets must match the reference assets he has approved. A simple low-detail batch gets rejected and remade.
- Parts must not overlap and must not leave gaps. Parts meet face to face. For walls, use a through-running block at one side of a T-joint and the other block ending against it.
- For Roblox builds, use unions instead of many small parts (for example, a ring = cylinder minus a thinner, taller negated cylinder). Keep part counts low.
- Multi-part pillars and props are preferred over one flat block, as long as parts do not overlap.
- Minor props (plants and similar) can be named placeholder boxes at about 0.2 transparency when he asks for no detail.
- Nothing should float after terrain changes.
- Flashing lights must be checked for epilepsy safety.

## Blender exports
- Name the texture files exported and say which model uses which texture in the reply.
- Keep each texture under the size limit he sets (currently 20MB for Archive 7 Chapter 2).

## Roblox Studio
- Keep the Workspace tidy: delete unused imported models, and move reusable sources into ServerStorage.
- He imports Blender FBX exports into Studio himself at scale 0.01.
- Do not start play sessions (see "No playtesting" above).
- Scripts cannot set some settings (for example Lighting.Technology). Tell him when a change must be made by hand.

## Communication
- Keep replies direct. Lead with what changed and what is still open.
- Be honest about what was not tested.
