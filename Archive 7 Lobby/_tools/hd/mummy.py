import random; random.seed(4)
begin2(6,"Mummy"); Hd="Hide"; Ln="Linen"
def T(o,n): tag(o,n); return o
E=lambda c,s,seg=20: raw_sphere(1,c,s,seg=seg,ring=seg//2)
bd=[E((0,0,4.45),(.44,.24,.48)),E((0,.04,3.88),(.29,.17,.36)),E((0,.03,3.4),(.36,.2,.25)),
    E((0,.06,3.28),(.3,.17,.18))]
for s in(-1,1): bd.append(E((s*.48,.03,4.8),(.14,.14,.12)))
bd.append(tube(Hd,[(0,.05,4.85),(0,.03,5.02),(0,.0,5.15)],.12,v=12,taper=.9))
for s in(-1,1): bd.append(tube(Hd,[(s*.05,-.24,4.88),(s*.3,-.2,4.92),(s*.5,-.05,4.92)],.045,v=8))
for i in range(7):  # ribs under skin
    z=4.68-i*.1; rx=.45-abs(i-2)*.03
    bd.append(tube(Hd,[(math.cos(a)*rx,.0+math.sin(a)*.28,z-.04*abs(math.cos(a))) for a in np.linspace(-2.6,-0.54,14)],.035,v=6))
bd.append(tube(Hd,[(0,-.28,4.85),(0,-.29,4.25)],.05,v=8))
# head (skull-like, shrunken)
hd=[E((0,.0,5.5),(.29,.33,.34),24),E((0,-.16,5.26),(.2,.18,.14)),E((0,-.25,5.45),(.24,.11,.14))]
for s in(-1,1): hd.append(E((s*.19,-.22,5.38),(.08,.09,.07),12))
bd+=hd
# arms crossed over chest (R arm over L)
def arm(s,elbow,wrist,hand):
    sh=Vector((s*.52,.03,4.8)); out=[tube(Hd,[tuple(sh),tuple(lerp(sh,Vector(elbow),.5)+Vector((s*.03,0,0))),elbow],.085,v=10,taper=.8)]
    out.append(E(elbow,(.08,.08,.08),12))
    out.append(tube(Hd,[elbow,tuple(lerp(Vector(elbow),Vector(wrist),.5)),wrist],.07,v=10,taper=.75))
    out.append(E(hand,(.06,.1,.09),12))
    h=Vector(hand)
    for k in range(4):
        b=h+Vector((-s*.02,-.02+k*.035-.05,.06)); out.append(tube(Hd,[tuple(b),tuple(b+Vector((-s*.06,-.01,.07))),tuple(b+Vector((-s*.1,.03,.04)))],.018,v=6,taper=.7))
    return out
bd+=arm(-1,(-.56,-.3,4.1),(.3,-.42,4.55),(.44,-.36,4.68))
bd+=arm(1,(.56,-.26,4.0),(-.28,-.36,4.36),(-.44,-.3,4.5))
for s in(-1,1):
    x=s*.2
    bd.append(tube(Hd,[(x,.03,3.25),(x,.01,2.5),(x,-.01,1.78)],.15,v=12,taper=.65))
    bd.append(E((x,-.03,1.72),(.1,.1,.11),12))
    bd.append(tube(Hd,[(x,0,1.7),(x,.02,1.0),(x,.02,.3)],.09,v=10,taper=.7))
    bd.append(E((x,.03,.22),(.08,.1,.08),12))
    bd.append(E((x,-.1,.1),(.1,.24,.08),14))
    for k in range(5): bd.append(tube(Hd,[(x+s*(k-2)*.035,-.3,.08),(x+s*(k-2)*.038,-.4,.05)],.025,v=6))
body=sculpt(bd,.018,4)
for s in(-1,1): boolop(body,raw_sphere(1,(s*.12,-.36,5.45),(.085,.13,.075),seg=16,ring=8))
boolop(body,raw_sphere(1,(0,-.36,5.2),(.1,.12,.07),seg=16,ring=8))
boolop(body,raw_cyl(.045,.2,(0,-.4,5.33),rot=(90,0,180),v=3))
tx=bpy.data.textures.new("mw",'CLOUDS'); tx.noise_scale=.07; tx.noise_depth=3
m=body.modifiers.new("d","DISPLACE"); m.texture=tx; m.strength=.035
tx2=bpy.data.textures.new("mw2",'STUCCI'); tx2.noise_scale=.18
m=body.modifiers.new("d2","DISPLACE"); m.texture=tx2; m.strength=.02
bpy.context.view_layer.objects.active=body
for md in list(body.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
decim_to(body,19000)
T(_fin(body,Hd),"Body")
for s in(-1,1): T(sphere("Ember",.02,(s*.12,-.29,5.45),seg=8,emit=(1,.55,.15)),"Eyes_Glow")
# bandage wraps, shrinkwrapped onto body
def wrap(p0,p1,r,turns,w=.11,n=None,gap=0):
    p0=Vector(p0);p1=Vector(p1);d=(p1-p0); n=n or int(turns*24)
    up=Vector((1,0,0)) if abs(d.normalized().z)>.9 else Vector((0,0,1))
    a=d.normalized().cross(up).normalized(); b=d.normalized().cross(a)
    verts=[];faces=[]
    for i in range(n+1):
        t=i/n; c=p0+d*t; ang=t*turns*2*math.pi
        rd=(a*math.cos(ang)+b*math.sin(ang))*r
        verts.append(tuple(c+rd-d.normalized()*w/2)); verts.append(tuple(c+rd+d.normalized()*w/2))
    for i in range(n): faces.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new("wr"); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new("wr",me); bpy.context.scene.collection.objects.link(o)
    sw=o.modifiers.new("sw","SHRINKWRAP"); sw.target=body; sw.wrap_method='NEAREST_SURFACEPOINT'; sw.offset=.03
    so=o.modifiers.new("so","SOLIDIFY"); so.thickness=.018
    return T(_fin(o,Ln),"Wraps")
for s in(-1,1):
    x=s*.2
    wrap((x,0,.45),(x,0,1.55),.06,10,.075); wrap((x,0,1.9),(x,0,2.95),.1,8,.08)
    wrap((s*.53,.0,4.65),(s*.56,-.25,4.2),.05,4,.06)
wrap((0,.03,3.15),(0,.03,3.7),.2,5,.09); wrap((0,0,3.75),(0,0,3.95),.2,2,.08)
wrap((0,0,5.62),(0,0,5.82),.2,2.5,.07)
for i in range(6):  # torn hanging strips
    a=random.uniform(0,2*math.pi); z=random.uniform(3.1,3.7); L=random.uniform(.4,1.0)
    x,y=math.cos(a)*.44,math.sin(a)*.28; nx,ny=math.cos(a),math.sin(a)
    pts=[(x+nx*.02,y+ny*.02,z)]+[(x+nx*(.03+.02*k),y+ny*(.03+.02*k),z-L*k/4) for k in range(1,5)]
    vs=[];fs=[]
    for k,p in enumerate(pts):
        w=.06*(1-.15*k); vs.append((p[0]-ny*w/2,p[1]+nx*w/2,p[2])); vs.append((p[0]+ny*w/2,p[1]-nx*w/2,p[2]))
    for k in range(len(pts)-1): fs.append((2*k,2*k+1,2*k+3,2*k+2))
    o=quad_mesh(Ln,vs,fs,name="st"); T(o,"Wraps")
parts=finish2()
tex=bake_asset(2048)
R=export2(); R["tex"]=tex; view()
