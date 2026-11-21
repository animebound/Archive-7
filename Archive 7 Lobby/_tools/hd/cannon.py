import random
SURF["Gold"]=((.4,.26,.06),(.85,.66,.25),(.2,.45),1,6,.05,.7,.2,.6)
SURF["Crystal"]=((.3,.1,.5),(.7,.4,1),(.1,.3),0,4,0,.2,.1,0)
PIV=Vector((0,-.5,2.65)); ELEV=80; RX=Matrix.Rotation(math.radians(ELEV),4,'X')
SHIFT=Vector((0,-1.0,0))
def T(o,n): tag(o,n); return o
def W(v): v=Vector(v); return PIV+(RX.to_3x3()@Vector((v.x,-v.y,v.z)))
BPROF=[(0,-2.75),(.18,-2.72),(.22,-2.6),(.12,-2.5),(.12,-2.42),(.45,-2.38),(.6,-2.3),(.74,-2.25),(.78,-2.1),(.74,-2.05),(.72,-1.2),(.78,-1.15),(.78,-1.0),(.7,-.95),(.66,0),(.7,.05),(.7,.2),(.62,.25),(.55,2.6),(.6,2.65),(.6,2.8),(.52,2.85),(.5,3.3),(.56,3.5),(.66,3.75),(.68,3.95),(.6,4.0),(.32,4.0),(.32,3.4),(0,3.4)]
def rr(z):
    best=.6
    for (r0,z0),(r1,z1) in zip(BPROF[4:22],BPROF[5:23]):
        if z0<=z<=z1 and z1>z0: return lerp(r0,r1,(z-z0)/(z1-z0))
    return best
def bl(key,prof,part,v=36,emit=None,cap=True):  # barrel-local lathe
    return T(lathe(key,prof,loc=tuple(PIV),rot=(ELEV,0,0),v=v,emit=emit,cap=cap),part)
def band(key,part,z0,z1,g=.06,v=36):
    r=max(rr(z0),rr(z1)); return bl(key,[(r-.02,z0),(r+g,z0+.02),(r+g,z1-.02),(r-.02,z1),(r-.02,z0)],part,v,cap=False)
def barrel(key,ring,glow,cascabel=True):
    prof=BPROF if cascabel else [(0,-2.42),(.45,-2.42)]+BPROF[5:]
    bl(key,prof,"Barrel",48)
    for z0,z1 in((-2.3,-2.18),(-1.2,-.95),(.05,.25),(2.62,2.85),(3.72,3.98)): band(ring,"Rings",z0,z1,.05)
    bl("Fire",[(0,3.42),(.31,3.42),(.31,3.46),(0,3.46)],"Muzzle_Glow",24,emit=glow)
    for s in(-1,1):
        T(seg(ring,tuple(W((s*.62,0,0))),tuple(W((s*.98,0,0))),.24,v=16),"Trunnions")
CHEEK=[(-1.7,1.0),(-1.7,2.15),(-1.0,2.35),(0.05,2.35),(1.0,1.95),(3.7,.55),(3.7,0.0),(2.8,0.0)]
def prism_x(key,poly,x0,x1):
    ar=sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly)))
    if ar<0: poly=poly[::-1]
    m=len(poly); vs=[(x0,y,z) for y,z in poly]+[(x1,y,z) for y,z in poly]
    fs=[tuple(range(m))[::-1],tuple(range(m,2*m))]+[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)]
    me=bpy.data.meshes.new("p"); me.from_pydata(vs,[],fs); me.update()
    o=bpy.data.objects.new("p",me); bpy.context.scene.collection.objects.link(o)
    o=_fin(o,key,None,0,False); md=o.modifiers.new("b","BEVEL"); md.width=.04; md.segments=2; return o
def carriage(wood,iron,bolts=True):
    for s in(-1,1):
        x0,x1=(.76,1.12) if s>0 else (-1.12,-.76)
        T(prism_x(wood,CHEEK,x0,x1),"Carriage")
        # iron strap along top edge + bolts
        top=CHEEK[1:6]
        for (ya,za),(yb,zb) in zip(top,top[1:]):
            d=Vector((0,yb-ya,zb-za)); L=d.length; n=Vector((0,-(zb-za),yb-ya)).normalized()
            mid=Vector((0,(ya+yb)/2,(za+zb)/2))-n*.12
            o=box(iron,(.04,L,.22),(s*(1.12+.02) if s>0 else -(1.12+.02),mid.y,mid.z),rot=(math.degrees(math.atan2(zb-za,yb-ya)),0,0),bevel=.01); T(o,"Straps")
            if bolts:
                for t in(.25,.75):
                    p=Vector((0,ya,za))+Vector((0,yb-ya,zb-za))*t-n*.12
                    T(lathe(iron,[(0,0),(.07,0),(.06,.04),(0,.06)],loc=(s*1.16,p.y,p.z),rot=(0,s*90,0),v=8),"Straps")
    for y,z0,z1 in((-1.45,1.15,2.0),(1.9,.75,1.45),(3.3,.05,.6)):
        T(box(wood,(1.52,.45,z1-z0),(0,y,(z0+z1)/2),bevel=.03),"Carriage")
    T(seg(iron,(-.76,-.6,1.55),(.76,-.6,1.55),.13,v=12),"Axle")
    for s in(-1,1): T(seg(iron,(s*1.12,-.6,1.55),(s*1.35,-.6,1.55),.13,v=12),"Axle")
def wheel(x,rim,spoke,tyre,hub,nsp=12,broken=(),plank=False,thin=False,s=1):
    def wl(key,prof,part,v=40,emit=None):
        return T(lathe(key,prof,loc=(x,-.6,1.55),rot=(0,90,0),v=v,emit=emit,cap=False),part)
    wl(tyre,[(1.38,-.15),(1.55,-.17),(1.55,.17),(1.38,.15),(1.38,-.15)],"Wheels",48)
    if plank:
        for i in range(5):
            yy=-1.1+i*.55; h=2*math.sqrt(max(1.38**2-yy**2,.1))
            T(box(spoke,(.22,.53,h-.04),(x,-.6+yy,1.55),bevel=.03),"Wheels")
        T(box(rim,(.1,.25,2.4),(x+s*.16,-.6,1.55),rot=(45,0,0),bevel=.02),"Wheels"); T(box(rim,(.1,.25,2.4),(x+s*.16,-.6,1.55),rot=(-45,0,0),bevel=.02),"Wheels")
    else:
        wl(rim,[(1.12,-.13),(1.38,-.13),(1.38,.13),(1.12,.13),(1.12,-.13)],"Wheels",48)
        n=24 if thin else nsp
        for i in range(n):
            if i in broken: continue
            a=2*math.pi*i/n; ca,sa=math.cos(a),math.sin(a)
            p0=(x,-.6+ca*.36,1.55+sa*.36); p1=(x,-.6+ca*1.14,1.55+sa*1.14)
            T(seg(spoke,p0,p1,.025 if thin else .075,.02 if thin else .055,v=6,sx=1 if thin else 1.5),"Wheels")
    wl(hub,[(0,-.42),(.2,-.42),(.28,-.3),(.38,-.18),(.38,.18),(.28,.3),(.2,.42),(0,.42)],"Hubs",20)
    for i in range(8):
        a=2*math.pi*i/8; T(lathe(hub,[(0,0),(.05,0),(.04,.03),(0,.05)],loc=(x+s*.3,-.6+math.cos(a)*.27,1.55+math.sin(a)*.27),rot=(0,s*90,0),v=6),"Hubs")
    for i in range(16):
        a=2*math.pi*i/16; T(lathe(tyre,[(0,0),(.05,0),(.04,.03),(0,.05)],loc=(x+s*.17,-.6+math.cos(a)*1.47,1.55+math.sin(a)*1.47),rot=(0,s*90,0),v=6),"Wheels")
def done(size=2048):
    for o in CUR["coll"].objects:
        o.data.transform(Matrix.Translation(SHIFT)) if o.type=='MESH' and o.location.length==0 else None
        if o.type=='MESH' and o.location.length>0: o.location+=SHIFT
    parts=finish2(); tex=bake_asset(size); r=export2(); r["tex"]=tex; return r
