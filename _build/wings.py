
import sys, math, bpy, bmesh
sys.path.insert(0, r"C:\Users\Kevin\Desktop\Archive 7\_build")
from helpers import *
from mathutils import Vector

def build_wings():
    for o in list(bpy.data.objects):
        if o.name.startswith("G_Wing"): bpy.data.objects.remove(o, do_unlink=True)
    coll = get_coll("Gargoyle")
    stone = bpy.data.materials["Ch4_Stone"]
    def bez(p0, c, p1, t): return (1-t)**2*p0 + 2*(1-t)*t*c + t*t*p1
    R = Vector((1.5, 1.9, 5.0)); W = Vector((2.9, 2.4, 8.0))
    tips = [Vector(v) for v in [(3.0,1.3,11.4),(4.5,0.7,10.4),(5.2,1.0,8.4),(4.8,1.7,6.3),(3.3,2.6,4.3)]]
    def rib_pt(i, t):
        T = tips[i]; C = (W+T)/2 + Vector((0.2,-1.1,0.3))
        return bez(W, C, T, t)
    def membrane(sx):
        bm = bmesh.new(); NA, NT = 10, 20
        pairs = [(i, i+1) for i in range(4)] + [(4, 5)]
        for (i,j) in pairs:
            vr = []
            for ia in range(NA+1):
                a = ia/NA; tmax = 1.0 - 0.13*math.sin(a*math.pi); row=[]
                for it in range(NT+1):
                    t = it/NT*tmax
                    Pi = rib_pt(i, t)
                    Pj = rib_pt(j, t) if j < 5 else R.lerp(W, 1.0 - t)
                    P = Pi.lerp(Pj, a)
                    d = Vector((P.x-R.x, 0, P.z-R.z)).length
                    P = P + Vector((0, -0.04*d*d*0.5, 0))
                    row.append(bm.verts.new((sx*P.x, P.y, P.z)))
                vr.append(row)
            for ia in range(NA):
                for it in range(NT):
                    try: bm.faces.new((vr[ia][it], vr[ia+1][it], vr[ia+1][it+1], vr[ia][it+1]))
                    except ValueError: pass
        bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=0.02)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        return bm
    def bones(sx, bm):
        tube(bm, (sx*R.x,R.y,R.z), (sx*W.x,W.y,W.z), 0.42, 0.26, 12)
        sphere(bm, (sx*W.x,W.y,W.z), (0.42,0.42,0.42), (0,0,0), 14, 10)
        sphere(bm, (sx*R.x,R.y,R.z), (0.55,0.55,0.55), (0,0,0), 14, 10)
        for i in range(5):
            prev = rib_pt(i,0); n = 10
            for k in range(1,n+1):
                t = k/n; p = rib_pt(i,t)
                r0 = 0.22*(1-(k-1)/n)+0.05; r1 = 0.22*(1-k/n)+0.05
                tube(bm, (sx*prev.x,prev.y-0.14,prev.z), (sx*p.x,p.y-0.14,p.z), r0, r1, 8)
                prev = p
            tip = rib_pt(i,1.0)
            tube(bm, (sx*tip.x,tip.y-0.14,tip.z), (sx*tip.x+sx*0.08,tip.y-0.3,tip.z+0.4), 0.07, 0.005, 6)
    sheets = []
    for sx in (1,-1):
        bm = membrane(sx)
        if sx == -1: bmesh.ops.reverse_faces(bm, faces=bm.faces)
        ob = new_obj("G_WingSheet_%s"%("R" if sx>0 else "L"), bm, coll)
        sol = ob.modifiers.new("solid","SOLIDIFY"); sol.thickness=0.4; sol.offset=0
        sheets.append(ob)
    bbm = bmesh.new()
    for sx in (1,-1): bones(sx, bbm)
    bo = new_obj("G_WingBones", bbm, coll)
    objs = sheets + [bo]
    tex = bpy.data.textures.get("G_Noise2") or bpy.data.textures.new("G_Noise2","CLOUDS")
    for o in objs:
        bpy.context.view_layer.objects.active = o
        if o is not bo:
            d = o.modifiers.new("disp","DISPLACE"); d.texture=tex; d.strength=0.18; d.mid_level=0.5
        apply_all_mods(o)
        o.data.materials.clear(); o.data.materials.append(stone)
        bpy.ops.object.shade_smooth()
    for o in bpy.context.selected_objects: o.select_set(False)
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = sheets[0]
    bpy.ops.object.join()
    w = bpy.context.view_layer.objects.active
    w.name = "G_Wings"; w.data.name = "G_Wings"
    box_uv(w, 0.18)
    return w
