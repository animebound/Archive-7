# cannon builder (Claude 2026-11-11). Barrel points -Y, elevated 12 deg, trunnion pivot (0,0,3.4). Base footprint ~6x7.
ELEV=78
PIV=Vector((0,0,3.4))
RX=Matrix.Rotation(math.radians(ELEV),4,'X')
def W(v): return PIV+(RX@Vector(v)).to_3d() if False else PIV+(RX.to_3x3()@Vector(v))
def T(o,n): tag(o,n); return o
BARREL=[(0,-3.9),(.6,-3.8),(1.1,-3.5),(1.25,-3.0),(1.2,-2.4),(1.15,-1.6),(1.05,0),(.95,2.5),(.9,4.5),(.95,5.7),(1.2,5.8),(1.2,6.5),(.62,6.5),(.62,5.7)]
def rr(z):
    pts=[p for p in BARREL]
    for (r0,z0),(r1,z1) in zip(pts,pts[1:]):
        if z0<=z<=z1 and z1>z0: return lerp(r0,r1,(z-z0)/(z1-z0))
    return 1.0
def barrel(key,part,prof=None,v=28):
    return T(lathe(key,prof or BARREL,loc=tuple(PIV),rot=(ELEV,0,0),v=v),part)
def band(key,part,z0,z1,grow=.16,v=28):
    r=rr((z0+z1)/2)
    return T(lathe(key,[(r-.03,z0),(r+grow,z0),(r+grow,z1),(r-.03,z1)],loc=tuple(PIV),rot=(ELEV,0,0),v=v,cap=False),part)
def bl(key,part,fn):   # barrel-local object: fn returns kwargs positions already in world via W
    pass
def mount(cheek,base,trun,x=1.75,bevel=.08):
    # base plate z0..0.8 ; cheeks up to trunnion
    T(box(base,(5.0,6.6,.8),(0,.3,.4),bevel=bevel),"Base_"+base)
    for s in(-1,1):
        T(box(cheek,(.7,4.0,2.2),(s*x,.3,1.9),bevel=bevel),"Cheeks_"+cheek)
        T(cyl(trun,.45,1.0,(s*(x+.85),0,PIV.z),rot=(0,90,0),v=14),"Trunnions_"+trun)
    T(box(base,(3.0,1.2,.9),(0,2.9,1.25),bevel=bevel),"Base_"+base) # rear block holds elevation screw
def muzzle_glow(theme,col,r=.55):
    return T(lathe("Fire"+theme,[(0,5.45),(r,5.55),(r,5.75),(0,5.78)],loc=tuple(PIV),rot=(ELEV,0,0),v=18,emit=col),"MuzzleGlow_Glow")
