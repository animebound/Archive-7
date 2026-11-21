random.seed(53)
begin2(7,"TornBanners")
SURF["Gold"]=((.4,.26,.06),(.85,.66,.25),(.2,.45),1,6,.05,.7,.2,.6)
def banner(cx,seed):
    random.seed(seed)
    wd=5.0; top=19.0; ln=13.5; nx=24; nz=60
    vs=[];fs=[]
    holes=[(random.uniform(.2,.8),random.uniform(.3,.7),random.uniform(.06,.12)) for _ in range(3)]
    cut_v=[.78+.2*abs(math.sin(i*1.3+seed))*random.uniform(.4,1) for i in range(nx+1)]
    for j in range(nz+1):
        for i in range(nx+1):
            u=i/nx; v=j/nz
            fold=.18*math.sin(u*math.pi*6+seed)*(.3+v*.7)
            x=cx+(u-.5)*wd*(1-.05*v); y=fold+.35*math.sin(v*3+seed)*v
            vs.append((x,y,top-v*ln))
    for j in range(nz):
        for i in range(nx):
            u=(i+.5)/nx; v=(j+.5)/nz
            if v>cut_v[i]: continue
            if any((u-hu)**2+((v-hv)*2.7)**2<hr*hr for hu,hv,hr in holes): continue
            a=j*(nx+1)+i; fs.append((a,a+1,a+nx+2,a+nx+1))
    me=bpy.data.meshes.new("ban"); me.from_pydata(vs,[],fs); me.update()
    o=bpy.data.objects.new("ban",me); bpy.context.scene.collection.objects.link(o)
    so=o.modifiers.new("s","SOLIDIFY"); so.thickness=.05
    T(_fin(o,"Cloth",None,0,True),"Banners")
    # gold trim along top + fringe; emblem: eye-in-book sigil (raised cloth/gold)
    T(box("Gold",(wd+.1,.12,.3),(cx,0,top-.15),bevel=.02),"Trim")
    for k in range(9):
        T(sphere("Gold",.09,(cx-wd/2+.3+k*(wd-.6)/8,-.12,top-.35),seg=8),"Trim")
    ez=top-5.5; fy=lambda x:.18*math.sin(((x-cx)/wd+.5)*math.pi*6+seed)*(.3+(5.5/ln)*.7)+.35*math.sin((5.5/ln)*3+seed)*(5.5/ln)
    yf=fy(cx)-.12
    T(sweep("Gold",[(cx+math.cos(a)*1.3,yf-.03,ez+math.sin(a)*.75) for a in np.linspace(0,2*math.pi,40)],.12,.08,closed=True),"Emblem")
    T(sphere("Gold",.38,(cx,yf-.05,ez),(1,.4,1),seg=16),"Emblem")
    T(sphere("Rubber",.18,(cx,yf-.18,ez),(1,.4,1),seg=12),"Emblem")
    for s in(-1,1): T(sweep("Gold",[(cx+s*.2,yf-.03,ez-1.3),(cx+s*1.4,yf-.03,ez-1.6),(cx+s*1.6,yf-.03,ez-.9)],.1,.08),"Emblem")
for cx,sd in((-8,1),(8,2)):
    banner(cx,sd)
    T(seg("BlackIron",(cx-3.1,0,19.25),(cx+3.1,0,19.25),.12,v=10),"Poles")
    for s in(-1,1):
        T(lathe("BlackIron",[(0,0),(.18,.05),(.22,.25),(.1,.45),(.06,.9),(0,1.1)],loc=(cx+s*3.1,0,19.25),rot=(0,s*90,0),v=8),"Poles")
    for k in range(5):
        x=cx-2.2+k*1.1; bpy.ops.mesh.primitive_torus_add(major_radius=.2,minor_radius=.05,location=(x,0,19.15),rotation=(0,math.radians(90),0),major_segments=14,minor_segments=6); T(_fin(bpy.context.active_object,"BlackIron"),"Poles")
    for s in(-1,1): T(tube("Linen",[(cx+s*3.0,0,19.25),(cx+s*3.3,.0,20.6),(cx+s*1.0,.0,22.0)],.05,v=6),"Ropes")
parts=finish2(); tex=bake_asset(2048); R=export2(); R["tex"]=tex; view()
