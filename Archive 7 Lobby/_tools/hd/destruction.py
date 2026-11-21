import random; random.seed(41); rng=np.random.default_rng(41)
begin2(7,"OutsideDestruction")
def T(o,n): tag(o,n); return o
fol=chdir(7,"Textures")
# --- brush-stroke streak texture (red energy core, heavy black ink edges, dry-brush streaks)
W,Hh=2048,512
u=np.linspace(0,1,W)[None,:]; v=np.linspace(-1,1,Hh)[:,None]
taper=np.clip((1-u)**.6*1.0,0,1)*np.clip(u*12,0,1)
edge_n=noise(2048,1.2,7,1,1)[:Hh,:]*0+np.zeros((Hh,W))
streak=np.repeat(noise(512,1.0,9,1,1)[:,0:1],1,axis=1)  # per-row variation
streak=np.interp(np.linspace(0,1,Hh),np.linspace(0,1,512),noise(512,1.4,9)[:,5])[:,None]
rag=np.interp(np.linspace(0,1,W),np.linspace(0,1,2048),noise(2048,1.3,13)[7,:])[None,:]
halfw=(.85+.25*(rag-.5))*np.clip((1-u)**.35,0,1)*np.clip(u*10,0,1)+.06
d=np.abs(v)/np.maximum(halfw,1e-3)
dry=(streak>.35+.3*u)
alpha=np.clip((1.02-d)*10,0,1)*np.where((d>.82)&~dry,.35,1)
core=np.clip(1-d/.3,0,1)**1.2*taper
inkband=np.clip((d-.48)/.14,0,1)
col=np.zeros((Hh,W,3)); red=np.array([.95,.05,.04]); hot=np.array([1,.55,.4]); ink=np.array([.01,.0,.0])
col=red[None,None,:]*(1-inkband[...,None])+ink[None,None,:]*inkband[...,None]
col=col*(1-core[...,None])+hot[None,None,:]*core[...,None]
rgba=np.zeros((Hh,W,4),np.float32); rgba[...,:3]=col; rgba[...,3]=alpha
pad=np.zeros((W,W,4),np.float32); pad[:Hh]=rgba
# dust puff in the remaining area (rows 512..2047): 3 puffs
for k in range(3):
    n=noise(512,1.6,20+k); yy,xx=np.mgrid[-1:1:512j,-1:1:512j]; r=np.sqrt(xx**2+yy**2)
    a=np.clip((1-r)*1.6,0,1)*np.clip(n*1.6-.3,0,1)*.85
    blk=np.zeros((512,512,4),np.float32); blk[...,0]=.42;blk[...,1]=.37;blk[...,2]=.31; blk[...,3]=a
    pad[512+k*512:1024+k*512,0:512]=blk
save_rgba(pad,os.path.join(fol,"OutsideDestruction_Decal.png"))
md=bpy.data.materials.get("M_DestructionDecal")
if md: bpy.data.materials.remove(md)
md=bpy.data.materials.new("M_DestructionDecal"); md.use_nodes=True; nt=md.node_tree; b=nt.nodes["Principled BSDF"]
tn=nt.nodes.new("ShaderNodeTexImage"); tn.image=bpy.data.images.load(os.path.join(fol,"OutsideDestruction_Decal.png"),check_existing=False)
nt.links.new(tn.outputs[0],b.inputs["Base Color"]); nt.links.new(tn.outputs[1],b.inputs["Alpha"]); nt.links.new(tn.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=.35
def ribbon(pts,w0,w1,z,uv_v=(0,.25),part="Streaks_Decal",lift=None):
    n=len(pts); vs=[];us=[];fs=[]
    for i,p in enumerate(pts):
        p=np.array(p); d=np.array(pts[min(i+1,n-1)])-np.array(pts[max(i-1,0)]); d/=np.linalg.norm(d)+1e-9; nr=np.array([-d[1],d[0]])
        w=lerp(w0,w1,i/(n-1)); zz=z+(lift(i/(n-1)) if lift else 0)
        vs+= [(*(p+nr*w/2),zz),(*(p-nr*w/2),zz)]; t=i/(n-1); us+=[(t,uv_v[1]),(t,uv_v[0])]
    for i in range(n-1): fs.append((2*i,2*i+2,2*i+3,2*i+1))
    me=bpy.data.meshes.new("rb"); me.from_pydata(vs,[],fs); me.update()
    uv=me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for li,vi in zip(poly.loop_indices,poly.vertices): uv.data[li].uv=us[vi]
    o=bpy.data.objects.new("rb",me); CUR["coll"].objects.link(o); o.data.materials.append(md); o["a7key"]="Decal"; return T(o,part)
# stomp: 8 sweeping streaks radiating from impact, slight arcs; plus energy cores (neon) on the main ones
for k in range(8):
    a=k*2*math.pi/8+random.uniform(-.2,.2); L=random.uniform(24,40); cv=random.uniform(-.45,.45)
    pts=[(math.cos(a+cv*t)*(2.5+t*L),math.sin(a+cv*t)*(2.5+t*L)) for t in np.linspace(0,1,40)]
    ribbon(pts,random.uniform(4,6.5),random.uniform(1.2,2.2),.06+k*.004)
    if k%2==0:
        core=[(x,y,.2) for x,y in pts[:28]]
        T(tube("RedCore",core,.18,v=6,taper=.1,emit=(1,.12,.08)),"EnergyTrails_Glow")
# impact splat (ink ring)
pts=[(math.cos(a)*7,math.sin(a)*7) for a in np.linspace(0,2*math.pi,60)]
ribbon(pts,2.5,2.5,.1,uv_v=(0,.25))
bpy.ops.mesh.primitive_torus_add(major_radius=7,minor_radius=.16,location=(0,0,.22),major_segments=60,minor_segments=6); T(_fin(bpy.context.active_object,"RedCore",(1,.12,.08)),"EnergyTrails_Glow")
# uprooted floor slabs (jagged broken edges) tilted out of ground with dirt
for i in range(12):
    a=random.uniform(0,2*math.pi); r=random.uniform(7,24); x,y=math.cos(a)*r,math.sin(a)*r
    w=random.uniform(3,5.5); dd=random.uniform(2.5,4.5); th=random.uniform(.7,1.0)
    sl=raw_box((w,dd,th),(0,0,0))
    cut=raw_box((w*1.4,dd,th*3),(w*.2,dd*.55,0)); cut.rotation_euler=(0,0,math.radians(random.uniform(-25,25)))
    bpy.context.view_layer.objects.active=cut; bpy.ops.object.select_all(action='DESELECT'); cut.select_set(True); bpy.ops.object.transform_apply(rotation=True)
    m=cut.modifiers.new("ss","SUBSURF"); m.levels=3; m.subdivision_type='SIMPLE'
    tx=bpy.data.textures.new(f"jc{i}",'CLOUDS'); tx.noise_scale=.35; m2=cut.modifiers.new("d","DISPLACE"); m2.texture=tx; m2.strength=.8
    for mm in list(cut.modifiers): bpy.ops.object.modifier_apply(modifier=mm.name)
    boolop(sl,cut)
    md_=sl.modifiers.new("b","BEVEL"); md_.width=.05; bpy.context.view_layer.objects.active=sl; bpy.ops.object.modifier_apply(modifier="b")
    tilt=random.uniform(20,55)
    sl.data.transform(Matrix.Translation((0,dd/2,0))); sl.data.transform(Matrix.Rotation(math.radians(tilt),4,'X'))
    sl.data.transform(Matrix.Rotation(a+math.pi/2+random.uniform(-.4,.4),4,'Z')); sl.data.transform(Matrix.Translation((x,y,-.3)))
    T(_fin(sl,"Stone",None,0,False),"Slabs")
    for k in range(5):
        T(sphere("Mud",random.uniform(.3,.7),(x+random.uniform(-1.5,1.5),y+random.uniform(-1.5,1.5),.1),(1.3,1,.5),seg=10),"Dirt")
# broken boards with splintered ends + nails
def board(c,L,rz,tilt):
    b=raw_box((.55,L,.16),(0,0,0))
    sub=b.modifiers.new("s","SUBSURF"); sub.levels=3; sub.subdivision_type='SIMPLE'
    bpy.context.view_layer.objects.active=b; bpy.ops.object.modifier_apply(modifier="s")
    for v in b.data.vertices:
        if v.co.y>L/2-.01:
            v.co.y+=random.uniform(0,.9)*(1-abs(v.co.x)/.3)+random.uniform(0,.3)
        if v.co.y<-L/2+.01 and random.random()<.5: v.co.y-=random.uniform(0,.35)
    b.data.transform(Matrix.Rotation(math.radians(tilt),4,'X')); b.data.transform(Matrix.Rotation(math.radians(rz),4,'Z'))
    mn=min(v.co.z for v in b.data.vertices); b.data.transform(Matrix.Translation((c[0],c[1],-mn)))
    T(_fin(b,"Wood",None,0,False),"Boards")
    for s in(-1,1): T(seg("RustIron",(c[0],c[1],.2),(c[0]+.05*s,c[1],.6),.025,v=5),"Boards")
for i in range(16):
    a=random.uniform(0,2*math.pi); r=random.uniform(5,30); board((math.cos(a)*r,math.sin(a)*r),random.uniform(3,6.5),random.uniform(0,180),random.uniform(5,40))
# drifting splinters (in the air, tumbling)
for i in range(70):
    x,y,z=random.uniform(-28,28),random.uniform(-28,28),random.uniform(1.5,15); L=random.uniform(.6,2.0)
    o=cyl("DeadWood",.09,L,(x,y,z),rot=(random.uniform(0,180),random.uniform(0,180),random.uniform(0,180)),r2=0,v=4); T(o,"Splinters")
# paper screens (shoji): lattice frame + torn paper panels, leaning/fallen
for i in range(5):
    a=random.uniform(0,2*math.pi); r=random.uniform(10,26); x,y=math.cos(a)*r,math.sin(a)*r; rz=random.uniform(0,180); tl=random.uniform(-70,-15)
    objs=[]
    objs.append(raw_box((3.2,.14,.16),(0,0,0.08))); objs.append(raw_box((3.2,.14,.16),(0,0,4.6)))
    for xx in(-1.52,1.52): objs.append(raw_box((.16,.14,4.68),(xx,0,2.34)))
    for xx in(-.75,0,.75): objs.append(raw_box((.06,.1,4.4),(xx,0,2.34)))
    for zz in(1.2,2.34,3.5): objs.append(raw_box((2.9,.1,.06),(0,0,zz)))
    fr=objs[0]; bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=fr; bpy.ops.object.join()
    paper=raw_box((2.9,.02,4.4),(0,.06,2.34))
    sub=paper.modifiers.new("s","SUBSURF"); sub.levels=4; sub.subdivision_type='SIMPLE'; bpy.context.view_layer.objects.active=paper; bpy.ops.object.modifier_apply(modifier="s")
    hole=raw_sphere(1,(random.uniform(-.8,.8),.06,random.uniform(1.4,3.4)),(random.uniform(.5,1.1),.5,random.uniform(.6,1.3)),seg=12,ring=6)
    tx=bpy.data.textures.new(f"tear{i}",'CLOUDS'); tx.noise_scale=.3; dm=hole.modifiers.new("d","DISPLACE"); dm.texture=tx; dm.strength=.4
    bpy.context.view_layer.objects.active=hole; bpy.ops.object.modifier_apply(modifier="d")
    boolop(paper,hole)
    for o,tg,key in((fr,"ScreenFrames","Wood"),(paper,"PaperScreens","Paper")):
        o.data.transform(Matrix.Rotation(math.radians(tl),4,'X')); o.data.transform(Matrix.Rotation(math.radians(rz),4,'Z')); o.data.transform(Matrix.Translation((x,y,0)))
        mn=min(v.co.z for v in o.data.vertices)
        T(_fin(o,key,None,0,False),tg)
    for o in (fr,paper):
        o.data.transform(Matrix.Translation((0,0,-min(v.co.z for v in fr.data.vertices))))
# dust clouds: crossed quads with puff texture
for i in range(22):
    x,y=random.uniform(-26,26),random.uniform(-26,26); s=random.uniform(3,6); z=s*.45; k=i%3
    v0=(512+k*512)/W; v1=(1024+k*512)/W
    for rot in(0,90):
        ca,sa=math.cos(math.radians(rot)),math.sin(math.radians(rot))
        vs=[(x-ca*s/2,y-sa*s/2,z-s/2),(x+ca*s/2,y+sa*s/2,z-s/2),(x+ca*s/2,y+sa*s/2,z+s/2),(x-ca*s/2,y-sa*s/2,z+s/2)]
        me=bpy.data.meshes.new("du"); me.from_pydata(vs,[],[(0,1,2,3),(3,2,1,0)]); me.update()
        uv=me.uv_layers.new(name="UVMap"); uvs=[(0,v0),(512/W,v0),(512/W,v1),(0,v1)]
        for poly in me.polygons:
            for li,vi in zip(poly.loop_indices,poly.vertices): uv.data[li].uv=uvs[vi]
        o=bpy.data.objects.new("du",me); CUR["coll"].objects.link(o); o.data.materials.append(md); o["a7key"]="Decal"; T(o,"Dust_Decal")
parts=finish2(); tex=bake_asset(2048); R=export2(); R["tex"]=tex+["OutsideDestruction_Decal.png (Streaks/Dust)"]; view()
