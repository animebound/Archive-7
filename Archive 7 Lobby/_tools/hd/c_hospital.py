random.seed(2)
begin2(7,"Cannon_Hospital")
barrel("PaintWhite","Steel",(.4,1,.6),cascabel=False)
# syringe plunger at breech
T(bl("Steel",[(0,-2.42),(.1,-2.42),(.1,-3.4),(.0,-3.41)],"Plunger",12),"Plunger")
T(bl("Steel",[(0,-3.4),(.45,-3.4),(.45,-3.5),(0,-3.5)],"Plunger",24),"Plunger")
# red crosses on both barrel sides (raised plates hugging surface)
for s in(-1,1):
    for zc in(-1.6,1.4):
        r=rr(zc)
        T(box("PaintRed",(.08,.22,.75),tuple(W((s*(r+.0),0,zc))),rot=(ELEV-90+90,0,0),bevel=.01),"Crosses")
        T(box("PaintRed",(.08,.75,.22),tuple(W((s*(r+.0),0,zc))),rot=(ELEV-90+90,0,0),bevel=.01),"Crosses")
    # cross badge on carriage cheeks
    T(lathe("PaintWhite",[(0,0),(.42,0),(.42,.04),(0,.05)],loc=(s*1.12,.9,1.25),rot=(0,s*90,0),v=24),"Crosses")
    T(box("PaintRed",(.03,.16,.55),(s*1.17,.9,1.25),bevel=0),"Crosses"); T(box("PaintRed",(.03,.55,.16),(s*1.17,.9,1.25),bevel=0),"Crosses")
# measurement ticks along barrel top (syringe gradations)
for i in range(12):
    z=-.8+i*.28; r=rr(z); T(box("Rubber",(.05 if i%3 else .1,.02,.02),tuple(W((0,-(r+.0),z))),rot=(ELEV,0,0),bevel=0),"Crosses")
carriage("PaintWhite","Steel")
for s in(-1,1):
    wheel(s*1.75,"Steel","Steel","Rubber","Steel",thin=True,s=s)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.3,minor_radius=.04,location=(s*2.02,-.6,1.55),rotation=(0,math.radians(90),0),major_segments=48,minor_segments=8)
    T(_fin(bpy.context.active_object,"Steel"),"Wheels")
    for i in range(6):
        a=2*math.pi*i/6; T(seg("Steel",(s*1.92,-.6+math.cos(a)*1.3,1.55+math.sin(a)*1.3),(s*1.98,-.6+math.cos(a)*1.3,1.55+math.sin(a)*1.3),.03,v=6),"Wheels")
R=done()
