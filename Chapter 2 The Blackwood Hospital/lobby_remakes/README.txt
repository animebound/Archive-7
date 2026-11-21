ARCHIVE 7 - CHAPTER 2 LOBBY REMAKES

11 props for the hospital lobby, each as its own FBX plus a baked 1024px PBR atlas.

ASSETS (FBX/A7_<Name>.fbx, textures in Textures/)
 BiohazardBin   red plastic bin with pedal and biohazard label
 WaitingChairs  4-seat bench, rusty (peeling blue paint, rusty frame)
 Wheelchair     rusty
 IVStandBag     rusty stand with bag, fluid and tube
 HospitalBed    rusty frame, dirty mattress, pillows, smiley stickers on the footboard
 Radiator       cast-iron column radiator, peeling white paint and rust
 Trolley        3-tier trolley, rusty
 Sink           wall-mounted basin with clinical lever mixer (wall plane = back of the model)
 DoubleDoor     frame + two leaves + glass, hinge empties like the Medical_Doors set
 Curtains       pleated hospital curtain on a curved ceiling track
 SingleDoor     patient-room door: frame + one hinged leaf + glass, Leaf_Hinge empty on the hinge edge
                (made to replace the three old single patient doors; scale it about 1.3x in Studio to fit)

IMPORT
 Scale Unit = Studs, Merge Meshes = Off, rig = none (same as Medical_Doors).
 Models are about 4.2 studs per metre, matching the door scale (door about 9 studs tall).
 Origin is at floor level in the centre of each prop. The sink origin is at floor level
 below the basin (rim at about 3.4 studs high, tap about 4.1).

TEXTURES (one atlas per asset, 1024px)
 A7_<Name>_BaseColor.png  -> SurfaceAppearance ColorMap
 A7_<Name>_Normal.png     -> NormalMap
 A7_<Name>_Roughness.png  -> RoughnessMap
 A7_<Name>_Metalness.png  -> MetalnessMap

PART NAMES
 *_Opaque       uses the asset atlas
 *_Transparent  (door glass, IV bag/tube and fluid) no texture: set Transparency about 0.35 to 0.7 and
                CanCollide off. They keep their own simple material colour.
 DoubleDoor: LeftLeaf_Hinge / RightLeaf_Hinge empties sit on the outer vertical edge of each leaf,
 hinge axis is local Y, the Frame is fixed. Rotate only the hinge and its children.

SOURCE
 Lobby_Remakes_Source.blend has the models with their procedural rust materials and the unwrapped UVs.
 Previews/ has two overview renders of the exported FBX files.
 No scripts, rigs or colliders included. Use simple invisible box colliders, not PreciseConvexDecomposition.
