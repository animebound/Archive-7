CHAPTER 1 - BLACKWELL MANOR - BLENDER ASSETS
=============================================
Scale: 1 Blender unit = 1 stud. Every model sits on its base at the origin, front facing Blender -Y.
Part names end in __Material (e.g. GrandPiano_Covered__DustSheet). Leave the names as they are:
the placer script in Studio uses them to set Roblox materials/colours and to rig the doors.

FOLDERS
  Hero/       chandelier, grand piano (dust sheet), four-poster bed, clawfoot tub, grandfather clock (3:00), riveted front door
  Furniture/  everything else for the rooms
  Exterior/   dead oaks A/B/C, thorny bushes A/B, iron fence section, iron gate
  Chapter1_Assets.blend   all source models (scene "Chapter1_Assets") if you want to tweak anything

HOW TO IMPORT (Studio, Chapter 1 place)
  1. Make a Folder: Workspace > Chapter1 > Imported
  2. Import every .fbx (3D Importer one by one, or Asset Manager > Bulk Import).
     - Upload under your group (LanternFall Studios).
     - File Dimensions: Studs.  Keep the model names (= file names).
  3. Drop all imported models into Workspace.Chapter1.Imported (position doesn't matter).
  4. Tell Claude "imported" - or run this in the Command Bar yourself:
        require(game.ServerStorage.Chapter1_PlaceImports)()
     It snaps every model onto the orange AssetSpots (correct size/rotation), sets materials,
     rigs the front doors / gate / interior doors with Motor6D hinges for animation,
     tags the rocking chair so it rocks, then removes the orange spots.

LUXURY SET (Oct 24) - Luxury/  (27 props for the room dressing)
  Bookcase_Tall, ConsoleTable_Marble, Mirror_Gilded, Painting_Gilded, Bust_Pedestal, Urn_Large,
  Sideboard_Buffet, ChinaCabinet, FloorCandelabra, Chandelier_Crystal, Armchair_Wingback, Chaise_Lounge,
  Gramophone, Globe_Stand, CoatRack, UmbrellaStand, Bench_Velvet, RoundTable_Pedestal, CoffeeTable,
  SideTable_Lamp, FoldingScreen, RockingHorse, Dollhouse, PotRack_Hanging, Barrel, Crate, Curtains_Drape
  Same rules as above (Studs, keep names, drop into Workspace.Chapter1.Imported).
  The orange spots for them are already placed in every room (ServerStorage.Chapter1_Dressing made them).
  After importing, run:  require(game.ServerStorage.Chapter1_PlaceImports)()
  Candles/lamps/chandeliers light themselves (parts ending __LightMarker become flickering lights).
  Source models: Chapter1_Assets.blend, collection "C1_Luxury".


ITEMS v2 (Oct 25) - Items/  (realistic remakes, 11 files)
  Item_Candle, Item_Flashlight, Item_Camcorder, Item_Batteries, Item_Bandage, Item_Fuse,
  Item_Crowbar, Item_Hammer (new), Item_FrontDoorKey (new), Item_RedKey, Item_SkeletonKey
  Import the same way (3D Importer, File Dimensions: Studs, upload under LanternFall Studios, keep names).
  Each file = a Model of a few MeshParts named Item_<Name>__<Material>; the suffix says what to colour it.
  The model origin is the grip/hold point (candle, batteries, bandage: bottom centre).
  Old versions: Items/_old_v1/ and collection C1_Items_OLD in Chapter1_Assets.blend (hidden).
  Source models: Chapter1_Assets.blend, collection "C1_Items".


REMAKES (Oct 25) - Remakes/  (5 files, same bounding boxes as the in-game versions = 1:1 swaps)
  Barrel (3.38 x 4.52 x 3.38), SteamerTrunk (treasure chest, 6.65 x 4.32 x 3.73), Bookcase_Tall (no books, same
  shelf heights 4.75/7.57/10.42/13.27, lower doors meet in the middle), Armchair_Wingback (tufted leather wingback,
  6.48 x 9.37 x 5.97), PendantLight (Edison bulb, 2.2 x 9.1 x 2.2, cord is its own part so it can be shortened).
  Import: 3D Importer, File Dimensions: Studs, upload under LanternFall Studios, keep names.
  Source: Chapter1_Assets.blend, collection "C1_Remakes_Oct25". Old blend objects renamed OLD_*.
