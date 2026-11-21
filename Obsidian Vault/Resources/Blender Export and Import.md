# Blender Export and Import

How Blender assets for Archive 7 and other Roblox games get made, exported and brought into Studio.

## Folders
- Source files and exports live under `Desktop\Archive 7\`. Each chapter has its own folder (for example `Chapter 2 The Blackwood Hospital\`).
- Chapter 2 exports go under `Chapter 2 The Blackwood Hospital\`. See [[Archive 7 - Chapter 2 Blackwood Hospital]] for the build rules.
- Full list of what exists: [[Blender Models Index]].

## Build rules
1. Check the reference first (blueprint sheets, reference renders or an approved reskin). Match it.
2. Build parts so they meet face to face: no overlaps, no gaps. See [[Standing Rules]].
3. Use high detail. A simple placeholder batch will be rejected.
4. Keep the object's pivot and origin where it will sit in the game, so the import lines up.
5. Apply transforms (scale and rotation) before export.

## Export checklist
- Export FBX (the format Kev imports into Studio). Keep OBJ/MTL only where an existing pipeline uses them.
- Check that each texture is under the size limit (20MB per texture for Chapter 2).
- Save the textures next to the model in a `Textures` folder, and name them after the model (for example `Stalker1_diff.png`, `Stalker1_nmap.png`).
- In the reply, list the texture files that were exported and which model uses each one.
- Save a dated backup of the `.blend` before a large change.

## Import into Studio
- Kev imports FBX himself at scale 0.01.
- Models that will be used go to ServerStorage as sources. Models that are not used are deleted from the workspace.

## Who makes what
- Claude makes item textures and the main assets when asked.
- GPT handles fine surface detail (scratches, cracks, peeling, marks). Bring its output in as a separate texture file and note it in the Log.
- Kev makes the reskins he has approved for skins (candle, flashlight, camcorder) and animation work himself unless he asks otherwise.
