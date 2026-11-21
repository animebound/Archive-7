import bpy,bmesh,math,random,os
from mathutils import Vector,Matrix,Quaternion
random.seed(77)
src=bpy.data.objects["ChandelierLobby"]
me=src.data.copy(); me.transform(src.matrix_world)
bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table()
mats=list(me.materials)
seen=set(); isl=[]
for v in bm.verts:
    if v.index in seen: continue
    st=[v]; comp=[]; seen.add(v.index)
    while st:
        x=st.pop(); comp.append(x)
        for e in x.link_edges:
            y=e.other_vert(x)
            if y.index not in seen: seen.add(y.index); st.append(y)
    isl.append(comp)
C0=Vector((0,20,40.4)); CEIL=35.0; TOPZ=126.7
def info(comp):
    co=[v.co for v in comp]; c=sum(co,Vector())/len(co)
    mi={f.material_index for v in comp for f in v.link_faces}
    ext=[max(p[i] for p in co)-min(p[i] for p in co) for i in range(3)]
    return c,mi,ext
I=[]
flames=[]
for comp in isl:
    c,mi,ext=info(comp); I.append([comp,c,mi,ext,None])
    if 3 in mi or 4 in mi: flames.append(c)
# candle anchors (xy clusters of flames)
anchors=[]
for c in flames:
    for a in anchors:
        if (Vector((a[0].x,a[0].y))-Vector((c.x,c.y))).length<.7: a[1].append(c); break
    else: anchors.append([c,[c]])
anchors=[sum(a[1],Vector())/len(a[1]) for a in anchors]
def near_anchor(c,rad=.8):
    best=None;bd=rad
    for k,a in enumerate(anchors):
        d=(Vector((a.x,a.y))-Vector((c.x,c.y))).length
        if d<bd: bd=d;best=k
    return best
susp_top=0
for it in I:
    comp,c,mi,ext,_=it; r=math.hypot(c.x-C0.x,c.y-C0.y)
    if 3 in mi or 4 in mi:
        it[4]=("CANDLE",near_anchor(c,1.0))
    elif mi=={0} and c.z>40.7 and near_anchor(c) is not None:
        it[4]=("CANDLE",near_anchor(c))
    elif 2 in mi and r<1.0 and ext[2]>5:
        it[4]=("SPIKE",None)
    elif 2 in mi and r<1.0 and c.z<39.0:
        it[4]=("SPIKE",None)
    elif 2 in mi and r<1.8 and c.z>47.5:
        it[4]=("MAIN",None)
    elif 2 in mi and c.z>41.6 and max(ext)<2.5:
        it[4]=("SUSP",None); susp_top=max(susp_top,c.z)
    else:
        it[4]=("BODY",None)
# ---------- body transform
BREAK0=math.radians(20); BEND=math.radians(80)
def body_xf(p):
    q=p-C0; r=math.hypot(q.x,q.y); th=math.atan2(q.y,q.x)
    if r>6.0 and BREAK0<th<BREAK0+BEND:
        t=min(1,(th-BREAK0)/math.radians(30)); ang=-math.radians(55)*t
        h=Vector((math.cos(BREAK0)*10.5,math.sin(BREAK0)*10.5,0)); ax=Vector((-math.sin(BREAK0),math.cos(BREAK0),0))
        q=h+Matrix.Rotation(ang,3,ax)@(q-h)
    q=Matrix.Rotation(math.radians(24),3,Vector((math.cos(math.radians(200)),math.sin(math.radians(200)),0)))@q
    return q
BODY_DROP=None
def finalz(q):
    z=q.z+BODY_DROP
    if z<0.05: z=0.05+(z-0.05)*0.07
    return Vector((q.x,q.y,max(z,0.0)))
# delete wedge gap + spokes inside bent sector
kill=set()
for k,it in enumerate(I):
    comp,c,mi,ext,(g,_)=it
    if g!="BODY": continue
    q=c-C0; th=math.atan2(q.y,q.x); r=math.hypot(q.x,q.y)
    if max(ext[0],ext[1])>7 and max(ext[0],ext[1])<10 and 2 in mi and BREAK0-.2<th<BREAK0+BEND: kill.add(k)   # spokes
    if 1 in mi:
        ths=[math.atan2(v.co.y-C0.y,v.co.x-C0.x) for v in comp]
        if any(BREAK0-.15<t<BREAK0+BEND+.1 for t in ths): kill.add(k)
dead_verts=set()
for k,it in enumerate(I):
    comp,c,mi,ext,(g,_)=it
    if g=="BODY":
        for v in comp:
            q=v.co-C0; th=math.atan2(q.y,q.x); r=math.hypot(q.x,q.y)
            if r>6.0 and BREAK0-math.radians(3)<th<BREAK0+math.radians(1.5): dead_verts.add(v)
# compute drop: lowest transformed body point (excluding killed)
mins=[]
for k,it in enumerate(I):
    if it[4][0]=="BODY" and k not in kill and 2 in it[2]:
        for v in it[0]:
            q=v.co-C0
            if 9.0<math.hypot(q.x,q.y)<11.6 and abs(q.z)<1.2: mins.append(body_xf(v.co).z)
BODY_DROP=-min(mins)-0.35
NEWBODY={}
for k,it in enumerate(I):
    if it[4][0]=="BODY" and k not in kill:
        for v in it[0]: v.co=finalz(body_xf(v.co))
# ---------- spike lies on floor
sp=[it for it in I if it[4][0]=="SPIKE"]
R=Matrix.Rotation(math.radians(84),3,'X')@Matrix.Identity(3); R=Matrix.Rotation(math.radians(-35),3,'Z')@R
allv=[v for it in sp for v in it[0]]
cen=sum((v.co for v in allv),Vector())/len(allv)
for v in allv: v.co=R@(v.co-cen)
mz=min(v.co.z for v in allv)
for v in allv: v.co+=Vector((7.5,-8.0,-mz+0.0))
def make_path(A,heading,turn,L,ds=.05,floorz=.22):
    pts=[Vector(A)]; hd=heading; z=A.z; p=Vector(A); t=0
    while t<L+.5:
        if z>floorz+.01:
            dz=min(ds*.9,z-floorz); hz=math.sqrt(max(ds*ds-dz*dz,0)); z-=dz
            p=p+Vector((math.cos(hd),math.sin(hd),0))*hz
        else:
            hd+=turn*ds+random.uniform(-.01,.01)
            p=p+Vector((math.cos(hd),math.sin(hd),0))*ds
        p=Vector((p.x,p.y,z)); pts.append(p); t+=ds
    # smooth the drape corner
    for _ in range(30):
        pts=[pts[0]]+[(pts[i-1]+pts[i]*2+pts[i+1])/4 for i in range(1,len(pts)-1)]+[pts[-1]]
    # frames by parallel transport
    tans=[(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized() for i in range(len(pts))]
    up=Vector((0,0,1)) if abs(tans[0].z)<.9 else Vector((1,0,0))
    U=[tans[0].cross(up).normalized()]
    for i in range(1,len(pts)):
        u=U[-1]-tans[i]*U[-1].dot(tans[i]); U.append(u.normalized())
    cum=[0]
    for i in range(1,len(pts)): cum.append(cum[-1]+(pts[i]-pts[i-1]).length)
    return pts,tans,U,cum
def sample(path,s):
    pts,tans,U,cum=path
    s=max(0,min(s,cum[-1]))
    lo,hi=0,len(cum)-1
    while hi-lo>1:
        m=(lo+hi)//2
        if cum[m]<=s: lo=m
        else: hi=m
    f=(s-cum[lo])/max(cum[hi]-cum[lo],1e-9)
    p=pts[lo].lerp(pts[hi],f); t=tans[lo].lerp(tans[hi],f).normalized(); u=U[lo].lerp(U[hi],f); u=(u-t*u.dot(t)).normalized()
    return p,t,u
def bend(verts,P0,D,path,U0=None):
    U0=U0 or (D.cross(Vector((0,0,1))).normalized() if abs(D.z)<.95 else D.cross(Vector((1,0,0))).normalized())
    W0=D.cross(U0)
    for v in verts:
        o=v.co-P0; s=o.dot(D); o2=o-D*s
        p,t,u=sample(path,s); w=t.cross(u)
        v.co=p+u*o2.dot(U0)+w*o2.dot(W0)
sus=[it for it in I if it[4][0]=="SUSP"]
strands={}
for it in sus:
    q=it[1]-C0; ph=math.degrees(math.atan2(q.y,q.x))%360
    strands.setdefault(int(((ph+22.5)%360)//45),[]).append(it)
SINFO={}
for kk,its in strands.items():
    if len(its)<40:
        for it in its: kill.add(I.index(it))
        continue
    cs=[it[1] for it in its]
    far=max(cs,key=lambda c:math.hypot(c.x-C0.x,c.y-C0.y)); near=min(cs,key=lambda c:math.hypot(c.x-C0.x,c.y-C0.y))
    D=(near-far).normalized(); L=(near-far).length
    phi=math.atan2(far.y-C0.y,far.x-C0.x)
    A=finalz(body_xf(far))
    path=make_path(A,phi+random.uniform(-.25,.25),random.choice((-1,1))*random.uniform(.04,.09),L+1)
    U0=D.cross(Vector((0,0,1))).normalized()
    # align initial frame of path with original orientation
    bend([v for it in its for v in it[0]],far,D,path,U0)
    SINFO[kk]=(len(its),round(L,1))
main=[it for it in I if it[4][0]=="MAIN"]
hang=[it for it in main if it[1].z>TOPZ-12.5]
rest=[it for it in main if it[1].z<=TOPZ-12.5]
zlo=min(it[1].z for it in rest); KEEP=24.0
for it in rest:
    if it[1].z>zlo+KEEP: kill.add(I.index(it))
keep=[it for it in rest if it[1].z<=zlo+KEEP]
P0=Vector((C0.x,C0.y,zlo-0.5)); D=Vector((0,0,1))
path=make_path(Vector((1.5,-1.5,7.5)),math.radians(-110),.07,KEEP+2)
bend([v for it in keep for v in it[0]],P0,D,path,Vector((1,0,0)))
for it in hang:
    for v in it[0]: v.co+=Vector((-C0.x+2.5,-C0.y-1.5,CEIL-TOPZ))
SINFO["main_keep"]=len(keep); SINFO["hang"]=len(hang)
# ---------- floating candles
groups={}
for k,it in enumerate(I):
    if it[4][0]=="CANDLE": groups.setdefault(it[4][1],[]).append(it)
placed=[]
for gk,its in groups.items():
    vs=[v for it in its for v in it[0]]
    cen=sum((v.co for v in vs),Vector())/len(vs)
    while True:
        u=Vector((random.uniform(-1,1),random.uniform(-1,1),random.uniform(0.12,1)))
        if u.length>.3: break
    u.normalize()
    rot=(Vector((0,0,1)).rotation_difference(u).to_matrix())@Matrix.Rotation(random.uniform(0,6.28),3,'Z')
    for _ in range(50):
        a=random.uniform(0,2*math.pi); r=random.uniform(4,15)
        pos=Vector((math.cos(a)*r,math.sin(a)*r,random.uniform(4,18)))
        if all((pos-p).length>3.0 for p in placed): break
    placed.append(pos)
    for v in vs: v.co=rot@(v.co-cen)+pos
# ---------- delete
GI={"BODY":0,"SPIKE":1,"SUSP":2,"MAIN":3,"CANDLE":4}
lay=bm.faces.layers.int.new("grp")
for k,it in enumerate(I):
    gi=GI[it[4][0]]
    if it[4][0]=="MAIN" and it[1].z>TOPZ-12.5: gi=5
    for v in it[0]:
        for f in v.link_faces: f[lay]=gi
dele=set(dead_verts)
for k in kill: dele|=set(I[k][0])
bmesh.ops.delete(bm,geom=list(dele),context='VERTS')
coll=bpy.data.collections.get("CH7_BrokenChandelier") or bpy.data.collections.new("CH7_BrokenChandelier")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
for o in list(coll.objects): bpy.data.objects.remove(o,do_unlink=True)
NAMES={(0,2):"Frame",(0,0):"WaxDrips",(0,1):"Webs",(1,2):"Spike",(1,0):"Spike",(2,2):"Chains",(3,2):"FloorChain",(5,2):"HangingChain",(4,0):"Candles",(4,3):"Flames_Glow",(4,4):"FlameCores_Glow",(4,2):"Candles"}
buckets={}
for f in bm.faces: buckets.setdefault(NAMES.get((f[lay],f.material_index),"Misc"),[]).append(f.index)
OUT={}
for name,fidx in buckets.items():
    b2=bm.copy(); b2.faces.ensure_lookup_table(); keep=set(fidx)
    bmesh.ops.delete(b2,geom=[f for f in b2.faces if f.index not in keep],context='FACES')
    bmesh.ops.delete(b2,geom=[v for v in b2.verts if not v.link_faces],context='VERTS')
    m2=bpy.data.meshes.new("BrokenChandelier__"+name); b2.to_mesh(m2); b2.free()
    for mt in mats: m2.materials.append(mt)
    o=bpy.data.objects.new("BrokenChandelier__"+name,m2); coll.objects.link(o)
    OUT[name]=sum(len(p.vertices)-2 for p in m2.polygons)
bm.free(); bpy.data.meshes.remove(me)
for cc in bpy.context.scene.collection.children: cc.hide_viewport=(cc!=coll)
src.hide_set(True)
result_info={"anchors":len(anchors),"groups":{g:sum(1 for it in I if it[4][0]==g) for g in("BODY","SPIKE","SUSP","MAIN","CANDLE")},"kill":len(kill),"tris":OUT,"drop":BODY_DROP}
