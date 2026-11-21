
import sys, math, bpy, bmesh
sys.path.insert(0, r"C:\Users\Kevin\Desktop\Archive 7\_build")
from helpers import *
from mathutils import Vector

def apath(A, ZS, d, xoff=0.0, narc=20, floor=0.0):
    C = A; r = A + C + d
    pts = [(xoff-(A+d), floor), (xoff-(A+d), ZS)]
    th0 = math.acos(-C / r)
    for i in range(1, narc+1):
        th = math.pi - (math.pi - th0) * i / narc
        pts.append((xoff + C + r*math.cos(th) - 0.0, ZS + r*math.sin(th)))
    right = [(2*xoff - x, z) for (x, z) in pts[::-1]]
    return pts + right[1:]

def pband(bm, A, ZS, d0, d1, y0, y1, xoff=0.0, floor=0.0, narc=20):
    P0 = apath(A,ZS,d0,xoff,narc,floor); P1 = apath(A,ZS,d1,xoff,narc,floor)
    n = len(P0)
    V = lambda p,y: bm.verts.new((p[0], y, p[1]))
    f0i=[V(p,y0) for p in P0]; f0o=[V(p,y0) for p in P1]; f1i=[V(p,y1) for p in P0]; f1o=[V(p,y1) for p in P1]
    for k in range(n-1):
        bm.faces.new((f0i[k], f0o[k], f0o[k+1], f0i[k+1]))
        bm.faces.new((f1i[k+1], f1o[k+1], f1o[k], f1i[k]))
        bm.faces.new((f0i[k+1], f1i[k+1], f1i[k], f0i[k]))
        bm.faces.new((f0o[k], f1o[k], f1o[k+1], f0o[k+1]))
    for a_i,a_o,b_i,b_o in ((f0i[0],f0o[0],f1i[0],f1o[0]),(f0i[-1],f0o[-1],f1i[-1],f1o[-1])):
        bm.faces.new((a_i,a_o,b_o,b_i))

def torus(bm, c, R, r, seg=24, rseg=8, axis='Y'):
    M = Matrix.Translation(c) if False else None
    from mathutils import Matrix
    rot = Matrix.Rotation(math.pi/2, 4, 'X') if axis=='Y' else Matrix.Identity(4)
    verts = []
    for i in range(seg):
        a = 2*math.pi*i/seg
        ring = []
        for j in range(rseg):
            b = 2*math.pi*j/rseg
            x = (R + r*math.cos(b))*math.cos(a); y = (R + r*math.cos(b))*math.sin(a); z = r*math.sin(b)
            v = rot @ Vector((x,y,z)) + Vector(c)
            ring.append(bm.verts.new(v))
        verts.append(ring)
    for i in range(seg):
        for j in range(rseg):
            bm.faces.new((verts[i][j], verts[(i+1)%seg][j], verts[(i+1)%seg][(j+1)%rseg], verts[i][(j+1)%rseg]))

def build_window():
    for o in list(bpy.data.objects):
        if o.name.startswith("Ch4_Window") or o.name.startswith("W_"): bpy.data.objects.remove(o, do_unlink=True)
    coll = get_coll("Window")
    TEX = r"C:\Users\Kevin\Desktop\Archive 7\Chapter 4 The Blackwood University\Lobby_Area\Textures"
    stone = mat_image("Ch4_Stone", TEX + r"\Ch4_Stone_Albedo.png", 0.9)
    A, ZS = 4.2, 11.0
    bm = bmesh.new()
    # frame: inner reveal + outer moulding
    pband(bm, A, ZS, 0.0, 0.9, -1.2, 1.2, floor=0.0)
    pband(bm, A, ZS, 0.9, 1.9, -0.8, 1.2, floor=0.0)
    # lancet heads and mullions
    lw = 1.2
    for xc in (-2.8, 0.0, 2.8):
        pband(bm, lw, 10.6, -0.02, 0.28, -0.35, 0.35, xoff=xc, floor=0.0, narc=14)
        # inner cusps in each lancet
        tube(bm, (xc, -0.2, 10.6+lw*1.1), (xc, -0.2, 10.6+lw*1.1-0.9), 0.32, 0.02, 6)
    for xc in (-1.4, 1.4):
        box(bm, (xc, 0.0, 6.3), (0.5, 0.8, 12.6))
        tube(bm, (xc,0,0.0), (xc,0,0.3), 0.5, 0.5, 8)
    # tracery in the head: ring with foils
    zc = 15.1
    torus(bm, (0, -0.1, zc), 1.75, 0.22, 28, 8)
    for k in range(6):
        a = k*math.pi/3
        torus(bm, (math.cos(a)*0.95, -0.1, zc+math.sin(a)*0.95), 0.62, 0.14, 14, 6)
        tube(bm, (0,-0.1,zc), (math.cos(a)*1.6, -0.1, zc+math.sin(a)*1.6), 0.07, 0.07, 5)
    torus(bm, (0,-0.1,zc), 0.0, 0.0001, 3, 3) if False else None
    sphere(bm, (0,-0.1,zc), (0.35,0.25,0.35), (0,0,0), 10, 8)
    # transoms
    box(bm, (0, 0.0, 8.2), (8.6, 0.6, 0.35))
    # sill + hood label
    box(bm, (0, -0.4, -0.25), (12.4, 3.0, 0.7))
    box(bm, (0, -1.0, 0.25), (11.2, 2.0, 0.4))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=0.001)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    fr = new_obj("Ch4_Window", bm, coll)
    fr.data.materials.append(stone)
    bpy.context.view_layer.objects.active = fr
    bpy.ops.object.shade_smooth()
    box_uv(fr, 0.16)
    try: bpy.ops.object.shade_auto_smooth(angle=0.8)
    except Exception as e: print(e)
    # glass pane (separate mesh, thin)
    bg = bmesh.new()
    P = apath(A, ZS, 0.0, 0.0, 20, 0.0)
    vs = [bg.verts.new((x, 0.0, z)) for x,z in P]
    bg.faces.new(vs)
    bmesh.ops.triangulate(bg, faces=bg.faces[:])
    gl = new_obj("Ch4_Window_Glass", bg, coll)
    sol = gl.modifiers.new("s","SOLIDIFY"); sol.thickness=0.12; sol.offset=0
    bpy.context.view_layer.objects.active = gl
    apply_all_mods(gl)
    gm = bpy.data.materials.get("Ch4_WindowGlass") or bpy.data.materials.new("Ch4_WindowGlass")
    gm.diffuse_color = (0.55,0.65,0.75,0.35)
    gl.data.materials.append(gm)
    return fr, gl
