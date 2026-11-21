import random; random.seed(11)
begin2(6,"StoneBridge"); S="MossyStone"
def T(o,n): tag(o,n); return o
HL=8.5; W=2.9; FT=.5
c=15.5; h=3.2; Rr=(c*c/4+h*h)/(2*h); SPZ=-3.6; CZ=SPZ+h-Rr
ztop=lambda y:.2+1.7*(1-(y/HL)**2)
def arch(y,R): return CZ+math.sqrt(max(R*R-y*y,0))
def prism(poly,x0,x1,key=S):
    ar=sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly)))
    if ar<0: poly=poly[::-1]
    m=len(poly); vs=[(x0,y,z) for y,z in poly]+[(x1,y,z) for y,z in poly]
    fs=[tuple(range(m))[::-1],tuple(range(m,2*m))]+[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)]
    me=bpy.data.meshes.new("p"); me.from_pydata(vs,[],fs); me.update()
    o=bpy.data.objects.new("p",me); bpy.context.scene.collection.objects.link(o); return _fin(o,key,None,0,False)
ys=np.linspace(-HL,HL,40)
sp=c/2
arc=[(y,arch(y,Rr)) for y in np.linspace(sp,-sp,40)]
core=[(y,ztop(y)-.3) for y in ys]+[(HL,-5),(sp+.6,-5),(sp,SPZ)]+arc[1:-1]+[(-sp,SPZ),(-sp-.6,-5),(-HL,-5)]
T(prism(core,-W,W),"Core")
ys2=np.linspace(-HL,HL,60)
for s in(-1,1):
    x0,x1=(W,W+FT) if s>0 else (-W-FT,-W)
    # voussoir ring
    a0=math.asin(sp/Rr); n=int(2*a0*(Rr+.45)/.7)
    for i in range(n):
        t0=-a0+2*a0*i/n; t1=-a0+2*a0*(i+1)/n
        pts=[(Rr*math.sin(t0),CZ+Rr*math.cos(t0)),(Rr*math.sin(t1),CZ+Rr*math.cos(t1)),((Rr+.95)*math.sin(t1),CZ+(Rr+.95)*math.cos(t1)),((Rr+.95)*math.sin(t0),CZ+(Rr+.95)*math.cos(t0))]
        pr=.05 if i%2 else .1
        o=prism(pts,x0-(pr if s<0 else 0),x1+(pr if s>0 else 0)); md=o.modifiers.new("b","BEVEL"); md.width=.06; md.segments=2; T(o,"ArchStones")
    # bonded wall stones clipped to spandrel region
    region=[(y,ztop(y)-.3) for y in ys2]+[(HL,-5),(sp+.6,-5),(sp,SPZ)]+[((Rr+.95)*math.sin(t),CZ+(Rr+.95)*math.cos(t)) for t in np.linspace(a0,-a0,50)][0:1]
    outer=[((Rr+.95)*math.sin(t),CZ+(Rr+.95)*math.cos(t)) for t in np.linspace(a0,-a0,50)]
    region=[(y,ztop(y)-.3) for y in ys2[::-1]][::-1]
    region=[(y,ztop(y)-.3) for y in ys2]+[(HL,-5),(sp+.6,-5)]+outer+[(-sp-.6,-5),(-HL,-5)]
    clip=prism(region,x0-.3,x1+.3)
    bricks=[]
    z=-5.0; row=0
    while z<2.0:
        hgt=random.uniform(.45,.6); y=-HL-random.uniform(0,.8)
        while y<HL:
            L=random.uniform(.8,1.5); dep=random.uniform(-.02,.05)
            bx=raw_box((FT+dep,L-.012,hgt-.012),((x0+x1)/2+s*dep/2,y+L/2,z+hgt/2))
            md=bx.modifiers.new("b","BEVEL"); md.width=.05; md.segments=1
            bpy.context.view_layer.objects.active=bx; bpy.ops.object.select_all(action='DESELECT'); bx.select_set(True); bpy.ops.object.modifier_apply(modifier="b")
            bricks.append(bx); y+=L
        z+=hgt; row+=1
    bpy.ops.object.select_all(action='DESELECT')
    for b in bricks: b.select_set(True)
    bpy.context.view_layer.objects.active=bricks[0]; bpy.ops.object.join(); wall=bpy.context.view_layer.objects.active
    boolop(wall,clip,'INTERSECT')
    T(_fin(wall,S),"WallStones")
    # parapet stones following slope + coping
    yy=-HL
    while yy<HL-.05:
        L=min(random.uniform(.9,1.3),HL-yy); ym=yy+L/2; zb=ztop(ym)-.3+ .3
        sl=math.degrees(math.atan2(ztop(yy+L)-ztop(yy),L))
        T(box(S,(FT+.1,L-.02,.85),((x0+x1)/2,ym,zb+.425),rot=(sl,0,0),bevel=.07),"Parapet")
        T(box(S,(FT+.3,L-.02,.22),((x0+x1)/2,ym,zb+.85+.11),rot=(sl,0,0),bevel=.06),"Parapet")
        yy+=L
# deck slabs
yy=-HL
while yy<HL-.05:
    L=min(random.uniform(.8,1.1),HL-yy); ym=yy+L/2; sl=math.degrees(math.atan2(ztop(yy+L)-ztop(yy),L))
    xs=[-W]+sorted(random.uniform(-1.5,1.5) for _ in range(2))+[W]
    for i in range(3):
        T(box(S,(xs[i+1]-xs[i]-.02,L-.02,.3),((xs[i]+xs[i+1])/2,ym,ztop(ym)-.15),rot=(sl,0,0),bevel=.05),"Deck")
    yy+=L
parts=finish2()
tex=bake_asset(2048)
R=export2(); R["tex"]=tex; view()
