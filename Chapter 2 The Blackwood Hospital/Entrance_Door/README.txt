ARCHIVE 7 - SLIDING ENTRANCE DOOR (broken)

FBX/A7_SlidingDoor_Broken.fbx - 10 parts, 1 Blender unit = 1 stud (about 9.4 wide, 8.4 tall). Import at 0.01x, Merge Meshes = Off.
Two leaves sit on separate tracks (left leaf in front) so they slide past each other along X.

TEXTURES (Textures/, 1024px, tileable, normal maps are OpenGL / Y+ as Roblox expects)
 Metal     -> Frame_Opaque, LeftLeaf_Opaque, RightLeaf_Opaque, Track_Opaque     (rusty green paint, 6-stud tile)
 Bar       -> LeftBar_Opaque                                                     (white rusty)
 Hardware  -> LeftHandle_Opaque, RightHandle_Opaque, Sensor_Opaque               (black, 512px)
 Glass     -> LeftGlass_Transparent                                              (dirty, BaseColor has alpha)
 BrokenGlass -> RightGlass_Broken_Transparent                                    (cracks + dirt, BaseColor has alpha)
 Each set: A7_SlidingDoor_<Set>_BaseColor / Normal / Roughness / Metalness (.png). Glass sets have no Metalness map.
 Glass: set SurfaceAppearance AlphaMode = Transparency, CanCollide off.

SOURCE: SlidingDoor_Source.blend. Previews/ has textured renders.
