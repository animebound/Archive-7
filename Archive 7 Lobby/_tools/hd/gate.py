import random; random.seed(6)
begin2(6,"HeavyGate"); S="MossyStone"; I="BlackIron"; RI="RustIron"
def T(o,n): tag(o,n); return o
def sb(size,loc,rot=(0,0,0)): return T(box(S,size,loc,rot=rot,bevel=.12),"Frame")
D_=4.1; OW=14.4; OH=19.4
for s in(-1,1):
    sb((3.4,D_+.6,1.2),(s*(OW/2+1.7),0,.6))
    z=1.2; k=0
    while z<OH-.01:
        h=min(1.65,OH-z); big=k%2==0
        w=3.0 if big else 2.6; x=s*(OW/2+w/2)
        sb((w,D_+(.3 if big else 0),h),(x,(-.15 if big else 0),z+h/2))
        if not big: sb((.4,D_,h),(s*(OW/2+2.6+.2),0,z+h/2))
        z+=h; k+=1
# lintel voussoirs
xs=np.linspace(-(OW/2+3.0),OW/2+3.0,8)
for i in range(7):
    x0,x1=xs[i],xs[i+1]
    if i==3: continue
    sb((x1-x0,D_,3.6),((x0+x1)/2,0,OH+1.8))
x0,x1=xs[3],xs[4]
sb((x1-x0+.4,D_+.8,4.2),((x0+x1)/2,-.4,OH+1.9))
sk=[raw_sphere(1,(0,-2.95,OH+2.2),(.9,.55,1.0),seg=24,ring=12),raw_sphere(1,(0,-3.05,OH+1.5),(.65,.45,.45),seg=20,ring=10)]
skull=sculpt(sk,.05,3)
for s in(-1,1): boolop(skull,raw_sphere(1,(s*.36,-3.55,OH+2.05),(.27,.35,.3),seg=16,ring=8))
boolop(skull,raw_cyl(.17,1,(0,-3.55,OH+1.65),rot=(90,0,180),v=3))
T(_fin(skull,S),"Frame")
for i in range(5): sb((.18,.25,.3),(-.4+i*.2,-3.35,OH+1.15))
# cornice (3 steps)
sb((OW+6.0+.0,D_+.6,.5),(0,-.3,OH+3.6+.25)); sb((OW+6.6,D_+1.2,.4),(0,-.6,OH+4.3)); sb((OW+7.2,D_+1.8,.3),(0,-.9,OH+4.65))
TOP=OH+4.8
# drum supports
for s in(-1,1):
    for yy in(-1.1,1.1):
        sb((1.0,1.2,1.5),(s*7.2,yy,TOP+.75))
# GATE (y=0)
G="Gate"; gw=14.2; gb=.4
nb=11
for i in range(nb):
    x=-gw/2+.3+i*(gw-.6)/(nb-1)
    T(box(I,(.42,.5,OH-1.0-.2),(x,0,1.0+(OH-1.2)/2+.0),bevel=.04),G)
    T(cyl(I,.32,1.0,(x,0,.5),rot=(180,0,45),r2=.02,v=4),G)
for z in(1.4,5.0,8.6,12.2,15.8):
    T(box(I,(gw,.25,.42),(0,-.375,z),bevel=.03),G)
    for i in range(nb):
        x=-gw/2+.3+i*(gw-.6)/(nb-1); T(lathe(I,[(0,0),(.09,0),(.08,.05),(0,.09)],loc=(x,-.5,z),rot=(90,0,0),v=8),G)
T(box(I,(gw,.7,.6),(0,0,OH-.5),bevel=.04),G)
for x in np.linspace(-6.5,6.5,9): T(lathe(I,[(0,0),(.11,0),(.1,.06),(0,.1)],loc=(x,-.35,OH-.5),rot=(90,0,0),v=8),G)
for s in(-1,1):
    T(tube(I,[(s*6.5,0,OH-.2),(s*6.5,0,TOP+.3)],.08,v=6),G) if False else None
# DRUMS
for nm,yy in(("Drums_A",-1.1),("Drums_B",1.1)):
    c=Vector((0,yy,TOP+1.2))
    T(cyl(RI,.85,13.4,tuple(c),rot=(0,90,0),v=28),nm)
    for x in np.linspace(-6.0,6.0,7):
        bpy.ops.mesh.primitive_torus_add(major_radius=.86,minor_radius=.07,location=(x,c.y,c.z),rotation=(0,math.radians(90),0),major_segments=32,minor_segments=6); T(_fin(bpy.context.active_object,I),nm)
    for x in np.linspace(-4.5,4.5,6):
        for j in range(8):
            a=j*2*math.pi/8; T(torus(I,.22,.06,(x+(j%2)*.0,c.y+math.cos(a)*.92,c.z+math.sin(a)*.92),rot=(math.degrees(a),90*(j%2),0),seg=12),nm)
    for s in(-1,1):
        T(gear(I,1.05,16,.3,(s*6.85,c.y,c.z),rot=(0,90,0),hole=.25),nm)
        T(cyl(I,.28,.6,(s*7.0+s*.0,c.y,c.z),rot=(0,90,0),v=12),nm)
parts=finish2()
tex=bake_asset(2048)
R=export2(); R["tex"]=tex; view()
