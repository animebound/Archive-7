random.seed(7)
begin2(7,"Cannon_Archive")
barrel("BlackIron","Gold",(1,.25,.18))
# glowing cracks across barrel
for k in range(3):
    z=random.uniform(-1.5,2.5); a=random.uniform(-.5,.5)
    pts=[]
    for i in range(10):
        t=i/9; ang=a-1.2+t*2.4; zz=z+random.uniform(-.15,.15); r=rr(zz)+.005
        pts.append(tuple(W((math.sin(ang)*r,-math.cos(ang)*r,zz))))
    T(tube("Crack",pts,.035,v=5,emit=(1,.25,.15)),"Cracks_Glow")
# patch planks lashed with rusty straps + rope
for i in range(5):
    ang=-.8+i*.4; r=rr(.9)+.1
    T(seg("DeadWood",tuple(W((math.sin(ang)*r,-math.cos(ang)*r,-.1))),tuple(W((math.sin(ang)*r,-math.cos(ang)*r,1.9))),.1,v=6,sx=2.2),"Planks")
for z in(.1,1.7): band("RustIron","Straps",z,z+.18,.24)
for z in(.95,):
    r=rr(z)+.26
    for k in range(3):
        bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=.04,location=tuple(W((0,0,z+k*.09))),rotation=(math.radians(ELEV),0,0),major_segments=32,minor_segments=6); T(_fin(bpy.context.active_object,"Linen"),"Rope")
carriage("Wood","RustIron")
T(box("DeadWood",(.38,1.6,.9),(1.31,.5,1.3),bevel=.03),"Patches")
for z in(1.0,1.6): T(box("RustIron",(.06,1.9,.12),(1.52,.5,z),bevel=.01),"Patches")
wheel(-1.75,"Wood","Wood","RustIron","Gold",broken=(2,3,7),s=-1)
wheel(1.75,"DeadWood","DeadWood","RustIron","RustIron",plank=True,s=1)
R=done()
