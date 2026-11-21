random.seed(51)
begin2(7,"WallArchModule"); S="Stone"
W_=16.0; D_=2.4
# plinth + base courses
T(box(S,(W_,D_+.6,.6),(0,-.3,.3),bevel=.06),"Base")
moulding_x(S,[(-1.2,.6),(-1.2,.85),(-1.0,1.05),(-.9,1.05),(-.9,1.2),(1.2,1.2),(1.2,.6)],-W_/2,W_/2,"Base")
blocks(S,-W_/2,W_/2,1.2,3.4,-1.2+.3,1.2,course=1.1,part="Base")
# pilasters (block-coursed) with capitals
for s in(-1,1):
    x0,x1=(W_/2-2.2,W_/2) if s>0 else (-W_/2,-W_/2+2.2)
    blocks(S,x0,x1,3.4,19.6,-1.5,1.2,course=1.4,lmin=2.2,lmax=2.2,part="Pilasters")
    moulding_x(S,[(-1.5,19.6),(-1.8,19.85),(-1.8,20.1),(-1.6,20.25),(1.2,20.25),(1.2,19.6)],x0-.15,x1+.15,"Pilasters")
# niche back wall (recessed brick) + arch ring
Wi=W_-4.4
blocks("Plaster",-Wi/2,Wi/2,3.4,19.6,.6,1.2,course=.55,lmin=.8,lmax=1.3,part="Niche",jit=.02)
sill=moulding_x(S,[(-.4,3.4),(-.4,3.65),(.6,3.65),(.6,3.4)],-Wi/2,Wi/2,"Niche")
cx=0; cz=14.0; ri=Wi/2; ro=Wi/2+1.1
arch_stones(S,cx,cz,ri,ro,-.9,.6,15,part="ArchRing")
# spandrel fill above arch to cornice (clipped blocks)
for s in(-1,1):
    for k in range(6):
        z=14.0+k*1.0; 
        if z>20.2: break
        xin=math.sqrt(max(ro**2-(z+.5-cz)**2,0)) if z+.5-cz<ro else 0
        xa,xb=(xin,Wi/2) if s>0 else (-Wi/2,-xin)
        if xb-xa>.3: T(box(S,(xb-xa-.03,1.5,.97),((xa+xb)/2,-.15,z+.5),bevel=.06),"Spandrels")
moulding_x(S,[(-.9,20.25),(1.2,20.25),(1.2,20.9),(-.9,20.9)],-W_/2,W_/2,"Cornice")
moulding_x(S,[(-.9,20.9),(-1.3,21.1),(-1.4,21.45),(-1.9,21.75),(-2.0,22.2),(1.2,22.2),(1.2,20.9)],-W_/2,W_/2,"Cornice")
moulding_x(S,[(-2.0,22.2),(-2.3,22.35),(-2.3,22.7),(1.2,22.7),(1.2,22.2)],-W_/2,W_/2,"Cornice")
for i in range(8): T(box(S,(.5,.6,.5),(-W_/2+1+i*2,-1.15,20.6),bevel=.05),"Cornice")
# fallen fragments low at base
for i in range(4):
    s=random.uniform(.6,1.2); T(box(S,(s*1.3,s,s*.7),(random.uniform(-4,4),-2.6-random.uniform(0,1.5),s*.35),rot=(0,0,random.uniform(0,90)),bevel=.12),"Fallen")
parts=finish2(); tex=bake_asset(2048); R=export2(); R["tex"]=tex; view()
