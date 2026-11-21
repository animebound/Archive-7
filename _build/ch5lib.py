
import bpy, bmesh, math, os
from mathutils import Vector, Matrix, Euler
TEX = r"C:\Users\Kevin\Desktop\Archive 7\Chapter 5 The Blackwood Experimental Facility\Lobby_Area\Textures"
PBR = ["Brass","Steel","BlackIron","Copper","Rubber","Chrome"]
FLAT = {"Glass":((0.75,0.9,0.95),0.05,0.0),"Light_Red":((1,0.08,0.05),0.3,0),"Light_Green":((0.1,1,0.25),0.3,0),
        "Light_Amber":((1,0.6,0.05),0.3,0),"Light_White":((1,0.95,0.85),0.3,0),"Light_Cyan":((0.1,0.9,1),0.3,0),"Light_Blue":((0.15,0.35,1),0.3,0)}
IMG = {"Screen_Equations":"CH05_Screen_Equations.png","Screen_Success":"CH05_Screen_Success.png","Screen_Error":"CH05_Screen_Error.png",
       "Screen_Schematic":"CH05_Screen_Schematic.png","HazardTape":"CH05_HazardTape.png","PortalFluid":"CH05_PortalFluid.png",
       "Labels":"CH05_Labels.png","VUMeter":"CH05_VUMeter.png"}
TILE = {"Brass":0.25,"Steel":0.25,"BlackIron":0.25,"Copper":0.3,"Rubber":0.3,"Chrome":0.25,"PaintedMetal":0.18,"Glass":0.2}

def _img(fn):
    return bpy.data.images.load(os.path.join(TEX,fn), check_existing=True)

def get_mat(key):
    name = "CH05_"+key if key not in PBR else "A7_"+key
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes=True
    nt=m.node_tree; b=nt.nodes.get("Principled BSDF")
    def tex(fn, non_color=False):
        t=nt.nodes.new("ShaderNodeTexImage"); t.image=_img(fn)
        if non_color: t.image.colorspace_settings.name="Non-Color"
        return t
    if key in PBR or key=="PaintedMetal":
        pre = ("A7_"+key) if key in PBR else "CH05_PaintedMetal"
        nt.links.new(tex(pre+"_BaseColor.png").outputs[0], b.inputs["Base Color"])
        nt.links.new(tex(pre+"_Roughness.png",True).outputs[0], b.inputs["Roughness"])
        nt.links.new(tex(pre+"_Metalness.png",True).outputs[0], b.inputs["Metallic"])
        nfile = pre+"_Normal.png" if key in PBR else None
        if nfile and os.path.exists(os.path.join(TEX,nfile)):
            nm=nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(tex(nfile,True).outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"])
    elif key in IMG:
        t=tex(IMG[key]); nt.links.new(t.outputs[0], b.inputs["Base Color"])
        b.inputs["Roughness"].default_value=0.4
        if key.startswith("Screen") or key=="PortalFluid":
            nt.links.new(t.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=1.2
    elif key in FLAT:
        c,r,mt=FLAT[key]; b.inputs["Base Color"].default_value=(*c,1); b.inputs["Roughness"].default_value=r
        if key.startswith("Light"):
            b.inputs["Emission Color"].default_value=(*c,1); b.inputs["Emission Strength"].default_value=3
        if key=="Glass":
            b.inputs["Transmission Weight"].default_value=1.0; b.inputs["Alpha"].default_value=0.25
            m.surface_render_method='BLENDED'
    return m

def T(loc=(0,0,0), rot=(0,0,0), scale=(1,1,1)):
    return Matrix.Translation(Vector(loc)) @ Euler(rot,'XYZ').to_matrix().to_4x4() @ Matrix.Diagonal((*scale,1))

class Asset:
    def __init__(self, name):
        self.name=name; self.parts={}   # (group,mat)->bmesh
    def bm(self, mat, group="Main"):
        k=(group,mat)
        if k not in self.parts:
            b=bmesh.new(); b.loops.layers.uv.verify(); self.parts[k]=b
        return self.parts[k]
    def _merge(self, mat, group, tmp, M, recalc=True):
        tmp.transform(M)
        bmesh.ops.remove_doubles(tmp,verts=tmp.verts,dist=1e-5)
        if recalc: bmesh.ops.recalc_face_normals(tmp,faces=tmp.faces)
        b=self.bm(mat,group)
        me=bpy.data.meshes.new("_tmp"); tmp.to_mesh(me); tmp.free()
        b.from_mesh(me); bpy.data.meshes.remove(me)
    # ---- primitives (built at origin then transformed by M)
    def box(self, mat, size, M=Matrix(), group="Main", bevel=0.0, seg=1):
        t=bmesh.new()
        bmesh.ops.create_cube(t,size=1.0,matrix=Matrix.Diagonal((size[0],size[1],size[2],1)))
        if bevel>0:
            bmesh.ops.bevel(t,geom=list(t.edges),offset=min(bevel,min(size)*0.45),segments=seg,affect='EDGES',profile=0.5)
        self._merge(mat,group,t,M)
    def cyl(self, mat, r, depth, M=Matrix(), group="Main", seg=24, r2=None, cap=True):
        t=bmesh.new()
        bmesh.ops.create_cone(t,cap_ends=cap,cap_tris=False,segments=seg,radius1=r,radius2=(r if r2 is None else r2),depth=depth)
        self._merge(mat,group,t,M)
    def sphere(self, mat, r, M=Matrix(), group="Main", seg=16, rings=10):
        t=bmesh.new(); bmesh.ops.create_uvsphere(t,u_segments=seg,v_segments=rings,radius=r); self._merge(mat,group,t,M)
    def lathe(self, mat, prof, M=Matrix(), group="Main", seg=32, cap=True, a0=0.0, a1=2*math.pi):
        """prof list of (r,z); revolve around Z"""
        t=bmesh.new(); full = abs(a1-a0-2*math.pi)<1e-6
        n = seg if full else seg+1
        rings=[[t.verts.new((r*math.cos(a0+(a1-a0)*i/seg), r*math.sin(a0+(a1-a0)*i/seg), z)) for i in range(n)] for (r,z) in prof]
        for k in range(len(rings)-1):
            for i in range(seg):
                j=(i+1)%n
                try: t.faces.new((rings[k][i],rings[k][j],rings[k+1][j],rings[k+1][i]))
                except ValueError: pass
        if cap and full:
            for ring,rev in ((rings[0],True),(rings[-1],False)):
                if prof[0 if rev else -1][0]>1e-4:
                    try: t.faces.new(ring[::-1] if rev else ring)
                    except ValueError: pass
        bmesh.ops.remove_doubles(t,verts=t.verts,dist=1e-5)
        self._merge(mat,group,t,M)
    def torus(self, mat, R, r, M=Matrix(), group="Main", seg=32, rseg=8):
        t=bmesh.new(); vs=[]
        for i in range(seg):
            a=2*math.pi*i/seg; ring=[]
            for j in range(rseg):
                b=2*math.pi*j/rseg
                ring.append(t.verts.new(((R+r*math.cos(b))*math.cos(a),(R+r*math.cos(b))*math.sin(a),r*math.sin(b))))
            vs.append(ring)
        for i in range(seg):
            for j in range(rseg):
                t.faces.new((vs[i][j],vs[(i+1)%seg][j],vs[(i+1)%seg][(j+1)%rseg],vs[i][(j+1)%rseg]))
        self._merge(mat,group,t,M)
    def tube(self, mat, pts, r, group="Main", seg=10, cap=True, r1=None):
        t=bmesh.new(); pts=[Vector(p) for p in pts]; n=len(pts); rings=[]
        prev_a=None
        for i,p in enumerate(pts):
            tg=(pts[min(i+1,n-1)]-pts[max(i-1,0)]).normalized()
            if prev_a is None:
                ref=Vector((0,0,1)) if abs(tg.z)<0.9 else Vector((1,0,0))
                a=tg.cross(ref).normalized()
            else:
                a=(prev_a - tg*prev_a.dot(tg)).normalized()
            b=tg.cross(a).normalized(); prev_a=a
            rr = r if r1 is None else r+(r1-r)*i/(n-1)
            rings.append([t.verts.new(p+(a*math.cos(2*math.pi*s/seg)+b*math.sin(2*math.pi*s/seg))*rr) for s in range(seg)])
        for i in range(n-1):
            for s in range(seg):
                t.faces.new((rings[i][s],rings[i][(s+1)%seg],rings[i+1][(s+1)%seg],rings[i+1][s]))
        if cap: t.faces.new(rings[0][::-1]); t.faces.new(rings[-1])
        self._merge(mat,group,t,Matrix())
    def quad_uv(self, mat, corners, uvs=((0,0),(1,0),(1,1),(0,1)), group="Main"):
        b=self.bm(mat,group); uvl=b.loops.layers.uv.verify()
        vs=[b.verts.new(Vector(c)) for c in corners]; f=b.faces.new(vs)
        for l,uv in zip(f.loops,uvs): l[uvl].uv=uv
        return f
    def panel_uv(self, mat, center, w, h, M=Matrix(), uvrect=(0,0,1,1), group="Main", thick=0.0):
        """flat rectangle in local XZ plane facing -Y, explicit UVs"""
        u0,v0,u1,v1=uvrect
        cs=[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)]
        cs=[M @ (Vector(center)+Vector(c)) for c in cs]
        return self.quad_uv(mat,cs,((u0,v0),(u1,v0),(u1,v1),(u0,v1)),group)
    # ---- build objects
    def build(self, coll_name=None, origin_by_group=None, smooth_angle=35):
        coll=bpy.data.collections.get(coll_name or self.name)
        if not coll:
            coll=bpy.data.collections.new(coll_name or self.name); bpy.context.scene.collection.children.link(coll)
        objs=[]
        for (group,mat),b in self.parts.items():
            nm=f"{self.name}__{group}_{mat}" if group!="Main" else f"{self.name}__{mat}"
            old=bpy.data.objects.get(nm)
            if old: bpy.data.objects.remove(old,do_unlink=True)
            for f in b.faces: f.smooth=True
            lim=math.radians(smooth_angle)
            for e in b.edges:
                if len(e.link_faces)==2:
                    e.smooth = e.link_faces[0].normal.angle(e.link_faces[1].normal,0) < lim
                else: e.smooth=False
            uvl=b.loops.layers.uv.verify()
            if mat in TILE:   # world box projection
                s=TILE[mat]
                for f in b.faces:
                    n=f.normal; ax=max(range(3),key=lambda i:abs(n[i]))
                    for l in f.loops:
                        c=l.vert.co
                        u,v = (c.y,c.z) if ax==0 else ((c.x,c.z) if ax==1 else (c.x,c.y))
                        l[uvl].uv=(u*s,v*s)
            me=bpy.data.meshes.new(nm); b.to_mesh(me); b.free()
            me.materials.append(get_mat(mat))
            ob=bpy.data.objects.new(nm,me); coll.objects.link(ob)
            org = (origin_by_group or {}).get(group)
            if org is not None:
                me.transform(Matrix.Translation(-Vector(org))); ob.location=Vector(org)
            objs.append(ob)
        self.parts={}
        return objs


def _uvbox_impl(self, mat, size, M=Matrix(), uvrect=(0,0,1,1), group="Main"):
    """box whose -Y face shows uvrect; other faces sample the rect corner. size=(w,thick,h)"""
    w,d,h=size; b=bmesh.new(); uvl=b.loops.layers.uv.verify()
    u0,v0,u1,v1=uvrect; cu=(u0+0.004,v0+0.004)
    P=[M@Vector((x,y,z)) for z in (-h/2,h/2) for y in (-d/2,d/2) for x in (-w/2,w/2)]
    # index: x + 2*y + 4*z
    vs=[b.verts.new(p) for p in P]
    faces={"front":(0,1,5,4),"back":(3,2,6,7),"left":(2,0,4,6),"right":(1,3,7,5),"bottom":(2,3,1,0),"top":(4,5,7,6)}
    for k,idx in faces.items():
        f=b.faces.new([vs[i] for i in idx])
        if k=="front":
            for l,uv in zip(f.loops,((u0,v0),(u1,v0),(u1,v1),(u0,v1))): l[uvl].uv=uv
        else:
            for l in f.loops: l[uvl].uv=cu
    self._merge(mat,group,b,Matrix())
Asset.uvbox=_uvbox_impl

def _prism_x(self, mat, x0, x1, yz, M=Matrix(), group="Main"):
    """extrude polygon of (y,z) points (CCW seen from +X) along X from x0 to x1"""
    t=bmesh.new()
    a=[t.verts.new((x0,y,z)) for y,z in yz]; c=[t.verts.new((x1,y,z)) for y,z in yz]
    t.faces.new(a[::-1]); t.faces.new(c)
    n=len(yz)
    for i in range(n):
        j=(i+1)%n; t.faces.new((a[i],a[j],c[j],c[i]))
    self._merge(mat,group,t,M)
Asset.prism_x=_prism_x

def _dome(self, mat, r, h, M=Matrix(), group="Main", seg=16):
    """flat-bottomed dome sitting on z=0"""
    prof=[(0,0)]+[(r*math.cos(a*math.pi/2/5), h*math.sin(a*math.pi/2/5)) for a in range(6)]
    prof=prof[:1]+prof[1:]
    self.lathe(mat,[(r,0)]+[(r*math.cos(k*math.pi/10), h*math.sin(k*math.pi/10)) for k in range(1,5)]+[(0,h)],M,group,seg)
Asset.dome=_dome


TILE["PortalFluid"]=0.12
def _tape(self, mat, path, width, thick=0.02, group="Main", up=(0,0,1), repeat=None):
    """ribbon following path (list of points); width along 'up' (projected), thickness along side normal.
    UV: u along length (one texture repeat = repeat studs), v across width"""
    b=bmesh.new(); uvl=b.loops.layers.uv.verify()
    P=[Vector(p) for p in path]; n=len(P); rep=repeat or width*8
    U=Vector(up); acc=[0.0]
    for i in range(1,n): acc.append(acc[-1]+(P[i]-P[i-1]).length)
    rings=[]
    for i,p in enumerate(P):
        t=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized()
        w=(U-t*U.dot(t)).normalized(); s=t.cross(w).normalized()
        rings.append([b.verts.new(p+w*(-width/2)+s*(-thick/2)), b.verts.new(p+w*(width/2)+s*(-thick/2)),
                      b.verts.new(p+w*(width/2)+s*(thick/2)), b.verts.new(p+w*(-width/2)+s*(thick/2))])
    def F(vs,uvs):
        f=b.faces.new(vs)
        for l,uv in zip(f.loops,uvs): l[uvl].uv=uv
    for i in range(n-1):
        a,c=rings[i],rings[i+1]; u0=acc[i]/rep; u1=acc[i+1]/rep
        F((a[0],c[0],c[1],a[1]),((u0,0),(u1,0),(u1,1),(u0,1)))      # side -s
        F((a[3],a[2],c[2],c[3]),((u0,0),(u0,1),(u1,1),(u1,0)))      # side +s
        F((a[1],c[1],c[2],a[2]),((u0,0.995),(u1,0.995),(u1,0.999),(u0,0.999)))  # top edge
        F((a[0],a[3],c[3],c[0]),((u0,0.001),(u0,0.005),(u1,0.005),(u1,0.001)))  # bottom edge
    F(rings[0][::-1],[(0,0.002)]*4); F(rings[-1],[(0,0.002)]*4)
    self._merge(mat,group,b,Matrix())
Asset.tape=_tape

def catenary(p0,p1,sag,n=24):
    p0=Vector(p0); p1=Vector(p1); pts=[]
    for i in range(n+1):
        t=i/n; p=p0.lerp(p1,t); p.z-=sag*4*t*(1-t); pts.append(p)
    return pts


def _arc_ring(self, mat, prof, a0, a1, M=Matrix(), group="Main", seg=8):
    """closed (r,z) profile loop revolved around Z from angle a0 to a1, with end caps"""
    t=bmesh.new(); n=len(prof)
    rings=[[t.verts.new((r*math.cos(a0+(a1-a0)*i/seg), r*math.sin(a0+(a1-a0)*i/seg), z)) for (r,z) in prof] for i in range(seg+1)]
    for i in range(seg):
        for k in range(n):
            kk=(k+1)%n
            t.faces.new((rings[i][k],rings[i][kk],rings[i+1][kk],rings[i+1][k]))
    t.faces.new(rings[0][::-1]); t.faces.new(rings[-1])
    self._merge(mat,group,t,M)
Asset.arc_ring=_arc_ring

def bezier_path(p0,p1,p2,p3,n=24):
    p0,p1,p2,p3=map(Vector,(p0,p1,p2,p3)); out=[]
    for i in range(n+1):
        t=i/n; u=1-t; out.append(u**3*p0+3*u*u*t*p1+3*u*t*t*p2+t**3*p3)
    return out
def cable_path(start, sdir, end, edir, lead=0.6, n=28, slack=0.35):
    """start on a surface leaving along sdir, end on a surface arriving along edir (both unit)"""
    s=Vector(start); e=Vector(end); sd=Vector(sdir).normalized(); ed=Vector(edir).normalized()
    a=s+sd*lead; b=e-ed*lead; L=(b-a).length
    mid=bezier_path(a, a+sd*L*slack, b-ed*L*slack, b, n)
    return [s]+mid+[e]
