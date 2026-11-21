random.seed(55)
begin2(7,"CeilingBreach"); S="Stone"
R_=11.0
slab=raw_box((40,40,3.0),(0,0,1.5))
hole=raw_cyl(R_,8,(0,0,1.5),v=40)
sub=hole.modifiers.new("s","SUBSURF"); sub.levels=2; sub.subdivision_type='SIMPLE'
tx=bpy.data.textures.new("hb",'CLOUDS'); tx.noise_scale=2.5; dm=hole.modifiers.new("d","DISPLACE"); dm.texture=tx; dm.strength=3.0
bpy.context.view_layer.objects.active=hole
for m in list(hole.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
boolop(slab,hole)
T(_fin(slab,S,None,0,False),"Ceiling")
# coffer beams on the underside
for k in range(-2,3):
    for axis in(0,1):
        L=40; c=(k*8,0,-.4) if axis==0 else (0,k*8,-.4)
        o=box(S,(1.2,L,.8) if axis==0 else (L,1.2,.8),c,bevel=.06)
        cut=raw_cyl(R_+1.0,6,(0,0,0),v=40); boolop(o,cut); T(o,"Beams")
# jagged hanging chunks around rim (displaced, stalactite-like)
for i in range(18):
    a=2*math.pi*i/18+random.uniform(-.1,.1); r=R_+random.uniform(.5,2.5)
    bpy.ops.mesh.primitive_cone_add(vertices=7,radius1=random.uniform(.8,1.6),radius2=.1,depth=random.uniform(1.5,4),location=(math.cos(a)*r,math.sin(a)*r,-1.0),rotation=(math.radians(180+random.uniform(-15,15)),math.radians(random.uniform(-15,15)),0))
    o=bpy.context.active_object; m=o.modifiers.new("d","DISPLACE"); m.texture=tx; m.strength=.3; bpy.ops.object.modifier_apply(modifier="d")
    mx=max((o.matrix_world@v.co).z for v in o.data.vertices); o.location.z+=-.05-mx+.0
    T(_fin(o,S),"Rim")
for i in range(7):
    a=random.uniform(0,6.28); r=random.uniform(R_-1,R_+1.5); L=random.uniform(4,10)
    T(tube("RustIron",[(math.cos(a)*r,math.sin(a)*r,0),(math.cos(a)*(r-1),math.sin(a)*(r-1),-L*.5),(math.cos(a)*(r-1.8),math.sin(a)*(r-1.8)+random.uniform(-1,1),-L)],.16,v=6,taper=.7),"Rebar")
for i in range(3):
    a=i*2.1+.3; r=R_+1
    T(sweep("Wood",[(math.cos(a)*r,math.sin(a)*r,-.3),(math.cos(a)*(r-4),math.sin(a)*(r-4),-3.5),(math.cos(a)*(r-6.5),math.sin(a)*(r-6.5),-7.5)],1.0,.8),"Beams")
def chain(p0,L):
    n=int(L/.55)
    for i in range(n):
        bpy.ops.mesh.primitive_torus_add(major_radius=.24,minor_radius=.07,location=(p0[0],p0[1],p0[2]-(i+.5)*.55),major_segments=12,minor_segments=6)
        o=bpy.context.active_object; o.data.transform(Matrix.Diagonal((1,1,1.6,1))); o.data.transform(Matrix.Rotation(math.radians(90),4,'X')); o.rotation_euler=(0,0,math.radians(90*(i%2)))
        T(_fin(o,"RustIron"),"Chains")
    T(lathe("RustIron",[(0,0),(.1,0),(.1,.6),(.35,.9),(.2,1.2),(0,1.25)],loc=(p0[0],p0[1],p0[2]-n*.55-1.2),v=8),"Chains")
for (x,y,L) in((-14,6,9),(15,-5,13),(5,16,7),(-6,-15,15),(17,9,10)): chain((x,y,0),L)
T(lathe("Shaft",[(R_-1.5,-.2),(R_+3.0,-34)],v=48,alpha=.1,cap=False),"LightShaft_Glass")
parts=finish2(); tex=bake_asset(2048); R=export2(); R["tex"]=tex; view()
