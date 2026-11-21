import random; random.seed(12)
begin2(7,"ElectricCapsule"); St="Steel"; Bi="BlackIron"
def T(o,n): tag(o,n); return o
T(lathe(Bi,[(0,0),(2.4,0),(2.4,.25),(2.2,.35),(2.2,.6),(1.95,.7),(1.95,1.0),(0,1.0)],v=48),"Base")
T(lathe(St,[(1.75,1.0),(1.95,1.0),(1.95,1.35),(1.75,1.35),(1.75,1.0)],v=48,cap=False),"Base")
for i in range(16):
    a=2*math.pi*i/16; T(lathe(St,[(0,0),(.07,0),(.06,.04),(0,.07)],loc=(math.cos(a)*2.3,math.sin(a)*2.3,.25),v=8),"Base")
for i in range(4):
    a=math.pi/4+i*math.pi/2; ca,sa=math.cos(a),math.sin(a)
    T(box(St,(.5,.5,.5),(ca*2.15,sa*2.15,.75),rot=(0,0,math.degrees(a)),bevel=.05),"Base")
    T(tube("Rubber",[(ca*2.3,sa*2.3,.75),(ca*2.75,sa*2.75,.7),(ca*3.1,sa*3.1,.3),(ca*3.3,sa*3.3,.1)],.14,v=10),"Cables")
    T(box(St,(.25,.25,5.05),(ca*1.88,sa*1.88,1.35+2.525),rot=(0,0,math.degrees(a)),bevel=.04),"Clamps")
    for z in np.linspace(1.6,6.1,6): T(sphere(St,.06,(ca*1.76,sa*1.76,z),seg=8),"Clamps")
T(lathe("Glass",[(0,1.35),(1.6,1.35),(1.65,1.6),(1.65,5.3),(1.5,5.9),(1.15,6.25),(0,6.4)],v=48,alpha=.25),"Capsule_Glass")
T(lathe("Fluid",[(0,1.36),(1.55,1.36),(1.6,1.6),(1.6,4.9),(1.3,5.0),(0,5.05)],v=40,alpha=.45),"Fluid_Glass")
T(lathe(St,[(1.6,6.0),(1.85,6.0),(1.85,6.45),(1.2,6.75),(.5,6.95),(.25,7.0),(0,7.0)],v=48),"Cap")
T(lathe(Bi,[(1.85,5.95),(1.95,5.95),(1.95,6.15),(1.85,6.15),(1.85,5.95)],v=48,cap=False),"Cap")
T(lathe(St,[(0,7.0),(.12,7.0),(.08,7.8),(0,8.0)],v=12),"Cap")
for z in(7.3,7.55): 
    bpy.ops.mesh.primitive_torus_add(major_radius=.22,minor_radius=.04,location=(0,0,z),major_segments=16,minor_segments=6); T(_fin(bpy.context.active_object,"Copper"),"Cap")
# electrode rods
T(seg(St,(0,0,1.36),(0,0,2.75),.12,.05,v=10),"Electrodes"); T(seg(St,(0,0,4.85),(0,0,6.0),.05,.12,v=10),"Electrodes")
# core orb
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=.65,location=(0,0,3.8)); o=bpy.context.active_object
tx=bpy.data.textures.new("core",'CLOUDS'); tx.noise_scale=.25; m=o.modifiers.new("d","DISPLACE"); m.texture=tx; m.strength=.18
T(_fin(o,"Bolt",(.45,.85,1)),"Core_Glow")
for rx,ry in((70,0),(-30,50),(20,-60)):
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0,minor_radius=.035,location=(0,0,3.8),rotation=(math.radians(rx),math.radians(ry),0),major_segments=40,minor_segments=6)
    T(_fin(bpy.context.active_object,"Bolt",(.45,.85,1)),"Rings_Glow")
def bolt(p0,p1,n=9,j=.18):
    p0=Vector(p0);p1=Vector(p1); pts=[tuple(p0)]
    for k in range(1,n): pts.append(tuple(p0+(p1-p0)*(k/n)+Vector((random.uniform(-j,j),random.uniform(-j,j),random.uniform(-j,j)))))
    pts.append(tuple(p1)); return pts
for i in range(9):
    a=random.uniform(0,6.28); z=random.uniform(2.0,5.0)
    end=(math.cos(a)*1.55,math.sin(a)*1.55,z)
    pts=bolt((0,0,3.8),end)
    T(tube("Bolt",pts,.045,v=5,taper=.4,emit=(.6,.9,1)),"Arcs_Glow")
    mid=Vector(pts[4]); T(tube("Bolt",bolt(tuple(mid),tuple(mid+Vector((random.uniform(-.6,.6),random.uniform(-.6,.6),random.uniform(-.6,.6)))),5,.1),.025,v=4,taper=.3,emit=(.6,.9,1)),"Arcs_Glow")
for z in(2.75,4.85):
    T(tube("Bolt",bolt((0,0,z),(0,0,3.8+(.6 if z>4 else -.6)),5,.1),.05,v=5,emit=(.6,.9,1)),"Arcs_Glow")
parts=finish2(); tex=bake_asset(1024); R=export2(); R["tex"]=tex; view()
