import random; random.seed(8)
begin2(6,"OutsideDressing"); S="MossyStone"; B="Bone"
def T(o,n): tag(o,n); return o
def column(x,y,H,broken=False):
    T(box(S,(3.4,3.4,.5),(x,y,.25),bevel=.06),"Columns")
    T(lathe(S,[(1.55,.5),(1.6,.62),(1.42,.8),(1.5,.95),(1.3,1.05),(1.25,1.15)],loc=(x,y,0),v=48,cap=True),"Columns")
    sh=lathe(S,[(1.25,1.15)]+[(1.22-.06*(z/H),1.15+z) for z in np.linspace(0,H,24)],loc=(0,0,0),v=48,cap=True)
    for v in sh.data.vertices:
        a=math.atan2(v.co.y,v.co.x); f=1-.06*abs(math.sin(10*a))**.5; v.co.x*=f; v.co.y*=f
    sh.data.update(); sh.location=(x,y,0)
    if broken:
        cut=raw_sphere(1,(x,y,1.15+H+3.0),(5,5,3.2),seg=24,ring=12)
        sub=cut.modifiers.new("s","SUBSURF"); sub.levels=2
        tx=bpy.data.textures.new("brk",'CLOUDS'); tx.noise_scale=.6; d=cut.modifiers.new("d","DISPLACE"); d.texture=tx; d.strength=1.2
        cut.rotation_euler=(math.radians(14),math.radians(-9),0)
        bpy.context.view_layer.objects.active=cut
        for m in list(cut.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
        boolop(sh,cut)
    T(sh,"Columns")
    if not broken:
        top=1.15+H
        T(lathe(S,[(1.2,top),(1.45,top+.25),(1.6,top+.55),(0,top+.56)],loc=(x,y,0),v=48),"Columns")
        T(box(S,(3.6,3.6,.6),(x,y,top+.85),bevel=.06),"Columns")
column(-10,0,9.0); column(-3,0,4.2,broken=True)
for i,(dx,dy,rz) in enumerate([(3.4,-1.6,28),(5.6,1.4,-12)]):
    d=lathe(S,[(1.18,0),(1.18,1.6)],loc=(0,0,0),v=48,cap=True)
    for v in d.data.vertices:
        a=math.atan2(v.co.y,v.co.x); f=1-.06*abs(math.sin(10*a))**.5; v.co.x*=f; v.co.y*=f
    d.data.transform(Matrix.Rotation(math.radians(90),4,'Y')); d.data.transform(Matrix.Rotation(math.radians(rz),4,'Z'))
    d.data.transform(Matrix.Translation((-3+dx,dy,1.13))); T(d,"Columns")
def rock(c,s,seed):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1,location=c); o=bpy.context.active_object
    o.scale=s; bpy.ops.object.transform_apply(scale=True)
    tx=bpy.data.textures.new(f"rk{seed}",'VORONOI'); tx.noise_scale=.6+random.random()*.4
    m=o.modifiers.new("d","DISPLACE"); m.texture=tx; m.strength=-.6*min(s); m.texture_coords='OBJECT'
    tx2=bpy.data.textures.new(f"rk2{seed}",'CLOUDS'); tx2.noise_scale=.25
    m=o.modifiers.new("d2","DISPLACE"); m.texture=tx2; m.strength=.12*min(s)
    bpy.context.view_layer.objects.active=o
    for md in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
    o.rotation_euler=(random.uniform(0,3),random.uniform(0,3),random.uniform(0,3)); bpy.ops.object.transform_apply(rotation=True)
    mn=min(v.co.z for v in o.data.vertices); o.data.transform(Matrix.Translation((0,0,c[2]-mn-c[2]+(-.05))))
    return o
for i in range(14):
    x=random.uniform(1,11); y=random.uniform(-5,5); s=random.uniform(.3,.85)
    T(_fin(rock((x,y,0),(s*1.3,s,s*.8),i),S),"Rubble")
def skull(c,rz,sc=1.0):
    p=[raw_sphere(1,(0,.05,.1),(.29,.36,.31),seg=20,ring=10),raw_sphere(1,(0,-.15,-.05),(.25,.2,.22),seg=20,ring=10),raw_sphere(1,(0,-.22,-.24),(.17,.15,.11),seg=14,ring=7)]
    o=sculpt(p,.025,3)
    for s in(-1,1): boolop(o,raw_sphere(1,(s*.115,-.36,-.03),(.085,.13,.075),seg=12,ring=6))
    boolop(o,raw_cyl(.06,.3,(0,-.4,-.15),rot=(90,0,180),v=3))
    o.data.transform(Matrix.Scale(sc,4)); o.data.transform(Matrix.Rotation(math.radians(rz),4,'Z'))
    mn=min(v.co.z for v in o.data.vertices); o.data.transform(Matrix.Translation((c[0],c[1],c[2]-mn)))
    return o
bx,by=-7,-6
for i in range(18):
    a=random.uniform(0,2*math.pi); r=random.uniform(.1,1.6); L=random.uniform(1.0,1.7); z=.12+random.uniform(0,.35)*(1-r/1.6)
    p=Vector((bx+math.cos(a)*r,by+math.sin(a)*r,z)); d=Vector((math.cos(a+1.4),math.sin(a+1.4),random.uniform(-.15,.15))).normalized()
    T(bone(B,tuple(p-d*L/2),tuple(p+d*L/2),.06,.11,.1,v=10),"Bones")
for i,(dx,dy,dz,rz) in enumerate([(0,0,.45,10),(.8,.5,0,-30),(-.7,.7,0,40),(.5,-.9,0,160),(-.9,-.4,.0,-80),(1.4,-.2,0,20)]):
    T(_fin(skull((bx+dx,by+dy,dz),rz+180,1.0),B),"Skulls")
# candles with drips on the skull pile + floor cluster
def candle(x,y,z,h,r=.13):
    T(cyl("Wax",r,h,(x,y,z+h/2),v=14),"Candles")
    T(lathe("Wax",[(0,z+h),(r*1.05,z+h-.02),(r*.9,z+h+.04),(0,z+h+.02)],loc=(x,y,0),v=14),"Candles")
    for k in range(3):
        a=random.uniform(0,6.28); L=random.uniform(.15,h*.7)
        T(tube("Wax",[(x+math.cos(a)*r,y+math.sin(a)*r,z+h),(x+math.cos(a)*(r+.02),y+math.sin(a)*(r+.02),z+h-L*.5),(x+math.cos(a)*(r+.015),y+math.sin(a)*(r+.015),z+h-L)],.03,v=6,taper=1.3),"Candles")
    T(cyl("Wax",r*1.9,.05,(x,y,z+.025),v=16),"Candles")
    T(seg("Rubber",(x,y,z+h+.02),(x,y,z+h+.12),.012,v=4),"Candles")
    T(lathe("Flame",[(0,0),(.06,.04),(.07,.12),(.03,.24),(0,.32)],loc=(x,y,z+h+.08),v=8,emit=(1,.55,.15)),"Flames_Glow")
for i in range(7):
    a=i*.9; candle(8+math.cos(a)*(.3+.25*(i%3)),-6+math.sin(a)*(.3+.25*(i%3)),0,random.uniform(.4,1.2))
candle(bx,by,1.05,.5,.1)
# hanging chains
for cx in(-1,4,9):
    L=random.uniform(4,7); n=int(L/.42)
    for j in range(n):
        bpy.ops.mesh.primitive_torus_add(major_radius=.2,minor_radius=.055,location=(cx,7,11-j*.42),rotation=(math.radians(90),0,math.radians(90*(j%2))),major_segments=14,minor_segments=6)
        o=bpy.context.active_object; o.scale=(1,1,1); o.data.transform(Matrix.Diagonal((1,1,1,1)))
        T(_fin(o,"BlackIron"),"Chains")
parts=finish2(subsurf=())
tex=bake_asset(2048)
R=export2(); R["tex"]=tex; view()
