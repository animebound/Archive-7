
import sys, math, bpy, bmesh
sys.path.insert(0, r"C:\Users\Kevin\Desktop\Archive 7\_build")
from helpers import *
from mathutils import Vector

A, C, ZS = 7.0, 7.0, 16.0   # half opening width, arc centre offset, spring height
R0 = A + C

def arch_path(d, narc=24, floor=0.0):
    """left floor -> left spring -> apex -> right spring -> right floor (list of (x,z))"""
    r = R0 + d
    pts = [(-(A+d), floor), (-(A+d), ZS)]
    th0 = math.acos(-C / r)            # angle where x == 0
    for i in range(1, narc+1):
        th = math.pi - (math.pi - th0) * i / narc
        pts.append((C + r*math.cos(th), ZS + r*math.sin(th)))
    # mirror (skip apex duplicate)
    right = [(-x, z) for (x, z) in pts[::-1]]
    return pts + right[1:]

def band(bm, d0, d1, y0, y1, floor=0.0, narc=24):
    P0 = arch_path(d0, narc, floor); P1 = arch_path(d1, narc, floor)
    n = len(P0)
    def V(p, y): return bm.verts.new((p[0], y, p[1]))
    f0i = [V(p, y0) for p in P0]; f0o = [V(p, y0) for p in P1]
    f1i = [V(p, y1) for p in P0]; f1o = [V(p, y1) for p in P1]
    for k in range(n-1):
        bm.faces.new((f0i[k], f0o[k], f0o[k+1], f0i[k+1]))      # front
        bm.faces.new((f1i[k+1], f1o[k+1], f1o[k], f1i[k]))      # back
        bm.faces.new((f0i[k+1], f1i[k+1], f1i[k], f0i[k]))      # inner
        bm.faces.new((f0o[k], f1o[k], f1o[k+1], f0o[k+1]))      # outer
    for a_i, a_o, b_i, b_o in ((f0i[0], f0o[0], f1i[0], f1o[0]), (f0i[-1], f0o[-1], f1i[-1], f1o[-1])):
        bm.faces.new((a_i, a_o, b_o, b_i))

def path_tangent_normal(d, t_frac_on_arc):
    pass

def build_arch():
    for o in list(bpy.data.objects):
        if o.name.startswith("Ch4_Arch") or o.name.startswith("A_"): bpy.data.objects.remove(o, do_unlink=True)
    coll = get_coll("Arch")
    TEX = r"C:\Users\Kevin\Desktop\Archive 7\Chapter 4 The Blackwood University\Lobby_Area\Textures"
    stone = mat_image("Ch4_Stone", TEX + r"\Ch4_Stone_Albedo.png", 0.9)
    bm = bmesh.new()
    # --- stepped archivolt bands (front-most is innermost)
    for (d0, d1, y0, y1) in [(0.0,1.0,-2.5,2.5),(1.0,2.2,-2.1,2.5),(2.2,3.2,-1.7,2.5),(3.2,4.6,-1.3,2.5)]:
        band(bm, d0, d1, y0, y1, floor=1.2)
    # bevel hard edges for a carved, rolled look
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=0.12, segments=1, affect='EDGES')
    # --- jamb plinths and bases
    for sx in (-1,1):
        for i,(d0,d1,y0) in enumerate([(0.0,1.0,-2.5),(1.0,2.2,-2.1),(2.2,3.2,-1.7),(3.2,4.6,-1.3)]):
            xc = sx*(A + (d0+d1)/2); w = (d1-d0)+0.5
            box(bm, (xc, (y0+2.5)/2 - 0.0, 0.6), (w+0.0, (2.5-y0)+0.5, 1.2))
    # --- clustered colonettes in the jamb recesses with capitals
    for sx in (-1,1):
        for (d, y) in [(1.0,-2.3),(2.2,-1.9),(3.2,-1.5)]:
            x = sx*(A + d)
            tube(bm, (x,y,1.2), (x,y,ZS), 0.42, 0.42, 12)
            tube(bm, (x,y,1.2), (x,y,2.0), 0.62, 0.45, 12)            # base
            tube(bm, (x,y,ZS-0.9), (x,y,ZS+0.6), 0.45, 0.78, 12)      # capital flare
            tube(bm, (x,y,ZS+0.6), (x,y,ZS+1.0), 0.80, 0.80, 12)      # abacus
            for k in range(5):                                         # leaf lobes
                ang = k*2*math.pi/5
                sphere(bm, (x+0.5*math.cos(ang), y+0.5*math.sin(ang), ZS-0.2), (0.22,0.22,0.5), (0,0,0), 6, 4)
    # --- cusps (tracery points) hanging from the intrados
    r = R0
    th0 = math.acos(-C / r)
    for sx in (-1,1):
        for k in (0.30,0.58,0.86):
            th = math.pi - (math.pi - th0)*k
            Pl = Vector((C + r*math.cos(th), 0, ZS + r*math.sin(th)))
            ctr = Vector((C, 0, ZS)); dirn = (ctr - Pl).normalized()
            P = Vector((sx*Pl.x, -2.2, Pl.z)); Dv = Vector((sx*dirn.x, 0, dirn.z))
            tube(bm, P, P + Dv*1.5, 0.5, 0.03, 8)
            sphere(bm, P + Dv*0.45, (0.42,0.42,0.42), (0,0,0), 8, 6)
    # apex cusp
    apex_z = ZS + math.sqrt(r*r - C*C)
    tube(bm, (0,-2.2,apex_z), (0,-2.2,apex_z-1.9), 0.55, 0.03, 8)
    # --- hood-mould crockets along the outer edge + apex finial
    dout = 4.6; ro = R0 + dout; tho = math.acos(-C/ro)
    for sx in (-1,1):
        for k in range(1, 9):
            th = math.pi - (math.pi - tho)*k/9
            Pl = Vector((C + ro*math.cos(th), 0, ZS + ro*math.sin(th)))
            n = Vector((math.cos(th), 0, math.sin(th)))         # outward normal
            P = Vector((sx*Pl.x, -1.3, Pl.z)); Nv = Vector((sx*n.x, 0, n.z))
            tube(bm, P, P + Nv*0.8 + Vector((0,-0.2,0)), 0.3, 0.04, 5)
            sphere(bm, P + Nv*0.25, (0.28,0.22,0.28), (0,0,0), 6, 5)
    apex_o = ZS + math.sqrt(ro*ro - C*C)
    tube(bm, (0,-0.4,apex_o), (0,-0.4,apex_o+2.7), 0.55, 0.04, 8)
    sphere(bm, (0,-0.4,apex_o+0.5), (0.7,0.5,0.7), (0,0,0), 12, 8)
    # --- flanking buttress pinnacles
    for sx in (-1,1):
        bx = sx*(A + 4.6 + 2.2)
        box(bm, (bx, 0.0, 0.6), (4.8, 5.4, 1.2))                      # plinth
        box(bm, (bx, 0.0, 7.7), (3.8, 4.8, 13.0))                     # lower stage
        box(bm, (bx, 0.0, 14.4), (4.5, 5.4, 0.7))                     # string course
        box(bm, (bx, 0.0, 19.0), (3.3, 4.2, 8.6))                     # middle stage
        box(bm, (bx, 0.0, 23.55), (4.0, 4.8, 0.7))
        box(bm, (bx, 0.0, 26.7), (2.6, 3.0, 5.5))                     # pinnacle shaft
        # raised lancet panels on the front face
        for z0, h in ((7.7, 10.0), (19.0, 6.0)):
            box(bm, (bx, -2.55, z0), (1.5, 0.3, h))
            tube(bm, (bx,-2.7,z0+h/2), (bx,-2.7,z0+h/2+1.1), 0.85, 0.02, 4)
        # spire
        tube(bm, (bx, 0.0, 29.45), (bx, 0.0, 34.9), 1.95, 0.05, 4)
        for ed in range(4):
            ang = math.pi/4 + ed*math.pi/2
            for k in range(1,5):
                t = k/5.2
                rr = 1.95*(1-t)
                tube(bm, (bx+math.cos(ang)*rr, math.sin(ang)*rr, 29.45+t*5.45),
                         (bx+math.cos(ang)*(rr+0.55), math.sin(ang)*(rr+0.55), 29.45+t*5.45+0.35), 0.18, 0.02, 4)
        sphere(bm, (bx,0,35.1), (0.45,0.45,0.6), (0,0,0), 10, 8)
        tube(bm, (bx,0,35.4), (bx,0,36.0), 0.12, 0.01, 6)
    # --- steps in front
    for i,(h,yf) in enumerate([(0.4,-5.9),(0.8,-4.8),(1.2,-3.7)]):
        w = 12.0 - i*0.9
        y_back = 2.5 if False else -2.5
        box(bm, (0, (yf+(-2.5))/2, h/2), (2*w, (-2.5-yf), h))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=0.001)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = new_obj("Ch4_Arch", bm, coll)
    ob.data.materials.append(stone)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.shade_smooth()
    box_uv(ob, 0.13)
    try: bpy.ops.object.shade_auto_smooth(angle=0.8)
    except Exception as e: print(e)
    return ob
