
import bpy, bmesh, math, random
from mathutils import Vector, Matrix

def clear_scene():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for m in list(bpy.data.meshes):
        bpy.data.meshes.remove(m)

def new_obj(name, bm, coll=None):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    (coll or bpy.context.scene.collection).objects.link(ob)
    return ob

def get_coll(name):
    c = bpy.data.collections.get(name)
    if not c:
        c = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(c)
    return c

def sphere(bm, center, radii, rot=(0,0,0), seg=24, rings=16):
    mat = Matrix.Translation(center) @ Matrix.LRS(Vector(rot)) if False else None
    M = Matrix.Translation(center) @ Matrix.Rotation(rot[2],4,'Z') @ Matrix.Rotation(rot[1],4,'Y') @ Matrix.Rotation(rot[0],4,'X') @ Matrix.Diagonal((radii[0],radii[1],radii[2],1))
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=1.0, matrix=M)

def tube(bm, p0, p1, r0, r1, seg=12, cap=True):
    p0 = Vector(p0); p1 = Vector(p1)
    d = p1 - p0
    L = d.length
    if L < 1e-6: return
    z = d.normalized()
    q = Vector((0,0,1)).rotation_difference(z)
    M = Matrix.Translation((p0+p1)/2) @ q.to_matrix().to_4x4()
    bmesh.ops.create_cone(bm, cap_ends=cap, cap_tris=False, segments=seg, radius1=r0, radius2=r1, depth=L, matrix=M)

def box(bm, center, size, rot_z=0.0):
    M = Matrix.Translation(center) @ Matrix.Rotation(rot_z,4,'Z') @ Matrix.Diagonal((size[0]/2,size[1]/2,size[2]/2,1))
    bmesh.ops.create_cube(bm, size=2.0, matrix=M)

def mat_image(name, path, rough=0.9):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    img = bpy.data.images.load(path, check_existing=True)
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = rough
    return m

def assign(ob, mat):
    ob.data.materials.clear(); ob.data.materials.append(mat)

def smart_uv(ob, margin=0.01, angle=66):
    bpy.context.view_layer.objects.active = ob
    for o in bpy.context.selected_objects: o.select_set(False)
    ob.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(angle), island_margin=margin)
    bpy.ops.object.mode_set(mode='OBJECT')

def box_uv(ob, scale=0.15):
    # world-scale box projection baked into UVs (tileable texture)
    me = ob.data
    bm = bmesh.new(); bm.from_mesh(me)
    uv = bm.loops.layers.uv.verify()
    for f in bm.faces:
        n = f.normal
        ax = max(range(3), key=lambda i: abs(n[i]))
        for l in f.loops:
            c = l.vert.co
            if ax == 0: u,v = c.y, c.z
            elif ax == 1: u,v = c.x, c.z
            else: u,v = c.x, c.y
            l[uv].uv = (u*scale, v*scale)
    bm.to_mesh(me); bm.free()

def tri_count(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    e = ob.evaluated_get(dg)
    me = e.to_mesh()
    me.calc_loop_triangles()
    n = len(me.loop_triangles)
    e.to_mesh_clear()
    return n

def apply_all_mods(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    e = ob.evaluated_get(dg)
    me = bpy.data.meshes.new_from_object(e)
    old = ob.data
    ob.data = me
    ob.modifiers.clear()
    bpy.data.meshes.remove(old)

def frame(names, direction=(0.6,-1,0.35), dist_mul=1.0, shading='SOLID', focus=None, wire=False):
    from mathutils import Vector
    obs=[bpy.data.objects[n] for n in names]
    pts=[o.matrix_world @ Vector(c) for o in obs for c in o.bound_box]
    mn=Vector((min(p.x for p in pts),min(p.y for p in pts),min(p.z for p in pts)))
    mx=Vector((max(p.x for p in pts),max(p.y for p in pts),max(p.z for p in pts)))
    ctr=(mn+mx)/2 if focus is None else Vector(focus); size=(mx-mn).length
    for win in bpy.context.window_manager.windows:
        for area in win.screen.areas:
            if area.type=='VIEW_3D':
                sp=area.spaces[0]
                sp.shading.type=shading
                if shading=='SOLID':
                    sp.shading.light='STUDIO'; sp.shading.color_type='TEXTURE'
                    sp.shading.show_cavity=False
                sp.show_region_ui=False
                sp.show_region_toolbar=False
                sp.overlay.show_overlays=False
                sp.clip_end=5000
                r3=sp.region_3d
                d=Vector(direction).normalized()
                r3.view_perspective='PERSP'
                r3.view_location=ctr
                r3.view_distance=size*1.1*dist_mul
                r3.view_rotation=(-d).to_track_quat('-Z','Y')
                return {"ok":True}
    return {"ok":False}

from mathutils import Vector, Matrix
import math, bmesh, bpy
def torus_bm(bm, c, R, r, seg=32, rseg=8, rotx=0.0, roty=0.0):
    rot = Matrix.Rotation(roty,4,'Y') @ Matrix.Rotation(rotx, 4, 'X'); verts = []
    for i in range(seg):
        a = 2*math.pi*i/seg; ring=[]
        for j in range(rseg):
            b = 2*math.pi*j/rseg
            p = Vector(((R + r*math.cos(b))*math.cos(a), (R + r*math.cos(b))*math.sin(a), r*math.sin(b)))
            ring.append(bm.verts.new(rot @ p + Vector(c)))
        verts.append(ring)
    for i in range(seg):
        for j in range(rseg):
            bm.faces.new((verts[i][j], verts[(i+1)%seg][j], verts[(i+1)%seg][(j+1)%rseg], verts[i][(j+1)%rseg]))
def bez3(p0,p1,p2,p3,t):
    u=1-t; return u**3*p0 + 3*u*u*t*p1 + 3*u*t*t*p2 + t**3*p3
def swept_tube(bm, pts, r0, r1, seg=8, cap=True):
    rings=[]; n=len(pts)
    for i,p in enumerate(pts):
        t = pts[min(i+1,n-1)] - pts[max(i-1,0)]; t.normalize()
        ref = Vector((0,0,1)) if abs(t.z)<0.9 else Vector((1,0,0))
        a = t.cross(ref).normalized(); b = t.cross(a).normalized()
        r = r0 + (r1-r0)*i/(n-1)
        rings.append([bm.verts.new(p + (a*math.cos(2*math.pi*s/seg) + b*math.sin(2*math.pi*s/seg))*r) for s in range(seg)])
    for i in range(n-1):
        for s in range(seg):
            bm.faces.new((rings[i][s], rings[i][(s+1)%seg], rings[i+1][(s+1)%seg], rings[i+1][s]))
    if cap:
        bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
def lathe(bm, prof, c=(0,0,0), seg=20, closed_ends=True):
    rings=[]
    for (z,r) in prof:
        rings.append([bm.verts.new((c[0]+r*math.cos(2*math.pi*i/seg), c[1]+r*math.sin(2*math.pi*i/seg), c[2]+z)) for i in range(seg)])
    for k in range(len(rings)-1):
        for i in range(seg):
            j=(i+1)%seg
            try: bm.faces.new((rings[k][i], rings[k][j], rings[k+1][j], rings[k+1][i]))
            except ValueError: pass
    if closed_ends:
        for ring in (rings[0], rings[-1]):
            try: bm.faces.new(ring if ring is rings[-1] else ring[::-1])
            except ValueError: pass
def prism_yz(bm, x0, x1, pts):
    """extrude a (y,z) polygon along x from x0 to x1"""
    va=[bm.verts.new((x0,y,z)) for (y,z) in pts]; vb=[bm.verts.new((x1,y,z)) for (y,z) in pts]
    n=len(pts)
    bm.faces.new(va[::-1]); bm.faces.new(vb)
    for i in range(n):
        j=(i+1)%n
        bm.faces.new((va[i],va[j],vb[j],vb[i]))
def finish(ob, mat, scale=0.2, smooth=True, angle=0.7):
    ob.data.materials.clear(); ob.data.materials.append(mat)
    bpy.context.view_layer.objects.active = ob
    for o in bpy.context.selected_objects: o.select_set(False)
    ob.select_set(True)
    bm = bmesh.new(); bm.from_mesh(ob.data)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(ob.data); bm.free()
    if smooth:
        bpy.ops.object.shade_smooth()
        try: bpy.ops.object.shade_auto_smooth(angle=angle)
        except Exception as e: pass
    box_uv(ob, scale)
