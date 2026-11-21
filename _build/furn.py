
import sys, math, bpy, bmesh
sys.path.insert(0, r"C:\Users\Kevin\Desktop\Archive 7\_build")
from helpers import *
from mathutils import Vector

def end_panel(bm, xc, thick, depth, height, notch_w, notch_h, bev=0.05):
    hd = depth/2
    prof = [(-hd,0),( -hd,height),(hd,height),(hd,0),(notch_w,0),(notch_w,notch_h*0.55)]
    # pointed arch notch (two circular arcs)
    n = 10
    arc_r = notch_w*2
    for i in range(1,n):
        t = i/n
        # right arc centre at (-notch_w, h0): from (notch_w,h0) to apex (0, h0+sqrt(arc_r^2-notch_w^2))
        h0 = notch_h*0.55
        th0 = math.acos(notch_w/arc_r)  # angle where x=0 from centre (-notch_w)
        th = (t)*th0 if False else (math.acos((notch_w+notch_w)/arc_r) )*(1-t)
        # parametrise from angle at x=notch_w (th_a) to angle at x=0 (th_b)
        th_a = math.acos((notch_w+notch_w)/arc_r) if (2*notch_w)/arc_r<=1 else 0
        th_b = math.acos(notch_w/arc_r)
        thx = th_a + (th_b-th_a)*t
        prof.append((-notch_w + arc_r*math.cos(thx), h0 + arc_r*math.sin(thx)))
    h0 = notch_h*0.55
    th_b = math.acos(notch_w/arc_r)
    prof.append((0, h0 + arc_r*math.sin(th_b)))
    left = [(-x, z) for (x,z) in prof[5:][::-1] if True]
    # assemble: bottom-left up, top, down right, notch right side up to apex, down left side
    outer = [(-hd,0),(-hd,height),(hd,height),(hd,0)]
    notch_r = [(notch_w,0)] + prof[5:]                   # right side bottom -> apex
    notch_l = [(-x,z) for (x,z) in notch_r[::-1]][1:]    # apex -> left bottom (skip apex dup handled)
    pts = outer + notch_r + notch_l[1:]
    verts = [bm.verts.new((xc-thick/2, y, z)) for (y,z) in pts]
    f = bm.faces.new(verts)
    res = bmesh.ops.extrude_face_region(bm, geom=[f])
    nv = [e for e in res['geom'] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(thick,0,0), verts=nv)

def build_furniture():
    for o in list(bpy.data.objects):
        if o.name.startswith("Ch4_Desk") or o.name.startswith("Ch4_Bench"): bpy.data.objects.remove(o, do_unlink=True)
    coll = get_coll("Furniture")
    TEX = r"C:\Users\Kevin\Desktop\Archive 7\Chapter 4 The Blackwood University\Lobby_Area\Textures"
    wood = mat_image("Ch4_Wood", TEX + r"\Ch4_Wood_Albedo.png", 0.7)
    # ---------- desk (8 wide, top at z=3.4)
    bm = bmesh.new()
    box(bm, (0,0,3.2), (8.0,2.8,0.4))                    # top
    box(bm, (0,1.25,3.65), (8.0,0.3,0.5))                # rear ledge
    box(bm, (0,0.15,3.46), (7.2,0.18,0.08))              # pen groove rail
    box(bm, (0,-1.28,2.75), (7.4,0.28,0.55))             # front apron
    box(bm, (0, 0.0, 1.25), (7.0,2.0,0.28))              # book shelf
    for sx in (-1,1):
        end_panel(bm, sx*3.55, 0.45, 2.4, 3.0, 0.85, 1.7)
        box(bm, (sx*3.55, 0, 3.0), (0.7, 3.0, 0.3))      # cap rail
    box(bm, (0,0,0.6), (7.0,0.5,0.45))                   # stretcher
    # carved panel strips on the apron
    for i in range(-3,4):
        box(bm, (i*1.0,-1.45,2.75), (0.5,0.1,0.35))
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=0.035, segments=1, affect='EDGES')
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    desk = new_obj("Ch4_Desk", bm, coll)
    # ---------- bench (seat top at z=2.0), placed in front (-Y) of the desk
    bb = bmesh.new()
    box(bb, (0,-2.7,1.85), (8.0,1.3,0.3))
    box(bb, (0,-2.7,1.5), (7.0,0.35,0.3))                # under-rail
    for sx in (-1,1):
        # bench trestle: reuse panel then shift in y
        tmp = bmesh.new()
        end_panel(tmp, sx*3.4, 0.4, 1.15, 1.7, 0.4, 0.8)
        for v in tmp.verts: v.co.y -= 2.7
        me = bpy.data.meshes.new("t"); tmp.to_mesh(me); tmp.free()
        bb.from_mesh(me); bpy.data.meshes.remove(me)
    box(bb, (0,-2.7,0.4), (6.8,0.35,0.3))
    bmesh.ops.bevel(bb, geom=bb.edges[:], offset=0.035, segments=1, affect='EDGES')
    bmesh.ops.recalc_face_normals(bb, faces=bb.faces)
    bench = new_obj("Ch4_Bench", bb, coll)
    for o in (desk, bench):
        o.data.materials.append(wood)
        bpy.context.view_layer.objects.active = o
        bpy.ops.object.shade_smooth()
        box_uv(o, 0.22)
        try: bpy.ops.object.shade_auto_smooth(angle=0.6)
        except Exception as e: print(e)
    return desk, bench
