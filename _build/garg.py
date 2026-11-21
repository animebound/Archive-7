
import sys, math, bpy, bmesh, random
sys.path.insert(0, r"C:\Users\Kevin\Desktop\Archive 7\_build")
from helpers import *
from mathutils import Vector

def build_gargoyle(voxel=0.085, disp=0.10):
    for o in list(bpy.data.objects):
        if o.name.startswith("Ch4_Gargoyle") or o.name.startswith("G_"): bpy.data.objects.remove(o, do_unlink=True)
    coll = get_coll("Gargoyle")
    TEX = r"C:\Users\Kevin\Desktop\Archive 7\Chapter 4 The Blackwood University\Lobby_Area\Textures"
    stone = mat_image("Ch4_Stone", TEX + r"\Ch4_Stone_Albedo.png", 0.9)
    random.seed(4)
    bm = bmesh.new()
    S = lambda c, r, rot=(0,0,0), seg=28, rings=18: sphere(bm, c, r, rot, seg, rings)
    # --- torso: hunched crouch, leaning forward (front = -Y)
    S((0, 0.9, 4.0), (2.2, 1.9, 2.3), (0.35,0,0))      # chest/back mass
    S((0, 1.7, 3.0), (2.0, 1.6, 1.8))                  # rump
    S((0, -0.2, 4.5), (1.9, 1.5, 1.7))                 # shoulders/upper chest
    # spine ridge
    for i in range(7):
        t = i/6
        S((0, 2.0 - 1.0*t*0 + 0.2*t, 5.2 - 1.4*t), (0.35, 0.4, 0.3))
    # --- haunches & hind legs
    for sx in (-1,1):
        S((sx*2.35, 1.6, 2.6), (1.25, 1.8, 1.6))        # thigh
        tube(bm, (sx*2.3, 0.6, 2.3), (sx*2.1, -1.2, 2.0), 0.9, 0.55, 14)   # shin forward
        S((sx*2.1, -1.9, 2.15), (0.85, 1.35, 0.4))      # foot
        for k in (-1,0,1):                              # toes
            tube(bm, (sx*2.1+k*0.55, -2.3, 2.1), (sx*2.1+k*0.62, -3.1, 2.05), 0.22, 0.14, 8)
    # --- arms (elbows out, hands planted on the plinth edge)
    for sx in (-1,1):
        S((sx*2.2, -0.6, 4.7), (1.0, 1.0, 1.0))         # shoulder ball
        tube(bm, (sx*2.2, -0.6, 4.7), (sx*2.85, -1.7, 3.5), 0.85, 0.65, 14)   # upper arm
        S((sx*2.85, -1.7, 3.5), (0.7,0.7,0.7))          # elbow
        tube(bm, (sx*2.85, -1.7, 3.5), (sx*1.9, -3.1, 2.55), 0.62, 0.45, 14)   # forearm
        S((sx*1.9, -3.2, 2.45), (0.75, 0.85, 0.4))      # palm/hand
        # fingers (4) splayed forward
        for k,off in enumerate((-0.62,-0.2,0.22,0.62)):
            a = off*0.6
            p0 = Vector((sx*1.9+off, -3.6, 2.4))
            p1 = p0 + Vector((math.sin(a)*0.5, -0.9, -0.12))
            p2 = p1 + Vector((math.sin(a)*0.5, -0.55, -0.2))
            tube(bm, p0, p1, 0.2, 0.16, 8); tube(bm, p1, p2, 0.16, 0.1, 8)
    # --- neck & head
    S((0, -1.3, 5.6), (1.2, 1.2, 1.0))                  # neck
    S((0, -2.0, 6.6), (1.55, 1.45, 1.4))                # cranium
    S((0, -2.1, 7.35), (1.3, 1.1, 0.6))                 # forehead dome
    # brow ridges (heavy, angry)
    for sx in (-1,1):
        S((sx*0.78, -3.15, 6.95), (0.75, 0.42, 0.28), (0.0,0.0,sx*-0.35))
        S((sx*1.35, -2.7, 6.6), (0.5,0.7,0.5))          # cheekbone
        S((sx*0.72, -3.1, 6.55), (0.34,0.2,0.26))       # eyeball in socket
    # snout / nose
    S((0, -3.55, 6.15), (0.75, 0.75, 0.65))
    S((0, -4.1, 6.15), (0.55, 0.45, 0.4))               # nose tip
    for sx in (-1,1): S((sx*0.45, -4.3, 6.1), (0.22,0.2,0.2))   # nostrils bump
    # upper lip / jowls
    for sx in (-1,1): S((sx*0.9, -3.4, 5.65), (0.62,0.62,0.4))
    # lower jaw (open, snarling)
    S((0, -2.9, 5.0), (0.95, 0.95, 0.45), (0.5,0,0))
    S((0, -3.5, 4.75), (0.7, 0.55, 0.3))                # chin
    for sx in (-1,1): S((sx*1.05, -2.5, 5.3), (0.4,0.9,0.4))   # jaw angle
    # ears — big pointed
    for sx in (-1,1):
        tube(bm, (sx*1.15, -1.8, 7.3), (sx*2.4, -1.6, 9.2), 0.62, 0.05, 12)
    bm.normal_update()
    body = new_obj("G_Body", bm, coll)
    # plinth
    bp = bmesh.new()
    box(bp, (0,0.4,1.0), (8.0,7.4,2.0))
    bmesh.ops.bevel(bp, geom=bp.edges[:], offset=0.15, segments=2, affect='EDGES')
    plinth = new_obj("G_Plinth", bp, coll)
    # voxel remesh body into one sculpted mass
    for o in bpy.context.selected_objects: o.select_set(False)
    body.select_set(True); bpy.context.view_layer.objects.active = body
    m = body.modifiers.new("remesh","REMESH"); m.mode='VOXEL'; m.voxel_size=voxel; m.adaptivity=0.0
    apply_all_mods(body)
    # sculpt-like surface: displace with noise (stone weathering) — work on smooth normals
    tex = bpy.data.textures.get("G_Noise") or bpy.data.textures.new("G_Noise","CLOUDS")
    tex.noise_scale = 0.35; tex.noise_depth = 3
    d = body.modifiers.new("disp","DISPLACE"); d.texture=tex; d.strength=disp; d.mid_level=0.5
    tex2 = bpy.data.textures.get("G_Noise2") or bpy.data.textures.new("G_Noise2","CLOUDS")
    tex2.noise_scale = 1.4; tex2.noise_depth = 2
    d2 = body.modifiers.new("disp2","DISPLACE"); d2.texture=tex2; d2.strength=disp*1.3; d2.mid_level=0.5
    apply_all_mods(body)
    return body, plinth
