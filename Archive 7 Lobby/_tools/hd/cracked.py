import random; random.seed(31)
begin2(7,"CrackedGround")
def T(o,n): tag(o,n); return o
tilep=os.path.join(chdir(7,"Textures"),"A7_StoneTileFloor_BaseColor.png")
mt=bpy.data.materials.get("M_TileDecal")
if mt: bpy.data.materials.remove(mt)
mt=bpy.data.materials.new("M_TileDecal"); mt.use_nodes=True; nt=mt.node_tree; b=nt.nodes["Principled BSDF"]
tn=nt.nodes.new("ShaderNodeTexImage"); tn.image=bpy.data.images.load(tilep,check_existing=True); nt.links.new(tn.outputs[0],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=.85
TS=12.0  # studs per texture repeat
def planar(o):
    me=o.data; uv=me.uv_layers.get("UVMap") or me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        n=poly.normal
        for li,vi in zip(poly.loop_indices,poly.vertices):
            co=o.matrix_world@me.vertices[vi].co
            if abs(n.z)>.6: uv.data[li].uv=(co.x/TS,co.y/TS)
            elif abs(n.x)>abs(n.y): uv.data[li].uv=(co.y/TS,co.z/TS)
            else: uv.data[li].uv=(co.x/TS,co.z/TS)
    o.data.materials.clear(); o.data.materials.append(mt); return o
H_=24; THK=3.0
# jagged crack polygon (main split + branches)
def crackline(y0,y1,n,amp,w0,wmax):
    left=[];right=[]
    for i in range(n+1):
        t=i/n; y=lerp(y0,y1,t); x=4*math.sin(y*.15)+2*math.sin(y*.41+1)
        w=w0+wmax*math.exp(-((t-.5)/.22)**2)
        left.append((x-w/2+random.uniform(-amp,amp),y)); right.append((x+w/2+random.uniform(-amp,amp),y))
    return left,right
L_,R_=crackline(-H_-1,H_+1,60,.35,.4,7.5)
crack=L_+R_[::-1]
def prism(poly,z0,z1):
    ar=sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly)))
    if ar<0: poly=poly[::-1]
    m=len(poly); vs=[(x,y,z0) for x,y in poly]+[(x,y,z1) for x,y in poly]
    fs=[tuple(range(m))[::-1],tuple(range(m,2*m))]+[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)]
    me=bpy.data.meshes.new("p"); me.from_pydata(vs,[],fs); me.update()
    o=bpy.data.objects.new("p",me); bpy.context.scene.collection.objects.link(o); return o
floor=raw_box((2*H_,2*H_,THK),(0,0,-THK/2))
c=prism(crack,-THK-1,1); boolop(floor,c)
# branch cracks (narrow grooves)
for (x0,y0,ang,L) in((3,-2,35,10),(-2,5,200,9),(5,8,-20,7),(-4,-9,160,8)):
    pts=[];w=.9
    for k in range(9):
        t=k/8; pts.append((x0+math.cos(math.radians(ang))*L*t+random.uniform(-.3,.3),y0+math.sin(math.radians(ang))*L*t+random.uniform(-.3,.3)))
    l=[(x-w*(1-k/8)/2,y) for k,(x,y) in enumerate(pts)]; r=[(x+w*(1-k/8)/2+.05,y) for k,(x,y) in enumerate(pts)]
    g=prism(l+r[::-1],-.6,1); boolop(floor,g)
T(planar(_fin(floor,"Stone",None,0,False)),"Floor_Decal")
# raised broken tile shards tilted up along crack edges (also tile decal)
for arr,sg in((L_,-1),(R_,1)):
    for i in range(3,57,3):
        x,y=arr[i]; 
        if abs(y)>14: continue
        sx=random.uniform(1.5,2.8); sy=random.uniform(1.6,3.0)
        sh=raw_box((sx,sy,.6),(x+sg*(sx/2-.3),y,.0))
        sh.rotation_euler=(math.radians(random.uniform(-6,6)),math.radians(sg*-random.uniform(8,22)),math.radians(random.uniform(-10,10)))
        bpy.context.view_layer.objects.active=sh; bpy.ops.object.select_all(action='DESELECT'); sh.select_set(True); bpy.ops.object.transform_apply(rotation=True)
        mn=min(v.co.z for v in sh.data.vertices); sh.location.z=-mn-.3
        bpy.ops.object.transform_apply(location=True)
        md=sh.modifiers.new("b","BEVEL"); md.width=.08; md.segments=2; bpy.ops.object.modifier_apply(modifier="b")
        T(planar(_fin(sh,"Stone",None,0,False)),"Shards_Decal")
# rocky crack walls (displaced) and bottom
wall=prism([(x+.25,y) for x,y in L_]+[(x-.25,y) for x,y in R_[::-1]],-7,-THK+.05)
m=wall.modifiers.new("r","REMESH"); m.mode='VOXEL'; m.voxel_size=.35
tx=bpy.data.textures.new("cw",'CLOUDS'); tx.noise_scale=1.2; d=wall.modifiers.new("d","DISPLACE"); d.texture=tx; d.strength=.8
bpy.context.view_layer.objects.active=wall
for md in list(wall.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
ch=prism([(x+1.1+random.uniform(0,.4),y) for x,y in L_[6:55]]+[(x-1.1-random.uniform(0,.4),y) for x,y in R_[6:55][::-1]],-6.05,0)
boolop(wall,ch)
T(_fin(wall,"Stone",None,0,True),"Depths")
inner=[(x+wd,y) for (x,y),wd in zip(L_,[1.2]*len(L_))]
lava=prism([(x+1.2,y) for x,y in L_[8:53]]+[(x-1.2,y) for x,y in R_[8:53][::-1]],-6.2,-6.0)
T(_fin(lava,"Lava",(1,.3,.08)),"Lava_Glow")
def rock(c,s,seed):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1,location=c); o=bpy.context.active_object
    o.scale=s; bpy.ops.object.transform_apply(scale=True)
    tx=bpy.data.textures.new(f"rk{seed}",'VORONOI'); tx.noise_scale=.7; m=o.modifiers.new("d","DISPLACE"); m.texture=tx; m.strength=-.5*min(s)
    bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier="d"); return o
for i in range(16):
    y=random.uniform(-12,12); t=(y+H_+1)/(2*H_+2); k=int(t*60)
    x=(L_[k][0]+R_[k][0])/2+random.uniform(-1,1); s=random.uniform(.5,1.3)
    T(_fin(rock((x,y,-5.6+s*.6),(s*1.2,s,s*.8),i),"Stone"),"Debris")
parts=finish2(); tex=bake_asset(2048); R=export2(); R["tex"]=tex+["A7_StoneTileFloor_BaseColor.png (Floor/Shards)"]; view()
