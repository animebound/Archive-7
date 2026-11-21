ARCHIVE 7 - LOBBY CHAPTER AREAS (Blender assets, Claude 2026-10-30)
=====================================================================
Scale: 1 Blender unit = 1 stud. Each model sits on its base at the origin, front faces Blender -Y.
Mesh names are Model__Part_Material. Keep them - the Studio swap script uses them for moving parts.

WHERE
  Chapter N .../Lobby_Area/FBX/       the .fbx models
  Chapter N .../Lobby_Area/Textures/  PBR maps for that chapter: A7_<Material>_BaseColor / _Normal / _Roughness / _Metalness .png
  Archive 7 Lobby/Archive7_LobbyChapterAreas.blend   all source models (one collection per asset)
  Archive 7 Lobby/_tools/a7kit.py     the generator (procedural textures + modelling helpers)

TEXTURES IN ROBLOX
  Each MeshPart uses ONE material, named after the last word of its mesh name (e.g. ..._Brass -> A7_Brass_*).
  Add a SurfaceAppearance to the MeshPart: ColorMap=BaseColor, NormalMap=Normal, RoughnessMap=Roughness, MetalnessMap=Metalness.
  Upload the PNGs under LanternFall Studios. Parts ending _Glow / _GlowCaps / _RedGlass / _RoseGlow / _Button_Red are emissive:
  the Studio script makes those Neon automatically. _Glass parts are made Glass, ~0.5 transparent.

MODELS + MOVING PARTS
  CH2 Hospital:   CH02_RustedIVStand, CH02_WheelchairWheel, CH02_MedicalChart, CH02_RedCrossBook (key book, cross glows)
  CH3 Forest:     CH03_UprootedTree (Trunk_* falls, Roots_* retract), CH03_WallRoots_1/2, CH03_MushroomCluster, CH03_MudPatch
  CH4 University: CH04_GothicArchway, CH04_OwlGargoyle, CH04_RollingChalkboard (Board_Equations glows), CH04_FloatingDebris (Page1-3, Pebble1-5)
  CH5 Facility:   CH05_VaultDoor (Frame_* fixed; Leaf_* rolls right; Gear1-7_* and CenterLock_* spin about the door axis)
                  CH05_ChronosLever (Lever_* rotates about the LeverPivot empty, X axis)
                  CH05_ClockHand_Hour, CH05_ClockHand_Minute (float + rotate)
  CH6 Catacombs:  CH06_Portcullis (Gate_* slides up; Drums_* spin), CH06_ChainWinch (Wheel_* spins about WheelPivot),
                  CH06_Sarcophagus (Lid_* separate), CH06_BonePile_Large/Small, CH06_WallTorch (Flame_Glow)
  CH7 Archive:    CH07_CrashedChandelier, CH07_MasterConsole (Dome_Glass + Button_Red separate), CH07_ShatteredCrater (Gear1-4 spin)

HOW TO IMPORT (Studio, Archive 7 lobby place)
  1. Make a Folder: Workspace > Archive7Lobby > Imported   (it may already exist)
  2. Import each .fbx (3D Importer or Bulk Import). File Dimensions: Studs. Keep the file names as model names.
  3. Drop them into Workspace.Archive7Lobby.Imported, then run in the Command Bar:
        require(game.ServerStorage.A7_LobbyAreaImports)()
     It replaces the part-built placeholders in each chapter wing (they carry an A7Asset attribute) with your
     imported models at the same position/size, sets Neon/Glass on the special parts, and keeps the door animations working.


UPDATE Oct 30 (textures uploaded)
  Your uploaded texture IDs are stored in ReplicatedStorage.A7_TextureIds.
  - The part-built wings already use them now through MaterialVariants (MaterialService > A7_Brass, A7_Stone ...).
  - When you import the FBX models and run  require(game.ServerStorage.A7_LobbyAreaImports)()
    each MeshPart automatically gets a SurfaceAppearance with the right Color/Normal/Roughness/Metalness maps.
    No manual texture setup needed.
  - Stone and MossyStone have no Roughness map uploaded (only the other three) - that's fine.
