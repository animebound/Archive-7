random.seed(52)
begin2(7,"FocalPlatform"); S="Stone"
T(lathe(S,[(0,0),(19.5,0),(19.5,.45),(18.6,.45),(18.6,.9),(17.7,.9),(17.7,1.35),(0,1.35)],v=96),"Steps")
# radial inlay: alternating marble/stone wedges between ring 3.5 and 15
n=24
for i in range(n):
    a0=2*math.pi*i/n; a1=2*math.pi*(i+1)/n; key="Marble" if i%2 else "Stone"
    vs=[];
    for r in(3.6,15.0):
        for a in np.linspace(a0,a1,5): vs.append((math.cos(a)*r,math.sin(a)*r))
    poly=vs[:5]+vs[5:][::-1]
    m=len(poly); v3=[(x,y,1.35) for x,y in poly]+[(x,y,1.45) for x,y in poly]
    fs=[tuple(range(m))[::-1],tuple(range(m,2*m))]+[(k,(k+1)%m,m+(k+1)%m,m+k) for k in range(m)]
    me=bpy.data.meshes.new("w"); me.from_pydata(v3,[],fs); me.update()
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new("w",me); bpy.context.scene.collection.objects.link(o); T(_fin(o,key,None,0,False),"Inlay")
def ringband(ri,ro,key,part,h=.16):
    T(lathe(key,[(ri,1.35),(ro,1.35),(ro,1.35+h),(ri,1.35+h),(ri,1.35)],v=96,cap=False),part)
SURF["Gold"]=((.4,.26,.06),(.85,.66,.25),(.2,.45),1,6,.05,.7,.2,.6)
ringband(15.0,15.8,"Gold","Rings"); ringband(9.2,9.6,"Gold","Rings"); ringband(3.0,3.6,"Gold","Rings")
ringband(15.8,17.7,S,"Rings",.1)
for i in range(8):
    a=2*math.pi*i/8; L=11.4; c=(math.cos(a)*(3.6+L/2),math.sin(a)*(3.6+L/2),1.53)
    T(box("Gold",(.25,L,.06),c,rot=(0,0,math.degrees(a)+90),bevel=0),"Rays")
    T(cyl("Gold",.6,.08,(math.cos(a)*9.4,math.sin(a)*9.4,1.55),v=4),"Rays")
# runes ring (small engraved plates) between 15.8-17.7
for i in range(36):
    a=2*math.pi*i/36; T(box("Gold",(.5,.12,.04),(math.cos(a)*16.75,math.sin(a)*16.75,1.47),rot=(0,0,math.degrees(a)+random.choice((0,45,90))),bevel=0),"Runes")
T(lathe("Core",[(2.95,1.35),(3.0,1.35),(3.0,1.52),(2.95,1.52),(2.95,1.35)],v=64,cap=False,emit=(1,.4,.12)),"CoreRing_Glow")
# damage: a broken step chunk + fragments
for i in range(10):
    a=random.uniform(2.1,2.8); r=random.uniform(18,21); s=random.uniform(.5,1.1)
    T(box(S,(s*1.4,s,s*.6),(math.cos(a)*r,math.sin(a)*r,s*.3),rot=(random.uniform(-8,8),random.uniform(-8,8),random.uniform(0,180)),bevel=.1),"Fragments")
parts=finish2(); tex=bake_asset(2048); R=export2(); R["tex"]=tex; view()
