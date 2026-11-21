import random; random.seed(21)
begin2(7,"BrokenChandelier"); I="BlackIron"; RI="RustIron"
def T(o,n): tag(o,n); return o
TL=Matrix.Rotation(math.radians(17),4,'Y')@Matrix.Rotation(math.radians(-6),4,'X'); C=Vector((0,0,-16))
def P(v): return tuple(C+(TL.to_3x3()@Vector(v)))
OBJ=[]
def ringpts(r,z,a0=0,a1=360,n=72,droop=None):
    out=[]
    for a in np.linspace(a0,a1,n):
        zz=z
        if droop: zz+=droop(a)
        out.append(P((math.cos(math.radians(a))*r,math.sin(math.radians(a))*r,zz)))
    return out
# hub column
T(lathe(I,[(0,-3.2),(.35,-3.0),(.6,-2.4),(.45,-1.9),(.8,-1.2),(1.1,-.5),(1.1,.0),(.8,.3),(.45,.6),(.5,1.2),(.3,1.8),(.4,2.3),(0,2.6)],loc=C,rot=(0,17,0),v=24),"Hub")
# rings: outer broken (gap 40..85, one section bent down), middle full, inner full
T(sweep(I,ringpts(11,0,95,395,320),.42,.42,twist=18),"Rings")
T(sweep(I,ringpts(11,0,40,72,40,droop=lambda a:-(72-a)*.12),.42,.42,twist=2),"Rings")   # bent snapped section
T(sweep(I,ringpts(7.5,.9,0,360,240),.36,.36,twist=12,closed=False),"Rings")
T(sweep(I,ringpts(4,1.8,0,360,160),.3,.3,twist=7),"Rings")
for a in(40,95,395-360+360):
    pass
for a in(72,95): T(sphere(RI,.3,P((math.cos(math.radians(a))*11,math.sin(math.radians(a))*11,0 if a==95 else 0)),(1,1,1),seg=10),"Rings")
# spokes with scroll curls
for a in range(0,360,30):
    ra=math.radians(a); ca,sa=math.cos(ra),math.sin(ra)
    if 40<=a<=90: 
        T(sweep(I,[P((ca*1.1,sa*1.1,0)),P((ca*3.0,sa*3.0,.2)),P((ca*4.6,sa*4.6,-1.4))],.22,.22),"Spokes"); continue
    pts=[P((ca*r,sa*r,.25*math.sin(r/11*math.pi))) for r in np.linspace(1.1,11,12)]
    T(sweep(I,pts,.24,.24,twist=1.5),"Spokes")
    # scroll curl under spoke
    cpts=[]
    for k in range(18):
        t=k/17; r0=6+ .9*math.cos(t*2*math.pi*1.2)*(1-t*.6); zz=-.9*math.sin(t*2*math.pi*1.2)*(1-t*.6)-.2
        cpts.append(P((ca*(r0+t*2),sa*(r0+t*2),zz)))
    T(sweep(I,cpts,.12,.12),"Spokes")
# candle cups + candles on outer & middle ring (some missing/snapped)
def cup_candle(r,a,z,dz=0,keep=True,flame=True,h=None):
    ra=math.radians(a); p=Vector(P((math.cos(ra)*r,math.sin(ra)*r,z+dz)))
    T(lathe("Gold",[(0,0),(.12,0),(.18,.2),(.45,.35),(.5,.45),(.3,.5),(0,.5)],loc=tuple(p+Vector((0,0,.2))),v=14),"Cups")
    if keep:
        h=h or random.uniform(.8,1.6)
        candle(p.x,p.y,p.z+.7,h,.16,flame=flame)
SURF["Gold"]=((.4,.26,.06),(.85,.66,.25),(.2,.45),1,6,.05,.7,.2,.6)
for a in range(105,395,22):
    cup_candle(11,a,0,keep=random.random()>.25,flame=random.random()>.5)
for a in range(15,375,30): cup_candle(7.5,a,.9,keep=random.random()>.2,flame=random.random()>.4)
# chains: 3 intact to ceiling hook, 1 snapped dangling
HOOK=Vector((0,0,0))
def chain(p0,p1,part="Chains"):
    p0=Vector(p0);p1=Vector(p1);d=p1-p0;L=d.length;n=max(2,int(L/.55))
    q=Vector((0,0,1)).rotation_difference(d.normalized())
    for i in range(n):
        c=p0+d*((i+.5)/n)
        bpy.ops.mesh.primitive_torus_add(major_radius=.24,minor_radius=.07,location=(0,0,0),major_segments=12,minor_segments=6)
        o=bpy.context.active_object; o.scale=(1,1,1); o.data.transform(Matrix.Diagonal((1,1.0,1.6,1)))
        o.data.transform(Matrix.Rotation(math.radians(90),4,'X')); o.data.transform(Matrix.Rotation(math.radians(90*(i%2)),4,'Z'))
        o.data.transform(q.to_matrix().to_4x4()); o.location=c
        T(_fin(o,RI),part)
T(cyl(I,1.4,.8,(0,0,-.4),v=16),"Mount"); T(sphere(I,.5,(0,0,-1.1),seg=12),"Mount")
for a in(150,270,10):
    ra=math.radians(a); chain((0,0,-1.5),P((math.cos(ra)*7.5,math.sin(ra)*7.5,.9)))
chain((0,0,-1.5),P((0,0,2.6)))
ra=math.radians(60); end=Vector(P((math.cos(ra)*7.5,math.sin(ra)*7.5,.9)))
chain(tuple(end),tuple(end+Vector((.6,-.4,-4.5))))
chain((0,0,-1.5),(2.2,1.0,-6.0))
# wax drips stalactites under rings
for i in range(14):
    a=random.uniform(100,390); ra=math.radians(a); p=Vector(P((math.cos(ra)*11,math.sin(ra)*11,-.2)))
    L=random.uniform(.3,1.2); T(lathe("Wax",[(0,0),(.08,.02),(.05,-L*.6),(0,-L)],loc=tuple(p),v=8),"Drips")
# fallen debris on floor (floor at z=-30 relative to hook)
FZ=-30
pts=[(14+math.cos(math.radians(a))*11*.6,-9+math.sin(math.radians(a))*11*.6,FZ+.21) for a in np.linspace(200,290,20)]
T(sweep(I,pts,.42,.42,twist=3),"Fallen")
for i in range(5):
    x,y=random.uniform(8,18),random.uniform(-14,-4)
    T(cyl("Wax",.16,random.uniform(.6,1.3),(x,y,FZ+.16),rot=(90,0,random.uniform(0,180)),v=12),"Fallen")
    T(lathe("Gold",[(0,0),(.12,0),(.18,.2),(.45,.35),(.5,.45),(.3,.5),(0,.5)],loc=(x+1,y+.5,FZ),v=14),"Fallen")
for i in range(8):
    x,y=random.uniform(9,18),random.uniform(-14,-4); T(lathe("Wax",[(0,0),(random.uniform(.3,.7),0),(0,.06)],loc=(x,y,FZ),v=14),"Fallen")
parts=finish2(); tex=bake_asset(2048); R=export2(); R["tex"]=tex; view()
