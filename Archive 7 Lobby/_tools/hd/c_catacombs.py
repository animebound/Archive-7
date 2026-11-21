random.seed(6)
begin2(7,"Cannon_Catacombs")
barrel("Bone","Bone",(.95,.85,.55),cascabel=False)
for z in np.linspace(-2.0,3.3,8):
    r=rr(z)
    bpy.ops.mesh.primitive_torus_add(major_radius=r+.03,minor_radius=.07,location=tuple(W((0,0,z))),rotation=(math.radians(ELEV),0,0),major_segments=32,minor_segments=6); T(_fin(bpy.context.active_object,"Bone"),"Ribs")
for z in np.linspace(-2.2,3.6,16):
    r=rr(z); T(sphere("Bone",.11,tuple(W((0,-(r+.04),z))),(1,1.4,.9),seg=8),"Spine")
sk=[raw_sphere(1,(0,.05,.1),(.29,.36,.31),seg=20,ring=10),raw_sphere(1,(0,-.15,-.05),(.25,.2,.22),seg=20,ring=10),raw_sphere(1,(0,-.22,-.24),(.17,.15,.11),seg=14,ring=7)]
o=sculpt(sk,.02,3)
for s in(-1,1): boolop(o,raw_sphere(1,(s*.115,-.36,-.03),(.085,.13,.075),seg=12,ring=6))
o.data.transform(Matrix.Scale(1.6,4)); o.data.transform(Matrix.Rotation(math.radians(180),4,'Z'))
o.data.transform(Matrix.Rotation(math.radians(ELEV-90),4,'X'))
o.data.transform(Matrix.Translation(W((0,0,-2.85)))); T(_fin(o,"Bone"),"Skull")
for s in(-1,1): T(sphere("Fire",.07,tuple(W((s*.19,.0,-3.4))+Vector((0,.25,0))),seg=8,emit=(.95,.85,.55)),"Eyes_Glow")
carriage("Bone","Bone",bolts=False)
for s in(-1,1):
    T(bone("Bone",(s*1.2,-1.6,1.2),(s*1.2,3.6,.3),.12,.22,.2),"Femurs")
    x=s*1.75
    T(lathe("Bone",[(1.38,-.15),(1.55,-.17),(1.55,.17),(1.38,.15),(1.38,-.15)],loc=(x,-.6,1.55),rot=(0,90,0),v=48,cap=False),"Wheels")
    for i in range(10):
        a=2*math.pi*i/10; ca,sa=math.cos(a),math.sin(a)
        T(bone("Bone",(x,-.6+ca*.3,1.55+sa*.3),(x,-.6+ca*1.4,1.55+sa*1.4),.05,.1,.1,v=8),"Wheels")
    T(sphere("Bone",.4,(x,-.6,1.55),(1,1,1),seg=14),"Hubs")
    T(seg("Bone",(s*1.12,-.6,1.55),(s*1.4,-.6,1.55),.12,v=10),"Axle")
T(seg("Bone",(-.76,-.6,1.55),(.76,-.6,1.55),.12,v=10),"Axle")
R=done()
