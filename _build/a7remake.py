
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix

ROOT = r"C:\Users\Kevin\Desktop\Archive 7\Remakes_Nov15"
COLORS = {
    "Brass": ((0.86, 0.58, 0.16), 1.0, 0.3), "Gold": ((0.92, 0.66, 0.16), 1.0, 0.25), "Iron": ((0.09, 0.085, 0.08), 0.9, 0.55),
    "Wax": ((0.95, 0.9, 0.78), 0.0, 0.5), "Flame": ((1.0, 0.55, 0.15), 0.0, 0.5), "LightMarker": ((1, 1, 0.6), 0, 0.5),
    "Glass": ((0.75, 0.85, 0.9), 0.0, 0.05), "Crystal": ((0.85, 0.92, 1.0), 0.0, 0.02), "Marble": ((0.93, 0.91, 0.87), 0.0, 0.25),
    "Stone": ((0.36, 0.34, 0.32), 0.0, 0.8), "Plant": ((0.18, 0.42, 0.12), 0.0, 0.7), "Wood": ((0.42, 0.22, 0.1), 0.0, 0.6),
    "DarkWood": ((0.2, 0.1, 0.05), 0.0, 0.6), "Metal": ((0.55, 0.55, 0.57), 1.0, 0.4), "Steel": ((0.72, 0.74, 0.77), 1.0, 0.3),
    "Rust": ((0.45, 0.2, 0.08), 0.6, 0.8), "Brick": ((0.55, 0.2, 0.12), 0.0, 0.9), "Coal": ((0.05, 0.05, 0.05), 0.0, 0.9),
    "Fire": ((1.0, 0.35, 0.05), 0.0, 0.5), "Leather": ((0.12, 0.35, 0.3), 0.0, 0.6), "Fabric": ((0.12, 0.38, 0.42), 0.0, 0.9),
    "Plastic": ((0.85, 0.87, 0.88), 0.0, 0.4), "Rubber": ((0.06, 0.06, 0.06), 0.0, 0.9), "Paper": ((0.92, 0.9, 0.82), 0.0, 0.9),
    "Label": ((0.8, 0.1, 0.1), 0.0, 0.5), "Bottle": ((0.25, 0.55, 0.3), 0.0, 0.1), "Laminate": ((0.65, 0.7, 0.72), 0.0, 0.4),
}

class Prop:
    def __init__(self, name, chapter):
        self.name = name
        self.chapter = chapter
        self.parts = {}
        for o in list(bpy.data.objects):
            bpy.data.objects.remove(o, do_unlink=True)
        for m in list(bpy.data.meshes):
            if m.users == 0:
                bpy.data.meshes.remove(m)
        for c in list(bpy.data.collections):
            bpy.data.collections.remove(c)
        self.col = bpy.data.collections.new("Remake_" + name)
        bpy.context.scene.collection.children.link(self.col)
    def bm(self, piece, mat):
        key = self.name + "_" + piece + "__" + mat
        if key not in self.parts:
            self.parts[key] = bmesh.new()
        return self.parts[key]
    def finish(self, smooth_angle=35):
        objs = []
        for key, bm in self.parts.items():
            bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0005)
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            me = bpy.data.meshes.new(key)
            bm.to_mesh(me); bm.free()
            ob = bpy.data.objects.new(key, me)
            self.col.objects.link(ob)
            for p in me.polygons:
                p.use_smooth = True
            try:
                me.set_sharp_from_angle(angle=math.radians(smooth_angle))
            except Exception:
                pass
            mname = key.split("__")[-1]
            mat = bpy.data.materials.get("A7_" + mname) or bpy.data.materials.new("A7_" + mname)
            c, met, rough = COLORS.get(mname, ((0.6, 0.6, 0.6), 0, 0.5))
            mat.diffuse_color = (*c, 1)
            mat.metallic = met; mat.roughness = rough
            me.materials.append(mat)
            objs.append(ob)
        self.objs = objs
        lo = Vector((1e9,) * 3); hi = Vector((-1e9,) * 3)
        for o in objs:
            for v in o.data.vertices:
                lo = Vector(map(min, lo, v.co)); hi = Vector(map(max, hi, v.co))
        shift = Matrix.Translation(Vector((-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, -lo.z)))
        for o in objs:
            o.data.transform(shift)
        self.size = hi - lo
        return self
    def fit(self, w, h, d):
        s = Matrix.Diagonal((w / self.size.x, d / self.size.y, h / self.size.z, 1))
        for o in self.objs:
            o.data.transform(s)
        self.size = Vector((w, d, h))
        return self
    def export(self):
        out = os.path.join(ROOT, self.chapter, self.name)
        objdir = os.path.join(out, "OBJ")
        os.makedirs(objdir, exist_ok=True)
        for o in bpy.context.selected_objects:
            o.select_set(False)
        for o in self.objs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = self.objs[0]
        bpy.ops.export_scene.fbx(filepath=os.path.join(out, self.name + ".fbx"), use_selection=True, object_types={'MESH'}, mesh_smooth_type='FACE', axis_forward='-Z', axis_up='Y')
        report = []
        total = 0
        for o in self.objs:
            for x in bpy.context.selected_objects:
                x.select_set(False)
            o.select_set(True)
            bpy.context.view_layer.objects.active = o
            bpy.ops.wm.obj_export(filepath=os.path.join(objdir, o.name + ".obj"), export_selected_objects=True, export_materials=False, forward_axis='NEGATIVE_Z', up_axis='Y')
            tris = sum(len(p.vertices) - 2 for p in o.data.polygons)
            total += tris
            d = o.dimensions
            report.append("%s: %.2f x %.2f x %.2f studs (W x H x D), %d tris" % (o.name, d.x, d.z, d.y, tris))
        report.append("TOTAL %s: %.2f x %.2f x %.2f studs, %d tris" % (self.name, self.size.x, self.size.z, self.size.y, total))
        print("\n".join(report))
        return report
    def preview(self, cam_dir=(0.6, -1.0, 0.45), res=700):
        sc = bpy.context.scene
        for o in list(bpy.data.objects):
            if o.type in ('CAMERA', 'LIGHT'):
                bpy.data.objects.remove(o, do_unlink=True)
        cam = bpy.data.objects.new("PreviewCam", bpy.data.cameras.new("PreviewCam"))
        sc.collection.objects.link(cam)
        c = Vector((0, 0, self.size.z / 2))
        r = max(self.size) * 1.9
        cam.location = c + Vector(cam_dir).normalized() * r
        cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
        cam.data.lens = 50
        sc.camera = cam
        for loc, e in (((-1, -1.2, 1.5), 2.5), ((1.2, -0.6, 0.8), 1.2), ((0, 1.5, 1.2), 1.5)):
            l = bpy.data.objects.new("PreviewLight", bpy.data.lights.new("PreviewLight", 'POINT'))
            l.data.energy = e * 220 * max(self.size) ** 2
            l.location = c + Vector(loc) * max(self.size) * 1.4
            sc.collection.objects.link(l)
        w = sc.world or bpy.data.worlds.new("World")
        sc.world = w
        w.use_nodes = True
        w.node_tree.nodes["Background"].inputs[0].default_value = (0.03, 0.03, 0.035, 1)
        sc.render.engine = 'BLENDER_EEVEE'
        sc.render.resolution_x = sc.render.resolution_y = res
        for o in self.objs:
            m = o.data.materials[0]
            m.use_nodes = True
            b = m.node_tree.nodes.get("Principled BSDF")
            if b:
                b.inputs["Base Color"].default_value = m.diffuse_color
                b.inputs["Metallic"].default_value = m.metallic
                b.inputs["Roughness"].default_value = m.roughness
                if m.name in ("A7_Flame", "A7_Fire"):
                    b.inputs["Emission Color"].default_value = m.diffuse_color
                    b.inputs["Emission Strength"].default_value = 6
                if m.name in ("A7_Glass", "A7_Crystal", "A7_Bottle"):
                    b.inputs["Transmission Weight"].default_value = 0.85
        p = os.path.join(ROOT, self.chapter, self.name, self.name + "_Preview.png")
        sc.render.filepath = p
        bpy.ops.render.render(write_still=True)
        return p

def lathe(bm, prof, seg=16, centre=(0, 0, 0), cap_bottom=True, cap_top=True):
    c = Vector(centre)
    rings = []
    for r, z in prof:
        if r < 1e-4:
            rings.append([bm.verts.new(c + Vector((0, 0, z)))])
        else:
            rings.append([bm.verts.new(c + Vector((math.cos(k / seg * 2 * math.pi) * r, math.sin(k / seg * 2 * math.pi) * r, z))) for k in range(seg)])
    for a, b in zip(rings[:-1], rings[1:]):
        if len(a) == 1 and len(b) == 1:
            continue
        if len(a) == 1:
            for k in range(seg):
                bm.faces.new((a[0], b[k], b[(k + 1) % seg]))
        elif len(b) == 1:
            for k in range(seg):
                bm.faces.new((a[k], b[0], a[(k + 1) % seg]))
        else:
            for k in range(seg):
                bm.faces.new((a[k], b[k], b[(k + 1) % seg], a[(k + 1) % seg]))
    if cap_bottom and len(rings[0]) > 1:
        bm.faces.new(list(reversed(rings[0])))
    if cap_top and len(rings[-1]) > 1:
        bm.faces.new(rings[-1])

def box(bm, centre, size, rot=None):
    r = bmesh.ops.create_cube(bm, size=1.0)
    vs = r['verts']
    bmesh.ops.scale(bm, vec=Vector(size), verts=vs)
    if rot:
        bmesh.ops.rotate(bm, verts=vs, cent=Vector(), matrix=rot)
    bmesh.ops.translate(bm, verts=vs, vec=Vector(centre))
    return vs

def bevbox(bm, centre, size, bev=0.05, rot=None):
    tmp = bmesh.new()
    vs = box(tmp, (0, 0, 0), size)
    bmesh.ops.bevel(tmp, geom=list(tmp.edges), offset=min(bev, min(size) * 0.45), segments=1, affect='EDGES')
    me = bpy.data.meshes.new("_tmp")
    tmp.to_mesh(me); tmp.free()
    m = Matrix.Translation(Vector(centre)) @ (rot.to_4x4() if rot else Matrix())
    me.transform(m)
    bm.from_mesh(me)
    bpy.data.meshes.remove(me)

def cyl(bm, a, b, r, seg=10, r2=None, caps=True):
    a, b = Vector(a), Vector(b)
    d = b - a
    res = bmesh.ops.create_cone(bm, cap_ends=caps, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=d.length)
    q = Vector((0, 0, 1)).rotation_difference(d.normalized())
    bmesh.ops.rotate(bm, verts=res['verts'], cent=Vector(), matrix=q.to_matrix())
    bmesh.ops.translate(bm, verts=res['verts'], vec=(a + b) / 2)

def sphere(bm, c, r, u=12, v=8, scale=(1, 1, 1)):
    res = bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=r)
    bmesh.ops.scale(bm, vec=Vector(scale), verts=res['verts'])
    bmesh.ops.translate(bm, verts=res['verts'], vec=Vector(c))

def torus(bm, c, R, r, seg=16, sides=6, axis=(0, 0, 1), arc=1.0):
    c = Vector(c)
    q = Vector((0, 0, 1)).rotation_difference(Vector(axis).normalized()).to_matrix()
    n = seg + (0 if arc >= 1 else 1)
    rings = []
    for i in range(n):
        a = i / seg * 2 * math.pi * arc
        ctr = Vector((math.cos(a) * R, math.sin(a) * R, 0))
        out = Vector((math.cos(a), math.sin(a), 0))
        rings.append([bm.verts.new(c + q @ (ctr + out * math.cos(k / sides * 2 * math.pi) * r + Vector((0, 0, math.sin(k / sides * 2 * math.pi) * r)))) for k in range(sides)])
    m = n if arc >= 1 else n - 1
    for i in range(m):
        A, B = rings[i], rings[(i + 1) % n]
        for k in range(sides):
            bm.faces.new((A[k], A[(k + 1) % sides], B[(k + 1) % sides], B[k]))

def path_tube(bm, pts, r, sides=6):
    pts = [Vector(p) for p in pts]
    rings = []
    for i, p in enumerate(pts):
        a = pts[max(0, i - 1)]; b = pts[min(len(pts) - 1, i + 1)]
        t = (b - a).normalized()
        up = Vector((0, 0, 1)) if abs(t.z) < 0.9 else Vector((1, 0, 0))
        n = t.cross(up).normalized(); bb = t.cross(n).normalized()
        rr = r[i] if isinstance(r, (list, tuple)) else r
        rings.append([bm.verts.new(p + (n * math.cos(k / sides * 2 * math.pi) + bb * math.sin(k / sides * 2 * math.pi)) * rr) for k in range(sides)])
    for i in range(len(rings) - 1):
        for k in range(sides):
            bm.faces.new((rings[i][k], rings[i][(k + 1) % sides], rings[i + 1][(k + 1) % sides], rings[i + 1][k]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])

def flame(bm, c, h=0.32, r=0.07):
    lathe(bm, [(0, 0), (r * 0.7, h * 0.12), (r, h * 0.35), (r * 0.75, h * 0.6), (r * 0.35, h * 0.85), (0, h)], seg=8, centre=c)
