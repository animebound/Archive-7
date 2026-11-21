# Archive 7 kit part 2 (Claude 2026-11-11): lathe/seg helpers, extra presets, RGBA textures
P["Linen"]=((140,124,92),(214,198,160),1.3,1,1,(.85,1),0,2.5,((92,70,44),.35))
P["DriedHide"]=((50,34,22),(112,78,50),1.2,1,1,(.7,.9),0,2.5,((30,22,16),.3))
P["PaintWhite"]=((190,186,176),(236,232,224),1.4,1,1,(.55,.8),0,1.0,((140,130,110),.2))
P["PaintRed"]=((90,12,12),(170,30,26),1.4,1,1,(.5,.75),0,1.2,((40,6,6),.25))
P["CrackedTile"]=((70,66,60),(150,144,132),1.3,1,1,(.75,.95),0,3.0,((40,50,34),.2))
def save_rgba(arr,path):
    n=arr.shape[0]
    tmp=bpy.data.images.new("__a7tmp",n,n,alpha=True)
    tmp.pixels.foreach_set(arr.astype(np.float32).ravel()); tmp.filepath_raw=path; tmp.file_format='PNG'; tmp.save()
    bpy.data.images.remove(tmp)
def lathe(key,prof,loc=(0,0,0),sx=1,sy=1,v=24,emit=None,quat=None,rot=(0,0,0),cap=True,alpha=None,bevel=0):
    verts=[];faces=[];m=len(prof)
    for r,z in prof:
        for k in range(v):
            a=2*math.pi*k/v; verts.append((r*math.cos(a)*sx,r*math.sin(a)*sy,z))
    for i in range(m-1):
        for k in range(v):
            k2=(k+1)%v; faces.append((i*v+k,i*v+k2,(i+1)*v+k2,(i+1)*v+k))
    if cap:
        for idx,(rr,zz) in ((0,prof[0]),(m-1,prof[-1])):
            if rr>1e-6:
                c=len(verts); verts.append((0,0,zz))
                for k in range(v):
                    k2=(k+1)%v; a=idx*v+k; b=idx*v+k2
                    faces.append((c,b,a) if idx==0 else (c,a,b))
    me=bpy.data.meshes.new("lathe"); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new("lathe",me); bpy.context.scene.collection.objects.link(o)
    o.location=loc
    if quat is not None: o.rotation_mode='QUATERNION'; o.rotation_quaternion=quat
    else: o.rotation_euler=[math.radians(a) for a in rot]
    bpy.context.view_layer.update()
    bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
    bpy.ops.object.transform_apply(location=False,rotation=True,scale=True)
    bpy.ops.object.shade_smooth() if False else None
    bpy.ops.mesh.customdata_custom_splitnormals_clear() if False else None
    # recalc normals outward
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    return _fin(o,key,emit,bevel,True,alpha)
def seg(key,p0,p1,r0,r1=None,v=12,emit=None,cap=True,sx=1,sy=1):
    p0=Vector(p0);p1=Vector(p1);d=p1-p0;L=d.length
    q=Vector((0,0,1)).rotation_difference(d.normalized())
    return lathe(key,[(r0,0),(r0 if r1 is None else r1,L)],loc=tuple(p0),v=v,emit=emit,quat=q,cap=cap,sx=sx,sy=sy)
def ell(key,r,loc,scale=(1,1,1),seg_=14,emit=None):
    return sphere(key,r,loc,scale=scale,seg=seg_,emit=emit)
def quad_mesh(key,verts,faces,uvs=None,emit=None,alpha=None,name="m",two_sided=True):
    fs=list(faces)
    if two_sided: fs+= [tuple(reversed(f)) for f in faces]
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],fs); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    return _fin(o,key,emit,0,False,alpha)
def plank(key,p0,p1,w,t,roll=0,bevel=.04,emit=None):
    # box spanning p0->p1 with cross-section w x t
    p0=Vector(p0);p1=Vector(p1);d=p1-p0;L=d.length;mid=(p0+p1)/2
    bpy.ops.mesh.primitive_cube_add(size=1,location=mid)
    o=bpy.context.active_object; o.scale=(w,t,L); bpy.ops.object.transform_apply(scale=True)
    q=Vector((0,0,1)).rotation_difference(d.normalized()); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q
    bpy.ops.object.transform_apply(rotation=True)
    if roll:
        o.rotation_euler=(0,0,0)
    return _fin(o,key,emit,bevel,False)
def mirrorx(objs):
    out=[]
    for o in objs:
        n=o.copy(); n.data=o.data.copy(); CUR["coll"].objects.link(n)
        for v in n.data.vertices: v.co.x=-v.co.x if False else v.co.x
        n.scale.x=-1; n.location.x=-o.location.x
        bpy.context.view_layer.objects.active=n; bpy.ops.object.select_all(action='DESELECT'); n.select_set(True)
        bpy.ops.object.transform_apply(location=False,rotation=True,scale=True)
        bm=bmesh.new(); bm.from_mesh(n.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(n.data); bm.free()
        out.append(n)
    return out
