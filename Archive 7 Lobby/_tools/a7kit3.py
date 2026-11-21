# Archive 7 kit part 3 (Claude 2026-11-11): high-detail helpers
def boolop(target,cutter,op='DIFFERENCE',keep=False):
    md=target.modifiers.new("bo","BOOLEAN"); md.operation=op; md.object=cutter; md.solver='EXACT'
    bpy.context.view_layer.objects.active=target
    for o in bpy.context.selected_objects: o.select_set(False)
    target.select_set(True); bpy.ops.object.modifier_apply(modifier=md.name)
    if not keep: bpy.data.objects.remove(cutter,do_unlink=True)
    return target
def raw_sphere(r,loc,scale=(1,1,1),seg=24,ring=12):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=ring,radius=r,location=loc)
    o=bpy.context.active_object; o.scale=scale; bpy.ops.object.transform_apply(scale=True); return o
def raw_cyl(r,d,loc,rot=(0,0,0),v=16,r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d,location=loc,rotation=[math.radians(a) for a in rot])
    else: bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r2,depth=d,location=loc,rotation=[math.radians(a) for a in rot])
    return bpy.context.active_object
def raw_box(size,loc,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=[math.radians(a) for a in rot])
    o=bpy.context.active_object; o.scale=size; bpy.ops.object.transform_apply(scale=True); return o
def bone_prof(L,rs,r0,r1,ring=4):
    pts=[]
    for k in range(ring+1):
        a=math.pi/2*k/ring; pts.append((max(r0*math.sin(a),0.0),r0*(1-math.cos(a))))
    za=min(r0*2.4,L*.35); zb=max(L-r1*2.4,L*.65)
    pts+= [(lerp(r0,rs,.55),(r0+za)/2),(rs,za),(rs*.97,(za+zb)/2),(rs,zb),(lerp(r1,rs,.55),(L-r1+zb)/2)]
    for k in range(ring+1):
        a=math.pi/2*(1-k/ring); pts.append((max(r1*math.sin(a),0.0),L-r1*(1-math.cos(a))))
    pts[0]=(0,0); pts[-1]=(0,L)
    return pts
def bone(key,p0,p1,rs,r0,r1=None,v=12,sx=1,sy=1):
    p0=Vector(p0);p1=Vector(p1);d=p1-p0;L=d.length
    q=Vector((0,0,1)).rotation_difference(d.normalized())
    return lathe(key,bone_prof(L,rs,r0,r0 if r1 is None else r1),loc=tuple(p0),v=v,quat=q,cap=False,sx=sx,sy=sy)
def organic(o,strength=.03,size=.4,level=1,seed=0):
    if level: m=o.modifiers.new("ss","SUBSURF"); m.levels=level; m.render_levels=level
    tx=bpy.data.textures.new(f"a7n{seed}",'CLOUDS'); tx.noise_scale=size; tx.noise_depth=2
    m=o.modifiers.new("dp","DISPLACE"); m.texture=tx; m.strength=strength; m.mid_level=.5
    return o
def tris(o): return sum(len(p.vertices)-2 for p in o.data.polygons)
def bend_verts(o,fn):
    for v in o.data.vertices: v.co=fn(v.co.copy())
    o.data.update(); return o
