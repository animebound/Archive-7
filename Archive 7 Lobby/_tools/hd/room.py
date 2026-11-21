import random
def T(o,n): tag(o,n); return o
def prism_x(key,poly,x0,x1,bev=.04):
    ar=sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly)))
    if ar<0: poly=poly[::-1]
    m=len(poly); vs=[(x0,y,z) for y,z in poly]+[(x1,y,z) for y,z in poly]
    fs=[tuple(range(m))[::-1],tuple(range(m,2*m))]+[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)]
    me=bpy.data.meshes.new("p"); me.from_pydata(vs,[],fs); me.update()
    o=bpy.data.objects.new("p",me); bpy.context.scene.collection.objects.link(o); o=_fin(o,key,None,0,False)
    if bev: md=o.modifiers.new("b","BEVEL"); md.width=bev; md.segments=2
    return o
def blocks(key,x0,x1,z0,z1,y0,y1,course=1.2,lmin=1.0,lmax=2.2,part="Blocks",jit=.04):
    z=z0
    while z<z1-.01:
        h=min(course,z1-z); x=x0-random.uniform(0,lmin*.6) if random.random()<.5 else x0
        while x<x1-.01:
            L=random.uniform(lmin,lmax); xa=max(x,x0); xb=min(x+L,x1)
            if xb-xa>.15:
                dj=random.uniform(-jit,jit)
                T(box(key,(xb-xa-.03,y1-y0+dj,h-.03),((xa+xb)/2,(y0+y1)/2-dj/2,z+h/2),bevel=.07),part)
            x+=L
        z+=h
def arch_stones(key,cx,cz,ri,ro,y0,y1,n,a0=0,a1=180,part="Arch",pointed=0.0,key_stone=True):
    for i in range(n):
        t0=a0+(a1-a0)*i/n; t1=a0+(a1-a0)*(i+1)/n
        def pt(r,t):
            tr=math.radians(t); return (cx+math.cos(tr)*r, cz+math.sin(tr)*r*(1+pointed))
        q=[pt(ri,t0),pt(ri,t1),pt(ro,t1),pt(ro,t0)]
        ks=key_stone and i==n//2
        o=prism_x(key,[(x,z) for x,z in q],y0-(.25 if ks else 0),y1,bev=.05) if False else None
        vs=[(x,y0-(.3 if ks else random.uniform(0,.06)),z) for x,z in q]+[(x,y1,z) for x,z in q]
        fs=[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
        me=bpy.data.meshes.new("v"); me.from_pydata(vs,[],fs); me.update()
        bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
        ob=bpy.data.objects.new("v",me); bpy.context.scene.collection.objects.link(ob); ob=_fin(ob,key,None,0,False)
        md=ob.modifiers.new("b","BEVEL"); md.width=.05; md.segments=2; T(ob,part)
def moulding_x(key,prof,x0,x1,part):  # prof in (y,z), extruded along x
    return T(prism_x(key,prof,x0,x1,.02),part)
