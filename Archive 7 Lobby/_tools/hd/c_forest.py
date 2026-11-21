random.seed(3)
begin2(7,"Cannon_Forest")
b=bl("Bark",BPROF,"Barrel",40)
tx=bpy.data.textures.new("bk",'STUCCI'); tx.noise_scale=.25
m=b.modifiers.new("ss","SUBSURF"); m.levels=1; m2=b.modifiers.new("d","DISPLACE"); m2.texture=tx; m2.strength=.06
for z0,z1 in((-2.3,-2.18),(3.72,3.98)): band("Moss","Rings",z0,z1,.06)
bl("Fire",[(0,3.42),(.31,3.42),(.31,3.46),(0,3.46)],"Muzzle_Glow",24,emit=(.5,1,.35))
for s in(-1,1): T(seg("DeadWood",tuple(W((s*.62,0,0))),tuple(W((s*.98,0,0))),.24,v=16),"Trunnions")
for k in range(4):
    ph=k*math.pi/2; pts=[]
    for i in range(30):
        t=i/29; z=lerp(-2.4,3.7,t); a=ph+t*2.3*math.pi; r=rr(z)+.08
        pts.append(tuple(W((math.cos(a)*r,math.sin(a)*r,z))))
    T(tube("Bark",pts,.11,v=8,taper=.4),"Roots")
for i in range(8):
    z=random.uniform(-2,3.5); a=random.uniform(0,6.28); r=rr(z)
    T(sphere("Moss",.22,tuple(W((math.cos(a)*r,math.sin(a)*r,z))),(1.4,1.4,.5),seg=10),"Moss")
# root carriage: gnarled cheeks
for s in(-1,1):
    x0,x1=(.76,1.12) if s>0 else (-1.12,-.76)
    c=prism_x("DeadWood",CHEEK,x0,x1); m=c.modifiers.new("ss","SUBSURF"); m.levels=2
    tx2=bpy.data.textures.new("ck",'CLOUDS'); tx2.noise_scale=.4; d=c.modifiers.new("d","DISPLACE"); d.texture=tx2; d.strength=.12
    T(c,"Carriage")
    for k in range(3):
        y0=1.3+k*.7; zt=1.95-(y0-1.0)/2.7*1.4-.25
        T(tube("Bark",[(s*1.1,y0,zt),(s*1.4,y0+.3,zt*.5),(s*1.65,y0+.6,.04)],.11,v=8,taper=.35),"Roots")
for y,z0,z1 in((-1.45,1.15,2.0),(1.9,.75,1.45),(3.3,.05,.6)): T(box("DeadWood",(1.52,.45,z1-z0),(0,y,(z0+z1)/2),bevel=.05),"Carriage")
T(seg("DeadWood",(-1.35,-.6,1.55),(1.35,-.6,1.55),.14,v=12),"Axle")
# log-slice wheels
for s in(-1,1):
    x=s*1.75
    T(lathe("Wood",[(0,-.16),(1.45,-.16),(1.45,.16),(0,.16)],loc=(x,-.6,1.55),rot=(0,90,0),v=40),"Wheels")
    T(lathe("Bark",[(1.44,-.18),(1.56,-.18),(1.56,.18),(1.44,.18),(1.44,-.18)],loc=(x,-.6,1.55),rot=(0,90,0),v=40,cap=False),"Wheels")
    for rr_ in(.4,.75,1.1): 
        bpy.ops.mesh.primitive_torus_add(major_radius=rr_,minor_radius=.02,location=(x+s*.165,-.6,1.55),rotation=(0,math.radians(90),0),major_segments=40,minor_segments=4); T(_fin(bpy.context.active_object,"Bark"),"Wheels")
    T(lathe("DeadWood",[(0,-.3),(.22,-.3),(.22,.3),(0,.3)],loc=(x,-.6,1.55),rot=(0,90,0),v=14),"Hubs")
R=done()
