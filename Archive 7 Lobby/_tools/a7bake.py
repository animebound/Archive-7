# Archive 7 bake pipeline (Claude 2026-11-11): procedural grime/crack materials baked to one atlas per asset, like the reskins
SURF={ # c1,c2(0-1 rgb), rough lo/hi, metal, noise scale, crack amount, grime, bump, wear(edge lighten)
 "Bone":((.55,.47,.34),(.86,.80,.66),(.55,.85),0,6,.8,.8,.5,.25),
 "Linen":((.42,.34,.22),(.72,.62,.44),(.8,1),0,9,.15,.9,.6,.1),
 "Hide":((.18,.11,.07),(.42,.29,.18),(.6,.85),0,10,.7,.9,.7,.1),
 "BlackIron":((.035,.033,.034),(.14,.12,.11),(.4,.75),.85,5,.2,.7,.35,.5),
 "RustIron":((.12,.06,.035),(.42,.2,.08),(.6,.95),.5,6,.25,.7,.5,.2),
 "Brass":((.32,.2,.06),(.75,.55,.22),(.25,.55),1,5,.1,.7,.2,.6),
 "Copper":((.3,.12,.06),(.72,.38,.22),(.3,.6),1,5,.1,.6,.2,.5),
 "Steel":((.25,.26,.28),(.6,.62,.65),(.25,.55),1,5,.1,.6,.2,.6),
 "Stone":((.22,.21,.2),(.52,.5,.46),(.75,.95),0,4,.9,.9,.8,.3),
 "MossyStone":((.2,.21,.17),(.48,.47,.42),(.75,.97),0,4,.9,.9,.8,.3),
 "SandStone":((.42,.34,.24),(.72,.62,.48),(.75,.95),0,4,.9,.85,.8,.3),
 "Marble":((.62,.6,.57),(.9,.88,.85),(.2,.45),0,3,.6,.6,.3,.2),
 "Wood":((.12,.07,.04),(.34,.21,.12),(.55,.85),0,3,.5,.8,.6,.2),
 "DeadWood":((.26,.22,.17),(.52,.46,.38),(.7,.92),0,3,.7,.8,.7,.3),
 "Bark":((.08,.06,.045),(.28,.22,.16),(.8,.97),0,4,.9,.9,1.0,.1),
 "Moss":((.07,.13,.04),(.22,.34,.1),(.85,1),0,8,0,.6,.6,0),
 "Wax":((.6,.55,.42),(.88,.84,.7),(.35,.6),0,6,.1,.5,.3,.2),
 "PaintWhite":((.6,.58,.54),(.9,.89,.85),(.45,.75),0,6,.6,.8,.3,.0),
 "PaintRed":((.28,.02,.02),(.6,.06,.05),(.4,.7),0,6,.5,.8,.3,.0),
 "Cloth":((.2,.02,.02),(.45,.06,.05),(.85,1),0,10,.1,.8,.5,.0),
 "Paper":((.55,.46,.3),(.82,.74,.56),(.8,.95),0,8,.3,.7,.3,.0),
 "Rubber":((.015,.014,.014),(.06,.055,.05),(.8,1),0,6,.1,.5,.3,.1),
 "Sand":((.48,.36,.2),(.78,.64,.42),(.9,1),0,20,0,.3,.4,0),
 "Plaster":((.45,.42,.36),(.72,.68,.6),(.85,1),0,5,.8,.8,.5,.1),
 "Ink":((.008,.006,.006),(.03,.02,.02),(.6,.9),0,6,0,.2,.2,0),
}
SKIP=("Glow","Glass")
def proc_mat(kind):
    name="PROC_"+kind; m=bpy.data.materials.get(name)
    if m: return m
    c1,c2,rr,met,sc,crk,grm,bmp,wear=SURF[kind]
    c1=tuple(x**2.2 for x in c1); c2=tuple(x**2.2 for x in c2)
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links
    b=N["Principled BSDF"]
    tc=N.new("ShaderNodeTexCoord"); 
    def noise(s,d=8,r=.6):
        n=N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=s; n.inputs["Detail"].default_value=d; n.inputs["Roughness"].default_value=r
        L.new(tc.outputs["Object"],n.inputs["Vector"]); return n
    n1=noise(sc); n2=noise(sc*.25,4,.5); n3=noise(sc*6,10,.7)
    ramp=N.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].color=(*c1,1); ramp.color_ramp.elements[1].color=(*c2,1)
    ramp.color_ramp.elements[0].position=.25; ramp.color_ramp.elements[1].position=.75
    mixn=N.new("ShaderNodeMath"); mixn.operation='MULTIPLY_ADD'; L.new(n1.outputs[0],mixn.inputs[0]); mixn.inputs[1].default_value=.6; 
    t2=N.new("ShaderNodeMath"); t2.operation='MULTIPLY'; L.new(n2.outputs[0],t2.inputs[0]); t2.inputs[1].default_value=.4; L.new(t2.outputs[0],mixn.inputs[2])
    L.new(mixn.outputs[0],ramp.inputs[0])
    # cracks
    vor=N.new("ShaderNodeTexVoronoi"); vor.feature='DISTANCE_TO_EDGE'; vor.inputs["Scale"].default_value=sc*1.3
    dis=N.new("ShaderNodeVectorMath"); dis.operation='MULTIPLY_ADD'; L.new(n3.outputs["Color"],dis.inputs[0]); dis.inputs[1].default_value=(.35,.35,.35); L.new(tc.outputs["Object"],dis.inputs[2]); L.new(dis.outputs[0],vor.inputs["Vector"])
    ck=N.new("ShaderNodeMapRange"); L.new(vor.outputs["Distance"],ck.inputs[0]); ck.inputs[1].default_value=0; ck.inputs[2].default_value=.035; ck.inputs[3].default_value=crk; ck.inputs[4].default_value=0
    # crack breakup so not every edge cracks
    brk=noise(sc*.6,3,.5); bm=N.new("ShaderNodeMapRange"); L.new(brk.outputs[0],bm.inputs[0]); bm.inputs[1].default_value=.45; bm.inputs[2].default_value=.6
    crack=N.new("ShaderNodeMath"); crack.operation='MULTIPLY'; L.new(ck.outputs[0],crack.inputs[0]); L.new(bm.outputs[0],crack.inputs[1])
    # AO grime + edge wear
    ao=N.new("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value=.35; ao.samples=16
    aom=N.new("ShaderNodeMapRange"); L.new(ao.outputs["AO"],aom.inputs[0]); aom.inputs[3].default_value=1-grm; aom.inputs[4].default_value=1
    geo=N.new("ShaderNodeNewGeometry")
    pw=N.new("ShaderNodeMapRange"); L.new(geo.outputs["Pointiness"],pw.inputs[0]); pw.inputs[1].default_value=.52; pw.inputs[2].default_value=.62; pw.inputs[4].default_value=wear
    c_a=N.new("ShaderNodeMix"); c_a.data_type='RGBA'; c_a.blend_type='MULTIPLY'; L.new(aom.outputs[0],c_a.inputs[0]); L.new(ramp.outputs[0],c_a.inputs[6]); c_a.inputs[7].default_value=(.25,.2,.16,1)
    c_a.inputs[0].default_value=1
    # multiply by ao: use mix factor=1 then second mix with ao value as color
    aoc=N.new("ShaderNodeCombineColor"); L.new(aom.outputs[0],aoc.inputs[0]); L.new(aom.outputs[0],aoc.inputs[1]); L.new(aom.outputs[0],aoc.inputs[2])
    L.new(aoc.outputs[0],c_a.inputs[7])
    c_w=N.new("ShaderNodeMix"); c_w.data_type='RGBA'; c_w.blend_type='SCREEN'; L.new(pw.outputs[0],c_w.inputs[0]); L.new(c_a.outputs[2],c_w.inputs[6]); c_w.inputs[7].default_value=(*[min(1,x*1.5+.1) for x in c2],1)
    c_c=N.new("ShaderNodeMix"); c_c.data_type='RGBA'; L.new(crack.outputs[0],c_c.inputs[0]); L.new(c_w.outputs[2],c_c.inputs[6]); c_c.inputs[7].default_value=(*[x*.25 for x in c1],1)
    fin=c_c.outputs[2]
    if kind.startswith("Mossy"):
        mn=noise(sc*.5,6,.6); mr=N.new("ShaderNodeMapRange"); L.new(mn.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=.5; mr.inputs[2].default_value=.62
        sep=N.new("ShaderNodeSeparateXYZ"); L.new(geo.outputs["Normal"],sep.inputs[0])
        up=N.new("ShaderNodeMapRange"); L.new(sep.outputs[2],up.inputs[0]); up.inputs[1].default_value=-.2; up.inputs[2].default_value=.8
        mm=N.new("ShaderNodeMath"); mm.operation='MULTIPLY'; L.new(mr.outputs[0],mm.inputs[0]); L.new(up.outputs[0],mm.inputs[1])
        mg=N.new("ShaderNodeMix"); mg.data_type='RGBA'; L.new(mm.outputs[0],mg.inputs[0]); L.new(fin,mg.inputs[6]); mg.inputs[7].default_value=(.025,.06,.012,1)
        fin=mg.outputs[2]
    L.new(fin,b.inputs["Base Color"])
    rm=N.new("ShaderNodeMapRange"); L.new(n3.outputs[0],rm.inputs[0]); rm.inputs[3].default_value=rr[0]; rm.inputs[4].default_value=rr[1]; L.new(rm.outputs[0],b.inputs["Roughness"])
    b.inputs["Metallic"].default_value=met
    h=N.new("ShaderNodeMath"); h.operation='SUBTRACT'; L.new(n3.outputs[0],h.inputs[0]); L.new(crack.outputs[0],h.inputs[1])
    bu=N.new("ShaderNodeBump"); bu.inputs["Strength"].default_value=bmp; bu.inputs["Distance"].default_value=.02; L.new(h.outputs[0],bu.inputs["Height"]); L.new(bu.outputs[0],b.inputs["Normal"])
    return m
def setkind(o,kind):
    o.data.materials.clear(); o.data.materials.append(proc_mat(kind)); return o
def flat_mat(name,col,emit=None,alpha=None,rough=.3):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=rough
    if emit: b.inputs["Emission Color"].default_value=(*emit,1); b.inputs["Emission Strength"].default_value=5
    if alpha is not None: b.inputs["Alpha"].default_value=alpha
    return m
def bake_asset(size=1024,samples=6,metal=True):
    coll=CUR["coll"]; asset=CUR["asset"]; folder=CUR["folder"]
    coll.hide_viewport=False
    objs=[o for o in coll.objects if o.type=='MESH' and not any(o.name.endswith("_"+s) for s in SKIP)]
    for o in coll.objects: o.hide_set(False)
    bpy.ops.object.mode_set(mode='OBJECT') if bpy.context.object and bpy.context.object.mode!='OBJECT' else None
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(75),island_margin=.004,area_weight=0,scale_to_bounds=False)
    bpy.ops.uv.pack_islands(rotate=True,margin=.004)
    bpy.ops.object.mode_set(mode='OBJECT')
    imgs={}
    for k,nc in(("Color",False),("Normal",True),("Roughness",True),("Metalness",True)):
        n=f"{asset}_{k}"; im=bpy.data.images.get(n)
        if im: bpy.data.images.remove(im)
        im=bpy.data.images.new(n,size,size,alpha=False,float_buffer=False)
        if nc: im.colorspace_settings.name='Non-Color'
        imgs[k]=im
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=samples; sc.cycles.use_denoising=False
    sc.render.bake.margin=6; sc.render.bake.use_clear=True
    mats=set()
    for o in objs:
        good=[m for m in o.data.materials if m is not None] or [proc_mat("Stone")]
        for i,m in enumerate(o.data.materials):
            if m is None: o.data.materials[i]=good[0]
    for o in objs:
        for m in o.data.materials: mats.add(m)
    def target(img):
        for m in mats:
            nt=m.node_tree; n=nt.nodes.get("__bake") or nt.nodes.new("ShaderNodeTexImage"); n.name="__bake"; n.image=img
            nt.nodes.active=n; n.select=True
    _mv={m.name:m.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value for m in mats}
    for m in mats: m.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value=0
    target(imgs["Color"]); bpy.ops.object.bake(type='DIFFUSE',pass_filter={'COLOR'})
    for m in mats: m.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value=_mv[m.name]
    target(imgs["Normal"]); bpy.ops.object.bake(type='NORMAL',normal_space='TANGENT')
    target(imgs["Roughness"]); bpy.ops.object.bake(type='ROUGHNESS')
    has_metal=any(m.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value>0 for m in mats)
    if has_metal and metal:
        # bake metalness through emission trick
        for m in mats:
            nt=m.node_tree; b=nt.nodes["Principled BSDF"]; v=b.inputs["Metallic"].default_value
            em=nt.nodes.new("ShaderNodeEmission"); em.name="__em"; em.inputs[0].default_value=(v,v,v,1)
            out=nt.nodes["Material Output"]; m["__lk"]=1; nt.links.new(em.outputs[0],out.inputs[0])
        target(imgs["Metalness"]); bpy.ops.object.bake(type='EMIT')
        for m in mats:
            nt=m.node_tree; nt.links.new(nt.nodes["Principled BSDF"].outputs[0],nt.nodes["Material Output"].inputs[0]); nt.nodes.remove(nt.nodes["__em"])
    saved=[]
    for k,im in imgs.items():
        if k=="Metalness" and not (has_metal and metal): continue
        p=os.path.join(folder,f"{asset}_{k}.png"); im.filepath_raw=p; im.file_format='PNG'; im.save(); saved.append(os.path.basename(p))
    # final material
    fm=bpy.data.materials.get("M_"+asset)
    if fm: bpy.data.materials.remove(fm)
    fm=bpy.data.materials.new("M_"+asset); fm.use_nodes=True; nt=fm.node_tree; b=nt.nodes["Principled BSDF"]
    def tx(img): n=nt.nodes.new("ShaderNodeTexImage"); n.image=img; return n
    nt.links.new(tx(imgs["Color"]).outputs[0],b.inputs["Base Color"]); nt.links.new(tx(imgs["Roughness"]).outputs[0],b.inputs["Roughness"])
    if has_metal and metal: nt.links.new(tx(imgs["Metalness"]).outputs[0],b.inputs["Metallic"])
    nm=nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(tx(imgs["Normal"]).outputs[0],nm.inputs[1]); nt.links.new(nm.outputs[0],b.inputs["Normal"])
    for o in objs: o.data.materials.clear(); o.data.materials.append(fm)
    return saved
def finish2(subsurf=(),sub_level=1):
    """apply modifiers, join by tag, name Asset__Tag (no material suffix; Glow/Glass suffix kept)"""
    coll=CUR["coll"]; asset=CUR["asset"]; coll.hide_viewport=False
    for o in coll.objects: o.hide_set(False)
    groups={}
    for o in list(coll.objects):
        if o.type!='MESH': continue
        groups.setdefault(o.get("part","Misc"),[]).append(o)
    res=[]
    for tag,objs in groups.items():
        bpy.ops.object.select_all(action='DESELECT')
        for o in objs: o.select_set(True)
        bpy.context.view_layer.objects.active=objs[0]
        if len(objs)>1: bpy.ops.object.join()
        o=bpy.context.view_layer.objects.active
        if any(tag.startswith(s) for s in subsurf):
            m=o.modifiers.new("ss","SUBSURF"); m.levels=sub_level
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
        for md in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
        o.name=f"{asset}__{tag}"; o.data.name=o.name
        decim_to(o,18500)
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
        try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(42),keep_sharp_edges=True)
        except Exception:
            for p in o.data.polygons: p.use_smooth=True
        res.append(o)
    return res
def export2():
    coll=CUR["coll"]; asset=CUR["asset"]; ch=CUR["ch"]
    folder=chdir(ch,"FBX")
    bpy.ops.object.select_all(action='DESELECT')
    for o in coll.objects: o.hide_set(False); o.select_set(True)
    path=os.path.join(folder,asset+".fbx")
    bpy.ops.export_scene.fbx(filepath=path,use_selection=True,object_types={'MESH'},apply_scale_options='FBX_SCALE_ALL',path_mode='STRIP',embed_textures=False,mesh_smooth_type='FACE',use_mesh_modifiers=True,bake_anim=False)
    return {"fbx":os.path.basename(path),"tris":sum(tris(o) for o in coll.objects if o.type=='MESH'),"parts":[(o.name,tris(o)) for o in coll.objects]}
_old_mat=mat
def mat(key,folder,emit=None,alpha=None):
    if emit: return flat_mat("A7_"+key+"_Glow",emit,emit)
    if alpha is not None: return flat_mat("A7_"+key+"_Glass",(.75,.85,.95),alpha=alpha,rough=.05)
    if key in SURF: return proc_mat(key)
    return _old_mat(key,folder,emit,alpha)
def begin2(ch,asset):
    c=begin(ch,asset); c.hide_viewport=False
    for cc in bpy.context.scene.collection.children: cc.hide_viewport=(cc!=c)
    return c
def view(mode='MATERIAL'):
    coll=CUR["coll"]
    bpy.ops.object.select_all(action='DESELECT')
    for o in coll.objects: o.select_set(True)
    for win in bpy.context.window_manager.windows:
        for area in win.screen.areas:
            if area.type=='VIEW_3D':
                sp=area.spaces[0]; sp.shading.type=mode; sp.overlay.show_overlays=False
                sp.region_3d.view_rotation=Euler((math.radians(72),0,math.radians(-28))).to_quaternion()
                reg=[r for r in area.regions if r.type=='WINDOW'][0]
                with bpy.context.temp_override(window=win,area=area,region=reg): bpy.ops.view3d.view_selected()
    bpy.ops.object.select_all(action='DESELECT')
SURF["Bone"]=((.40,.31,.19),(.80,.70,.52),(.55,.85),0,6,.8,.95,.5,.3)
def sculpt(objs,voxel=.012,smooth=6,dec=None,sfac=.5):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    if len(objs)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active
    m=o.modifiers.new("rm","REMESH"); m.mode='VOXEL'; m.voxel_size=voxel; m.use_smooth_shade=True
    bpy.ops.object.modifier_apply(modifier=m.name)
    if smooth:
        m=o.modifiers.new("sm","SMOOTH"); m.factor=sfac; m.iterations=smooth; bpy.ops.object.modifier_apply(modifier=m.name)
    if dec:
        m=o.modifiers.new("dc","DECIMATE"); m.ratio=dec; bpy.ops.object.modifier_apply(modifier=m.name)
    return o
def decim_to(o,target):
    t=tris(o)
    if t>target:
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
        m=o.modifiers.new("dc","DECIMATE"); m.ratio=target/t; bpy.ops.object.modifier_apply(modifier=m.name)
    return o
SURF["Bone"]=((.30,.22,.13),(.72,.62,.44),(.55,.85),0,6,.8,1.0,.5,.12)
def tube(key,pts,r,v=10,taper=1.0,emit=None):
    verts=[];faces=[];n=len(pts)
    for i,p in enumerate(pts):
        p=Vector(p); d=(Vector(pts[min(i+1,n-1)])-Vector(pts[max(i-1,0)])).normalized()
        up=Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0)); a=d.cross(up).normalized(); b=d.cross(a).normalized()
        rr=r*lerp(1,taper,i/(n-1))
        for k in range(v):
            t=2*math.pi*k/v; verts.append(tuple(p+(a*math.cos(t)+b*math.sin(t))*rr))
    for i in range(n-1):
        for k in range(v):
            k2=(k+1)%v; faces.append((i*v+k,i*v+k2,(i+1)*v+k2,(i+1)*v+k))
    c0=len(verts); verts.append(tuple(pts[0])); c1=len(verts); verts.append(tuple(pts[-1]))
    for k in range(v):
        k2=(k+1)%v; faces.append((c0,k2,k)); faces.append((c1,(n-1)*v+k,(n-1)*v+k2))
    me=bpy.data.meshes.new("tube"); me.from_pydata(verts,[],faces); me.update()
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new("tube",me); bpy.context.scene.collection.objects.link(o)
    return _fin(o,key,emit,0,True)
SURF["Hide"]=((.09,.065,.045),(.33,.26,.18),(.6,.85),0,10,.7,1.0,.8,.04)
SURF["Linen"]=((.26,.2,.12),(.58,.48,.32),(.8,1),0,9,.15,1.0,.6,.04)
SURF["Hide"]=((.2,.15,.1),(.52,.42,.3),(.6,.85),0,10,.7,1.0,.8,.04)
SURF["Linen"]=((.36,.29,.19),(.68,.58,.42),(.8,1),0,9,.15,1.0,.6,.04)
SURF["Bone"]=((.42,.34,.22),(.8,.72,.56),(.55,.85),0,6,.8,1.0,.5,.12)
SKIP=("Glow","Glass","Decal")
def sweep(key,pts,w,h=None,twist=0.0,emit=None,closed=False):
    h=h or w; n=len(pts); verts=[];faces=[]
    for i,p in enumerate(pts):
        p=Vector(p); d=(Vector(pts[(i+1)%n] if closed else pts[min(i+1,n-1)])-Vector(pts[(i-1)%n] if closed else pts[max(i-1,0)])).normalized()
        up=Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0)); a=d.cross(up).normalized(); b=d.cross(a).normalized()
        tw=twist*2*math.pi*i/(n-1 if not closed else n)
        for k,(u,v) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):
            ca,sa=math.cos(tw),math.sin(tw); uu=u*ca-v*sa; vv=u*sa+v*ca
            verts.append(tuple(p+a*uu*w/2+b*vv*h/2))
    segs=n if closed else n-1
    for i in range(segs):
        j=(i+1)%n
        for k in range(4): faces.append((i*4+k,i*4+(k+1)%4,j*4+(k+1)%4,j*4+k))
    if not closed: faces.append((3,2,1,0)); faces.append(((n-1)*4,(n-1)*4+1,(n-1)*4+2,(n-1)*4+3))
    me=bpy.data.meshes.new("sw"); me.from_pydata(verts,[],faces); me.update()
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new("sw",me); bpy.context.scene.collection.objects.link(o)
    return _fin(o,key,emit,0,True)
def candle(x,y,z,h,r=.13,part="Candles",flame=True,rng=None):
    import random as _r
    T_=lambda o,n:(tag(o,n),o)[1]
    T_(cyl("Wax",r,h,(x,y,z+h/2),v=14),part)
    T_(lathe("Wax",[(0,z+h),(r*1.05,z+h-.02),(r*.9,z+h+.04),(0,z+h+.02)],loc=(x,y,0),v=14),part)
    for k in range(3):
        a=_r.uniform(0,6.28); L=_r.uniform(.15,h*.7)
        T_(tube("Wax",[(x+math.cos(a)*r,y+math.sin(a)*r,z+h),(x+math.cos(a)*(r+.02),y+math.sin(a)*(r+.02),z+h-L*.5),(x+math.cos(a)*(r+.015),y+math.sin(a)*(r+.015),z+h-L)],.03,v=6,taper=1.3),part)
    T_(seg("Rubber",(x,y,z+h+.02),(x,y,z+h+.12),.012,v=4),part)
    if flame: T_(lathe("Flame",[(0,0),(.06,.04),(.07,.12),(.03,.24),(0,.32)],loc=(x,y,z+h+.08),v=8,emit=(1,.55,.15)),"Flames_Glow")
GLASSCOL={"Fluid":(.12,.45,1),"FieldGlass":(.3,.85,1),"Shaft":(.6,.75,1),"Glass":(.75,.85,.95)}
def mat(key,folder,emit=None,alpha=None):
    if emit: return flat_mat("A7_"+key+"_Glow",emit,emit)
    if alpha is not None: return flat_mat("A7_"+key+"_Glass",GLASSCOL.get(key,(.75,.85,.95)),alpha=alpha,rough=.05)
    if key in SURF: return proc_mat(key)
    return _old_mat(key,folder,emit,alpha)
