random.seed(54)
begin2(7,"SealedDoor"); S="Stone"
OW=11.2; OH=17.0; ri=OW/2
# jamb blocks
for s in(-1,1):
    z=0; k=0
    while z<OH-.01:
        h=min(1.5,OH-z); w=2.8 if k%2==0 else 2.2
        T(box(S,(w,3.2 if k%2==0 else 3.0,h-.03),(s*(ri+w/2),-.1 if k%2==0 else 0,z+h/2),bevel=.08),"Frame"); z+=h; k+=1
arch_stones(S,0,OH,ri,ri+2.4,-1.6,1.5,17,part="Frame",pointed=.25)
T(box(S,(OW+6.2,3.6,.6),(0,0,.3),bevel=.08),"Frame") if False else None
# door planks (vertical, arched top clipped)
door_clip=raw_box((OW,2,OH),(0,0,OH/2))
cap=raw_cyl(ri,2,(0,0,OH),rot=(90,0,0),v=48); cap.scale=(1,1.25,1); bpy.context.view_layer.objects.active=cap; bpy.ops.object.select_all(action='DESELECT'); cap.select_set(True); bpy.ops.object.transform_apply(scale=True)
for v in cap.data.vertices: v.co.z=OH+(v.co.z-OH)*1.25 if v.co.z>OH else v.co.z
boolop(door_clip,cap,'UNION')
pl=[]; x=-ri
while x<ri-.01:
    w=min(random.uniform(.9,1.3),ri-x); pl.append(raw_box((w-.04,.6+random.uniform(-.03,.03),OH*1.4),(x+w/2,.5,OH*.7))); x+=w
bpy.ops.object.select_all(action='DESELECT')
for o in pl: o.select_set(True)
bpy.context.view_layer.objects.active=pl[0]; bpy.ops.object.join(); door=bpy.context.view_layer.objects.active
boolop(door,door_clip,'INTERSECT')
T(_fin(door,"Wood",None,0,False),"Door")
# strap hinges with curled ends + studs
for z in(3.0,9.0,15.0):
    T(box("BlackIron",(OW-.6,.18,.55),(0,.12,z),bevel=.03),"Ironwork")
    for s in(-1,1):
        T(sweep("BlackIron",[(s*(OW/2-.3)+s*.0,.1,z)]+[(s*(OW/2-.3)-s*(.5*math.cos(t)+.5),.1,z+.5*math.sin(t)) for t in np.linspace(0,1.6*math.pi,10)],.14,.14),"Ironwork")
    for k in range(10): T(sphere("BlackIron",.08,(-OW/2+.8+k*(OW-1.6)/9,.0,z),seg=8),"Ironwork")
# crossed boards
for ang in(36,-36):
    T(box("DeadWood",(1.0,.4,15.5),(0,-.25,9.0),rot=(0,ang,0),bevel=.04),"Boards")
    for t in(-6,0,6):
        p=Vector((math.sin(math.radians(ang))*t,-.5,9+math.cos(math.radians(ang))*t)); T(sphere("RustIron",.1,tuple(p),seg=8),"Boards")
# chains in X with padlock
for s in(-1,1):
    p0=Vector((-s*(ri-.3),-.6,2.0)); p1=Vector((s*(ri-.3),-.6,13.2)); d=p1-p0; n=int(d.length/.5)
    q=Vector((0,0,1)).rotation_difference(d.normalized())
    for i in range(n):
        if abs(i-n/2)<1.2: continue
        bpy.ops.mesh.primitive_torus_add(major_radius=.22,minor_radius=.07,location=(0,0,0),major_segments=12,minor_segments=6); o=bpy.context.active_object
        o.data.transform(Matrix.Diagonal((1,1,1.6,1))); o.data.transform(Matrix.Rotation(math.radians(90),4,'X')); o.data.transform(Matrix.Rotation(math.radians(90*(i%2)),4,'Z'))
        o.data.transform(q.to_matrix().to_4x4()); o.location=p0+d*((i+.5)/n); T(_fin(o,"RustIron"),"Chains")
T(box("RustIron",(1.5,.6,1.7),(0,-.95,8.3),bevel=.12),"Padlock")
bpy.ops.mesh.primitive_torus_add(major_radius=.55,minor_radius=.14,location=(0,-.95,9.2),rotation=(math.radians(90),0,0),major_segments=20,minor_segments=8); T(_fin(bpy.context.active_object,"RustIron"),"Padlock")
T(cyl("Rubber",.12,.1,(0,-1.27,8.1),rot=(90,0,0),v=10),"Padlock")
# glowing seal: concentric rings + rune ticks + inner star
SZ=15.4
for rr_,w in((2.2,.14),(1.85,.08)):
    T(sweep("Seal",[(math.cos(a)*rr_,-.42,SZ+math.sin(a)*rr_) for a in np.linspace(0,2*math.pi,64)[:-1]],w,.06,closed=True,emit=(1,.15,.1)),"Seal_Glow")
for i in range(24):
    a=2*math.pi*i/24; T(box("Seal",(.07,.06,.28 if i%2 else .18),(math.cos(a)*2.02,-.42,SZ+math.sin(a)*2.02),rot=(0,-math.degrees(a)+90,0),emit=(1,.15,.1),bevel=0),"Seal_Glow")
T(sweep("Seal",[(math.cos(a)*.75,-.42,SZ+math.sin(a)*.45) for a in np.linspace(0,2*math.pi,40)[:-1]],.09,.06,closed=True,emit=(1,.15,.1)),"Seal_Glow")
T(sphere("Seal",.22,(0,-.42,SZ),(1,.4,1),seg=12,emit=(1,.15,.1)),"Seal_Glow")
for k in range(4):
    a=k*math.pi/2+math.pi/4; T(box("Seal",(.08,.06,1.0),(math.cos(a)*1.3,-.42,SZ+math.sin(a)*1.3),rot=(0,-math.degrees(a)+90,0),emit=(1,.15,.1),bevel=0),"Seal_Glow")
parts=finish2(); tex=bake_asset(2048); R=export2(); R["tex"]=tex; view()
