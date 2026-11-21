
import sys, math, bpy, bmesh
sys.path.insert(0, r"C:\Users\Kevin\Desktop\Archive 7\_build")
from helpers import *
def build_pillar(lobe_amp=0.40):
    for o in list(bpy.data.objects):
        if o.name.startswith("Ch4_Pillar") or o.name.startswith("Pillar_"): bpy.data.objects.remove(o, do_unlink=True)
    coll = get_coll("Pillar")
    TEX = r"C:\Users\Kevin\Desktop\Archive 7\Chapter 4 The Blackwood University\Lobby_Area\Textures"
    stone = mat_image("Ch4_Stone", TEX + r"\Ch4_Stone_Albedo.png", 0.9)
    def smooth(a,b,x):
        t = min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
    NF = 16; SEG = NF*6
    def radius(z, th):
        if z < 1.4: r = 1.9
        elif z < 3.0:
            t = (z-1.4)/1.6
            if t < 0.35: r = 1.5 + 0.5*math.sin(t/0.35*math.pi*0.5+0.0)**0.5
            elif t < 0.65: r = 1.62 - 0.12*math.sin((t-0.35)/0.3*math.pi)
            else: r = 1.5 + 0.38*math.sin((t-0.65)/0.35*math.pi)**0.6
            r = max(r, 1.5)
        elif z < 31.0:
            t = (z-3.0)/28.0
            r = 1.5 - 0.10*smooth(0.35,1.0,t)
            depth = 0.26*smooth(4.0,5.6,z)*(1-smooth(28.6,30.2,z))
            g = max(0.0, min(1.0, math.cos(NF*th)*1.5)); g = g*g*(3-2*g)
            r -= depth*g
        elif z < 32.2:
            t = (z-31.0)/1.2
            r = 1.40 + 0.38*math.sin(t*math.pi)**0.7
        elif z < 35.0:
            t = (z-32.2)/2.8
            base = 1.40 + 0.80*(t**0.8)
            lobe = 0.0
            if 0.08 < t < 0.90:
                lt = (t-0.08)/0.82
                lobe = lobe_amp*max(0.0, math.cos(8*th))**2.5 * math.sin(lt*math.pi*0.9)**0.8 * (1.0 + 1.1*lt)
            r = base + lobe
        else:
            r = 2.2
        return r
    zs = []
    zs += [0.0, 0.7]
    zs += [1.4 + 1.6*i/16 for i in range(0,17)]
    zs += [3.0 + 0.5*i for i in range(1,5)]
    zs += [5.0 + 26.0*i/30 for i in range(0,31)]
    zs += [31.0 + 1.2*i/6 for i in range(0,7)]
    zs += [32.2 + 2.8*i/32 for i in range(1,33)]
    zs = sorted(set(round(z,4) for z in zs))
    bm = bmesh.new(); rings = []
    for z in zs:
        ring = []
        for i in range(SEG):
            th = 2*math.pi*i/SEG; r = radius(z, th)
            ring.append(bm.verts.new((r*math.cos(th), r*math.sin(th), z)))
        rings.append(ring)
    for a,b in zip(rings[:-1], rings[1:]):
        for i in range(SEG):
            j = (i+1)%SEG
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    body = new_obj("Pillar_Body", bm, coll)
    def chamfer_box(name, center, size, bevel):
        bm = bmesh.new(); box(bm, center, size)
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=2, affect='EDGES')
        return new_obj(name, bm, coll)
    plinth = chamfer_box("Pillar_Plinth", (0,0,0.7), (4.3,4.3,1.4), 0.12)
    abacus = chamfer_box("Pillar_Abacus", (0,0,35.5), (4.9,4.9,1.0), 0.14)
    step = chamfer_box("Pillar_Step", (0,0,0.2), (4.7,4.7,0.4), 0.06)
    for o in (body, plinth, abacus, step):
        bpy.context.view_layer.objects.active = o
        bpy.ops.object.shade_smooth()
        assign(o, stone)
    for o in bpy.context.selected_objects: o.select_set(False)
    for o in (body, plinth, abacus, step): o.select_set(True)
    bpy.context.view_layer.objects.active = body
    bpy.ops.object.join()
    body = bpy.context.view_layer.objects.active
    body.name = "Ch4_Pillar"; body.data.name = "Ch4_Pillar"
    box_uv(body, 0.12)
    try:
        bpy.ops.object.shade_auto_smooth(angle=0.7)
    except Exception as e:
        print('autosmooth', e)
    return body
