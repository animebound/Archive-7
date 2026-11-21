
# Archive 7 Blender kit (Claude 2026-10-30). exec(open(path).read()) to use.
import bpy, bmesh, os, math, numpy as np
from mathutils import Vector, Euler, Matrix
ROOT=r"C:\Users\Kevin\Desktop\Archive 7"
CH={2:"Chapter 2 The Blackwood Hospital",3:"Chapter 3 The Blackwood Forest",4:"Chapter 4 The Blackwood University",5:"Chapter 5 The Blackwood Experimental Facility",6:"Chapter 6 The Blackwood Catacombs",7:"Chapter 7 Archive 7",1:"Chapter 1 The Blackwood Manor"}
def chdir(ch,*sub):
    p=os.path.join(ROOT,CH[ch],"Lobby_Area",*sub); os.makedirs(p,exist_ok=True); return p
def noise(n,beta,seed,ax=1.0,ay=1.0):
    r=np.random.default_rng(seed); w=r.standard_normal((n,n))
    f=np.fft.fftfreq(n); k=np.sqrt((f[None,:]*ax)**2+(f[:,None]*ay)**2); k[0,0]=1
    img=np.real(np.fft.ifft2(np.fft.fft2(w)/k**beta)); img-=img.min(); img/=img.max(); return img
def lerp(a,b,t): return a+(b-a)*t
# preset: c1,c2 (0-255), beta, ax, ay, rough(lo,hi), metal, nstr, spots(color,amount)
P={
 "OakWood":((52,34,22),(110,74,44),1.6,1,14,(.55,.8),0,2.0,None),
 "DarkWood":((30,20,14),(70,46,30),1.6,1,14,(.5,.75),0,2.0,None),
 "Bark":((28,24,20),(78,66,52),1.4,1,6,(.8,.95),0,5.0,((50,70,30),.25)),
 "DeadWood":((70,62,52),(130,118,100),1.5,1,10,(.75,.9),0,3.5,None),
 "Moss":((30,52,20),(84,110,40),1.2,1,1,(.85,1),0,3.0,None),
 "RustIron":((44,30,24),(120,62,32),1.3,1,1,(.6,.95),.75,2.5,((150,80,40),.35)),
 "BlackIron":((22,22,24),(60,56,54),1.4,1,1,(.45,.75),.9,1.5,((110,60,32),.2)),
 "Brass":((120,86,34),(205,160,80),1.7,1,1,(.25,.5),1,1.0,((60,90,70),.15)),
 "Copper":((110,52,30),(200,110,70),1.7,1,1,(.3,.55),1,1.0,((60,120,100),.2)),
 "Steel":((88,92,98),(170,176,184),1.9,1,3,(.25,.45),1,0.8,None),
 "Chrome":((150,150,150),(215,215,215),2.0,1,1,(.15,.35),1,0.6,((110,70,40),.3)),
 "Stone":((70,70,68),(140,136,128),1.3,1,1,(.8,.95),0,3.0,((50,60,40),.2)),
 "MossyStone":((60,62,56),(130,128,118),1.3,1,1,(.8,.98),0,3.5,((40,70,30),.45)),
 "Marble":((180,176,170),(236,232,226),1.8,1,1,(.2,.4),0,0.6,((90,90,96),.12)),
 "Bone":((150,136,110),(222,208,180),1.5,1,1,(.6,.8),0,2.0,((90,70,50),.25)),
 "Mud":((34,26,18),(84,64,44),1.2,1,1,(.4,.95),0,2.5,None),
 "Cloth":((120,40,36),(170,70,60),1.0,1,1,(.85,1),0,1.5,None),
 "Paper":((176,152,108),(226,208,166),1.4,1,1,(.8,.95),0,0.8,((120,90,50),.15)),
 "Chalkboard":((22,28,30),(48,56,58),1.3,1,1,(.85,1),0,0.6,((90,100,100),.12)),
 "Plaster":((150,146,128),(206,200,180),1.2,1,1,(.85,1),0,1.2,((90,100,70),.2)),
 "MintPaint":((84,120,100),(150,190,166),1.4,1,1,(.6,.85),0,1.2,((110,70,40),.25)),
 "Rubber":((18,16,15),(46,42,38),1.2,1,1,(.85,1),0,1.5,None),
 "Leather":((50,30,20),(110,66,40),1.2,1,1,(.6,.85),0,2.0,None),
}
def save_img(arr,path,name,noncolor=False):
    n=arr.shape[0]
    if arr.ndim==2: arr=np.stack([arr]*3,-1)
    rgba=np.concatenate([arr,np.ones((n,n,1))],-1).astype(np.float32)
    img=bpy.data.images.get(name) or bpy.data.images.new(name,n,n,alpha=False)
    if img.size[0]!=n: img.scale(n,n)
    img.pixels.foreach_set(rgba.ravel()); img.filepath_raw=path; img.file_format='PNG'
    if noncolor: img.colorspace_settings.name='Non-Color'
    img.save(); return img
def make_tex(key,folder,n=1024):
    c1,c2,beta,ax,ay,rr,metal,ns,spots=P[key]
    out={}
    for m in ("BaseColor","Normal","Roughness","Metalness"):
        p=os.path.join(folder,f"A7_{key}_{m}.png")
        out[m]=p
    if all(os.path.exists(v) for v in out.values()):
        return out
    h=noise(n,beta,hash(key)%999,ax,ay); d=noise(n,1.0,(hash(key)+7)%999)
    t=np.clip(h*.75+d*.25,0,1)
    col=lerp(np.array(c1)/255,np.array(c2)/255,t[...,None])
    if spots:
        sc,amt=spots; s=noise(n,1.8,(hash(key)+3)%999); mask=np.clip((s-(1-amt))/max(amt,.01)*2,0,1)[...,None]
        col=lerp(col,np.array(sc)/255,mask*.85)
    col=col**2.2  # to linear for sRGB storage handled by Blender? store as sRGB visually
    col=col**(1/2.2)
    rough=lerp(rr[0],rr[1],noise(n,1.2,(hash(key)+5)%999))
    gx=(np.roll(t,-1,1)-np.roll(t,1,1))*ns; gy=(np.roll(t,-1,0)-np.roll(t,1,0))*ns
    nrm=np.stack([-gx,-gy,np.ones_like(t)],-1); nrm/=np.linalg.norm(nrm,axis=-1,keepdims=True); nrm=nrm*.5+.5
    met=np.full((n,n),metal)
    if spots and metal>0: met=met*(1-mask[...,0]*.8)
    save_img(col,out["BaseColor"],f"A7_{key}_BaseColor")
    save_img(nrm,out["Normal"],f"A7_{key}_Normal",True)
    save_img(rough,out["Roughness"],f"A7_{key}_Roughness",True)
    save_img(met,out["Metalness"],f"A7_{key}_Metalness",True)
    return out
GLOW={}
def mat(key,folder,emit=None,alpha=None):
    name="A7_"+key+("_Glow" if emit else "")
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]
    if key in P:
        t=make_tex(key,folder)
        def tex(path,nc):
            n=nt.nodes.new("ShaderNodeTexImage"); n.image=bpy.data.images.load(path,check_existing=True)
            if nc: n.image.colorspace_settings.name='Non-Color'
            return n
        nt.links.new(tex(t["BaseColor"],0).outputs[0],b.inputs["Base Color"])
        nt.links.new(tex(t["Roughness"],1).outputs[0],b.inputs["Roughness"])
        nt.links.new(tex(t["Metalness"],1).outputs[0],b.inputs["Metallic"])
        nm=nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(tex(t["Normal"],1).outputs[0],nm.inputs["Color"]); nt.links.new(nm.outputs[0],b.inputs["Normal"])
    if emit:
        b.inputs["Emission Color"].default_value=(*emit,1); b.inputs["Emission Strength"].default_value=4
        if key not in P: b.inputs["Base Color"].default_value=(*emit,1)
    if alpha is not None: b.inputs["Alpha"].default_value=alpha
    return m
CUR={"coll":None,"asset":None,"folder":None}
def begin(ch,asset):
    sc=bpy.context.scene
    cname=f"CH{ch}_{asset}"
    old=bpy.data.collections.get(cname)
    if old:
        for o in list(old.objects): bpy.data.objects.remove(o,do_unlink=True)
    else:
        old=bpy.data.collections.new(cname); sc.collection.children.link(old)
    CUR.update(coll=old,asset=asset,folder=chdir(ch,"Textures"),ch=ch); return old
def _fin(o,key,emit=None,bevel=0,smooth=True,alpha=None):
    for c in o.users_collection: c.objects.unlink(o)
    CUR["coll"].objects.link(o)
    o.data.materials.clear(); o.data.materials.append(mat(key,CUR["folder"],emit,alpha))
    o["a7key"]=key+("_Glow" if emit else "")
    if bevel>0:
        md=o.modifiers.new("b","BEVEL"); md.width=bevel; md.segments=2; md.limit_method='ANGLE'
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
    return o
def box(key,size,loc,rot=(0,0,0),bevel=.06,emit=None,alpha=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=[math.radians(a) for a in rot])
    o=bpy.context.active_object; o.scale=size; bpy.ops.object.transform_apply(scale=True)
    return _fin(o,key,emit,bevel,False,alpha)
def cyl(key,r,depth,loc,rot=(0,0,0),v=24,r2=None,emit=None,alpha=None,bevel=0):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=depth,location=loc,rotation=[math.radians(a) for a in rot])
    else: bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r2,depth=depth,location=loc,rotation=[math.radians(a) for a in rot])
    return _fin(bpy.context.active_object,key,emit,bevel,True,alpha)
def sphere(key,r,loc,scale=(1,1,1),seg=16,emit=None,alpha=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=max(6,seg//2),radius=r,location=loc,rotation=[math.radians(a) for a in rot])
    o=bpy.context.active_object; o.scale=scale; bpy.ops.object.transform_apply(scale=True)
    return _fin(o,key,emit,0,True,alpha)
def torus(key,R,r,loc,rot=(0,0,0),seg=40,emit=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=seg,minor_segments=10,location=loc,rotation=[math.radians(a) for a in rot])
    return _fin(bpy.context.active_object,key,emit,0,True)
def ring(key,ro,ri,depth,loc,rot=(0,0,0),v=48):
    bm=bmesh.new(); bmesh.ops.create_circle(bm,cap_ends=False,radius=ro,segments=v)
    me=bpy.data.meshes.new("ring"); 
    # build annulus manually
    bm.free(); verts=[];faces=[]
    for i in range(v):
        a=2*math.pi*i/v; c,s=math.cos(a),math.sin(a)
        for z in (-depth/2,depth/2):
            verts.append((ro*c,ro*s,z)); verts.append((ri*c,ri*s,z))
    for i in range(v):
        j=(i+1)%v; a=i*4;b=j*4
        faces+= [(a,b,b+2,a+2),(a+1,a+3,b+3,b+1),(a,a+1,b+1,b),(a+2,b+2,b+3,a+3)]
    me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new("ring",me); bpy.context.scene.collection.objects.link(o)
    o.location=loc; o.rotation_euler=[math.radians(a) for a in rot]
    return _fin(o,key,None,0,True)
def tube(key,pts,r,v=10,taper=1.0,emit=None):
    # tapered tube along a polyline (roots/branches/cables)
    verts=[];faces=[];n=len(pts)
    for i,p in enumerate(pts):
        p=Vector(p); d=(Vector(pts[min(i+1,n-1)])-Vector(pts[max(i-1,0)])).normalized()
        up=Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0)); a=d.cross(up).normalized(); b=d.cross(a).normalized()
        rr=r*lerp(1,taper,i/(n-1))
        for k in range(v):
            t=2*math.pi*k/v; verts.append(tuple(p+(a*math.cos(t)+b*math.sin(t))*rr))
    for i in range(n-1):
        for k in range(v):
            k2=(k+1)%v; faces.append((i*v+k,i*v+k2,(i+1)*v+k2,(i+1)*v+k))
    me=bpy.data.meshes.new("tube"); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new("tube",me); bpy.context.scene.collection.objects.link(o)
    return _fin(o,key,emit,0,True)
def finish(join=True,keep_separate=()):
    """apply modifiers, join per material (except names in keep_separate tags), UV, name Asset__Material"""
    coll=CUR["coll"]; asset=CUR["asset"]
    bpy.ops.object.select_all(action='DESELECT')
    groups={}
    for o in list(coll.objects):
        if o.type!='MESH': continue
        bpy.context.view_layer.objects.active=o; o.select_set(True)
        for md in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
        o.select_set(False)
        tag=o.get("part") or o["a7key"]
        groups.setdefault(tag,[]).append(o)
    result=[]
    for tag,objs in groups.items():
        bpy.ops.object.select_all(action='DESELECT')
        for o in objs: o.select_set(True)
        bpy.context.view_layer.objects.active=objs[0]
        if len(objs)>1: bpy.ops.object.join()
        o=bpy.context.active_object; o.name=f"{asset}__{tag}"; o.data.name=o.name
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
        bpy.ops.uv.cube_project(cube_size=4.0); bpy.ops.object.mode_set(mode='OBJECT')
        result.append(o)
    return result
def export(sub=""):
    coll=CUR["coll"]; asset=CUR["asset"]; ch=CUR["ch"]
    folder=chdir(ch,"FBX",sub) if sub else chdir(ch,"FBX")
    bpy.ops.object.select_all(action='DESELECT')
    for o in coll.objects: o.select_set(True)
    path=os.path.join(folder,asset+".fbx")
    bpy.ops.export_scene.fbx(filepath=path,use_selection=True,object_types={'MESH','EMPTY'},apply_scale_options='FBX_SCALE_ALL',path_mode='RELATIVE',embed_textures=False,mesh_smooth_type='FACE',use_mesh_modifiers=True,bake_anim=False)
    tris=0
    for o in coll.objects:
        if o.type=='MESH': tris+=sum(len(p.vertices)-2 for p in o.data.polygons)
    return {"fbx":path,"objects":len(coll.objects),"tris":tris}
def tag(o,part):
    o["part"]=part; return o

def gear(key,R,teeth,th,loc,rot=(90,0,0),hole=0.0,tooth=None):
    tooth=tooth or R*0.12; verts=[];faces=[]; n=teeth*4
    pts=[]
    for i in range(teeth):
        for j,(f,rr) in enumerate(((0,R),(0.18,R+tooth),(0.5,R+tooth),(0.68,R))):
            a=2*math.pi*(i+f)/teeth; pts.append((rr*math.cos(a),rr*math.sin(a)))
    m=len(pts)
    for z in (-th/2,th/2):
        for x,y in pts: verts.append((x,y,z))
    if hole>0:
        for z in (-th/2,th/2):
            for x,y in pts:
                a=math.atan2(y,x); verts.append((hole*math.cos(a),hole*math.sin(a),z))
        o2=2*m
        for i in range(m):
            j=(i+1)%m
            faces+=[(i,j,m+j,m+i),(o2+i,o2+m+i,o2+m+j,o2+j),(i,o2+i,o2+j,j),(m+i,m+j,o2+m+j,o2+m+i)]
    else:
        for i in range(m):
            j=(i+1)%m; faces.append((i,j,m+j,m+i))
        faces.append(tuple(range(m))[::-1]); faces.append(tuple(range(m,2*m)))
    me=bpy.data.meshes.new("gear"); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new("gear",me); bpy.context.scene.collection.objects.link(o)
    o.location=loc; o.rotation_euler=[math.radians(a) for a in rot]
    return _fin(o,key,None,0,False)

def frame_view(coll_name, mode='MATERIAL'):
    for c in bpy.context.scene.collection.children:
        c.hide_viewport = (c.name != coll_name)
    coll=bpy.data.collections[coll_name]
    bpy.ops.object.select_all(action='DESELECT')
    for o in coll.objects: o.select_set(True)
    for win in bpy.context.window_manager.windows:
        for area in win.screen.areas:
            if area.type=='VIEW_3D':
                for sp in area.spaces:
                    if sp.type=='VIEW_3D':
                        sp.shading.type=mode; sp.overlay.show_overlays=False
                        r3=sp.region_3d; r3.view_perspective='PERSP'
                        r3.view_rotation=Euler((math.radians(75),0,math.radians(-25))).to_quaternion()
                region=[r for r in area.regions if r.type=='WINDOW'][0]
                with bpy.context.temp_override(window=win,area=area,region=region):
                    bpy.ops.view3d.view_selected()
                    bpy.ops.screen.screen_full_area()
                return True

P["Brass"]=((96,66,26),(190,142,64),1.6,1,1,(.4,.65),1,1.2,((40,36,26),.3))
P["Steel"]=((70,74,80),(150,156,164),1.7,1,3,(.45,.7),1,1.0,((40,38,36),.25))
P["Copper"]=((96,44,26),(184,98,60),1.6,1,1,(.4,.65),1,1.2,((50,100,86),.25))
P["Chrome"]=((130,130,128),(200,200,198),1.8,1,1,(.3,.55),1,0.8,((110,70,40),.3))

def save_img(arr,path,name,noncolor=False):
    n=arr.shape[0]
    if arr.ndim==2: arr=np.stack([arr]*3,-1)
    rgba=np.concatenate([arr,np.ones((n,n,1))],-1).astype(np.float32)
    tmp=bpy.data.images.new("__a7tmp",n,n,alpha=False)
    tmp.pixels.foreach_set(rgba.ravel()); tmp.filepath_raw=path; tmp.file_format='PNG'; tmp.save()
    bpy.data.images.remove(tmp)
    for im in bpy.data.images:
        if im.name.startswith(name): 
            try: im.filepath=path; im.reload()
            except Exception: pass
    return path

def arch_frame(key,w,hs,t,depth,y=0,z0=0,N=14):
    def side(r_off,sign):
        pts=[(sign*(w/2+r_off),0),(sign*(w/2+r_off),hs)]
        for i in range(1,N+1):
            th=math.radians(180-60*i/N); x=w/2+(w+r_off)*math.cos(th); yy=hs+(w+r_off)*math.sin(th)
            pts.append((-sign*x,yy))
        return pts
    inner=side(0,-1)+side(0,1)[::-1][1:]
    outer=side(t,-1)+side(t,1)[::-1][1:]
    n=len(inner); verts=[]
    for yy in (y-depth/2,y+depth/2):
        for p in inner: verts.append((p[0],yy,z0+p[1]))
        for p in outer: verts.append((p[0],yy,z0+p[1]))
    F=0;B=2*n; faces=[]
    for i in range(n-1):
        faces.append((F+i,F+i+1,F+n+i+1,F+n+i)); faces.append((B+i,B+n+i,B+n+i+1,B+i+1))
        faces.append((F+i,F+i+1,B+i+1,B+i)[::-1]); faces.append((F+n+i,B+n+i,B+n+i+1,F+n+i+1)[::-1])
    faces.append((F,F+n,B+n,B)); faces.append((F+n-1,B+n-1,B+2*n-1,F+2*n-1))
    me=bpy.data.meshes.new("arch"); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new("arch",me); bpy.context.scene.collection.objects.link(o)
    return _fin(o,key,None,0,False)
def chalk_tex(folder,n=1024,seed=4):
    import random; R=random.Random(seed)
    img=np.zeros((n,n)); yy,xx=np.mgrid[0:n,0:n]
    for k in range(5):
        cx,cy,r=R.randint(150,870),R.randint(150,870),R.randint(60,200)
        d=np.abs(np.sqrt((xx-cx)**2+(yy-cy)**2)-r); img=np.maximum(img,np.clip(1-d/2.5,0,1))
        for a in range(R.randint(2,6)):
            th=R.uniform(0,6.28); x2,y2=cx+r*math.cos(th),cy+r*math.sin(th)
            L=np.hypot(x2-cx,y2-cy)+1e-6; t=np.clip(((xx-cx)*(x2-cx)+(yy-cy)*(y2-cy))/L**2,0,1)
            d=np.hypot(xx-(cx+t*(x2-cx)),yy-(cy+t*(y2-cy))); img=np.maximum(img,np.clip(1-d/2,0,1))
    for k in range(70):
        x,y=R.randint(40,980),R.randint(40,980); w=R.randint(30,120)
        for j in range(w):
            yo=int(6*math.sin(j*R.uniform(.1,.4))); xa=min(n-1,x+j); ya=min(n-3,max(0,y+yo)); img[ya:ya+3,xa]=1
    col=np.stack([img*.55,img*.85,img*1.0],-1)
    p=os.path.join(folder,"A7_ChalkEquations_Emissive.png"); save_img(col,p,"A7_ChalkEquations_Emissive"); return p

def arch_fill(key,w,hs,zcut,depth,y=0,N=14):
    pts=[]
    for i in range(N+1):
        th=math.radians(180-60*i/N); pts.append((w/2+w*math.cos(th),hs+w*math.sin(th)))
    pts=pts+[(-p[0],p[1]) for p in pts[::-1][1:]]
    pts=[(x,max(z,zcut)) for x,z in pts if z>=zcut-0.01] 
    # clip: keep points above zcut, add base corners
    xl=w/2+w*math.cos(math.acos(((zcut-hs)/w)**2*0+0)) 
    import numpy as _n
    th=math.asin(max(0,min(1,(zcut-hs)/w))); xc=w/2-w*math.cos(th)
    poly=[(-xc,zcut)]+[p for p in pts if p[1]>zcut]+[(xc,zcut)]
    n=len(poly); verts=[(x,y-depth/2,z) for x,z in poly]+[(x,y+depth/2,z) for x,z in poly]
    faces=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]
    for i in range(n): j=(i+1)%n; faces.append((i,n+i,n+j,j))
    me=bpy.data.meshes.new("fill"); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new("fill",me); bpy.context.scene.collection.objects.link(o)
    return _fin(o,key,None,0,False)
