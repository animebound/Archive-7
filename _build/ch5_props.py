
import math, random
from mathutils import Vector, Matrix
from ch5lib import *
X90=(math.pi/2,0,0)
def cell_uv(i):
    c=i%4; r=i//4
    return (c/4, 1-(r+1)/4, (c+1)/4, 1-r/4)

def build_tank(name="CH05_FluidTank"):
    A=Asset(name)
    oct_rot=T((0,0,0),(0,0,math.radians(22.5)))
    A.lathe("BlackIron",[(2.9,0),(2.9,0.4),(2.7,0.55),(2.7,1.2),(2.55,1.4),(0,1.4)],oct_rot,seg=8)
    ap=2.7*math.cos(math.radians(22.5))
    A.uvbox("Labels",(1.6,0.02,0.5),T((0,-(ap+0.01),0.875)),cell_uv(15))
    A.cyl("Brass",2.45,0.4,T((0,0,1.6)),seg=40)
    A.lathe("Glass",[(2.1,1.8),(2.2,1.8),(2.2,10.8),(2.1,10.8),(2.1,9.0)],seg=48,cap=False)
    A.lathe("PortalFluid",[(2.1,1.8),(2.1,9.0),(0,9.0)],seg=48)
    for k in range(4):
        a=math.pi/4+k*math.pi/2
        A.cyl("Steel",0.12,9.0,T((2.32*math.cos(a),2.32*math.sin(a),6.3)),seg=12)
    A.cyl("Brass",2.45,0.4,T((0,0,11.0)),seg=40)
    A.lathe("BlackIron",[(2.7,11.2),(2.7,11.6),(2.4,11.9),(1.6,12.4),(0.6,12.6),(0,12.6)],seg=40)
    A.tube("Copper",[(0,0,12.6),(0,0,13.3),(0,0.12,13.7),(0,0.45,13.98),(0,0.9,14.1),(0,2.5,14.1),(0,2.95,13.98),(0,3.28,13.7),(0,3.4,13.3),(0,3.4,0.15)],0.3,seg=14)
    A.cyl("Copper",0.5,0.15,T((0,3.4,0.075)),seg=20)
    A.cyl("Light_Cyan",0.12,0.02,T((0,-ap-0.01,0.3),X90),seg=12) if False else None
    return A.build()

def build_gun(name="CH05_TemporalDisplacer"):
    A=Asset(name)
    A.box("BlackIron",(0.5,1.6,0.6),T((0,0,0)))
    A.prism_x("Rubber",-0.18,0.18,[(0.25,-0.3),(0.75,-0.3),(0.95,-1.25),(0.55,-1.3)])
    A.tube("Steel",[(0,-0.2,-0.3),(0,-0.2,-0.55),(0,-0.05,-0.72),(0,0.2,-0.76),(0,0.4,-0.76)],0.035,seg=8)
    A.box("Chrome",(0.08,0.1,0.25),T((0,0.1,-0.425)))
    A.cyl("Steel",0.2,0.8,T((0,-1.2,0),X90),seg=20)
    for k in range(5):
        A.torus("Copper",0.25,0.05,T((0,-0.92-k*0.14,0),X90),seg=24,rseg=8)
    A.lathe("Chrome",[(0.2,0),(0.3,0.05),(0.36,0.22),(0.4,0.32),(0.33,0.34),(0.25,0.25)],T((0,-1.6,0),X90),seg=28)
    A.lathe("Light_Cyan",[(0.25,0.25),(0,0.25)],T((0,-1.6,0),X90),seg=28,cap=False)
    # vertical fluid vial
    A.cyl("Brass",0.25,0.08,T((0,0.3,0.34)),seg=20)
    A.lathe("Glass",[(0.2,0.38),(0.22,0.38),(0.22,1.0),(0.2,1.0),(0.2,0.9)],T((0,0.3,0)),seg=24,cap=False)
    A.lathe("PortalFluid",[(0.2,0.38),(0.2,0.9),(0,0.9)],T((0,0.3,0)),seg=24)
    A.cyl("Brass",0.25,0.08,T((0,0.3,1.04)),seg=20)
    A.dome("Brass",0.12,0.1,T((0,0.3,1.08)),seg=14)
    A.uvbox("VUMeter",(0.5,0.02,0.25),T((0.26,-0.1,0.05),(0,0,math.pi/2)))
    A.uvbox("VUMeter",(0.5,0.02,0.25),T((-0.26,-0.1,0.05),(0,0,-math.pi/2)))
    A.cyl("Brass",0.12,0.15,T((0,0.875,0.05),X90),seg=16)
    A.dome("Light_Cyan",0.06,0.05,T((0,-0.6,0.3)),seg=12)
    return A.build()

def build_tape_sets():
    out=[]
    W=0.9
    # long sagging spans (ends meet walls/pipes when placed)
    for L,sag in ((20,0.8),(40,1.6),(70,2.6)):
        A=Asset(f"CH05_HazardTape_Span{L}")
        A.tape("HazardTape",catenary((-L/2,0,0),(L/2,0,0),sag,n=max(16,int(L))),W)
        out+=A.build()
    # X across a doorway / vault (16 wide x 22 tall), strips touch at the crossing
    A=Asset("CH05_HazardTape_DoorX")
    A.tape("HazardTape",[(-8,0.01,0),(8,0.01,22)],W,thick=0.02)
    A.tape("HazardTape",[(8,-0.01,0),(-8,-0.01,22)],W,thick=0.02)
    A.tape("HazardTape",[(-8,-0.03,14),(8,-0.03,14)],W,thick=0.02)
    out+=A.build()
    # 3-post barrier, 24 long
    A=Asset("CH05_HazardBarrier")
    xs=(-12,0,12)
    for x in xs:
        A.cyl("BlackIron",0.6,0.12,T((x,0,0.06)),seg=20)
        A.lathe("BlackIron",[(0.45,0.12),(0.15,0.3),(0,0.3)],T((x,0,0)),seg=20)
        A.cyl("Steel",0.1,3.5,T((x,0,0.3+1.75)),seg=14)
        A.lathe("Light_Amber",[(0.14,3.8),(0.14,3.95),(0.08,4.05),(0,4.08)],T((x,0,0)),seg=14)
    for a,b in ((0,1),(1,2)):
        x0=xs[a]+0.1; x1=xs[b]-0.1
        A.tape("HazardTape",catenary((x0,0,3.4),(x1,0,3.4),0.35,n=20),W)
    out+=A.build()
    return out
