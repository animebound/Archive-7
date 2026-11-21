ARCHIVE 7 - MEDICAL DOORS

01 Mint Ward: single leaf, narrow vision panel, internal blinds, bow pull, continuous hinge.
02 Grey Double: equal pair, square vision panels, steel crash and kick plates.
03 Mint Unequal: main/secondary leaves, tall vision panel, lever hardware.
04 Oak Fire: wood leaf, glazed sidelight, large vision panel, closer.

Blender source: ../Chapter 2.blend. All four are closed at their hinge origins.
Import one individual FBX with Scale Unit = Studs, Merge Meshes = Off, rig = none.
Files use raw FBX centimeters as studs (avoids the former 100x size).
The all-four FBX is a library export arranged side by side; individual FBX files are centered for placement.

Each door uses 3-5 MeshParts, including separate translucent glazing.
Frame and leaves share one 1024px PBR atlas per door. Texture filenames map to
SurfaceAppearance ColorMap, NormalMap, RoughnessMap and MetalnessMap.
For glazing set Transparency about 0.35 (frosted) / 0.7 (clear), no collision.
Use simple invisible box colliders for the frame and each door leaf; avoid PreciseConvexDecomposition.
Keep glass parented to its corresponding hinge when animating.
Hinge origins are at the vertical outside edge; imported hinge axis is local Y.
The frame is fixed; rotate only the Leaf_Hinge model and its children.
No animations, scripts, rigs, map parts or lobby installation are included.
