
import math, random
from mathutils import Vector, Matrix
from ch5lib import *
X90=(math.pi/2,0,0)
def cell_uv(i):
    c=i%4; r=i//4
    return (c/4, 1-(r+1)/4, (c+1)/4, 1-r/4)
def lamp_y(A, mat, x, yface, z, r=0.07, base_r=0.09, base_d=0.06):
    """lamp on a -Y facing surface at y=yface: socket cylinder + dome, all touching"""
    A.cyl("BlackIron",base_r,base_d,T((x,yface-base_d/2,z),X90),seg=14)
    A.dome(mat,r,r*0.85,T((x,yface-base_d,z),X90),seg=14)

def build_console_large(name="CH05_ControlConsole_Large"):
    random.seed(7)
    A=Asset(name)
    A.box("BlackIron",(9.7,2.6,0.3),T((0,-0.6,0.15)))
    A.box("PaintedMetal",(10,2.8,2.9),T((0,-0.6,1.75)))
    for i,x in enumerate((-3.75,-1.25,1.25,3.75)):
        A.box("PaintedMetal",(2.4,0.06,2.5),T((x,-2.03,1.75)))
        for k in range(7):
            A.box("BlackIron",(1.4,0.05,0.07),T((x,-2.085,0.9+k*0.13)))
        hx=x+(0.95 if i%2==0 else -0.95)
        A.box("Chrome",(0.08,0.12,0.5),T((hx,-2.12,2.15)),bevel=0.03)
        A.cyl("Chrome",0.07,0.06,T((hx,-2.09,1.6),X90),seg=12)
    # desk wedge sits on cabinet, back face touches upright
    A.prism_x("PaintedMetal",-5,5,[(-2.45,3.2),(0.1,3.2),(0.1,3.9),(-2.45,3.45)])
    A.box("Rubber",(10,0.15,0.25),T((0,-2.525,3.325)))
    L=math.hypot(2.55,0.45); ang=math.atan2(0.45,2.55)
    S=T((0,-2.45,3.45),(ang,0,0))
    SM=lambda x,y,h,rz=0: S@T((x,y,h),(0,0,rz))
    for pi,px in enumerate((-3.75,-1.25,1.25,3.75)):
        A.box("BlackIron",(2.35,1.95,0.05),SM(px,1.25,0.025))
        if pi==1:
            for r in range(4):
                for c in range(3):
                    A.box("BlackIron",(0.3,0.3,0.05),SM(px-0.6+c*0.36,0.6+r*0.36,0.075))
                    A.box("Light_White",(0.24,0.24,0.05),SM(px-0.6+c*0.36,0.6+r*0.36,0.125),bevel=0.02)
            for k in range(4):
                A.cyl("Chrome",0.07,0.06,SM(px+0.6,0.6+k*0.36,0.08),seg=12)
                A.cyl("Chrome",0.025,0.2,SM(px+0.6,0.6+k*0.36,0.21),seg=8)
                A.dome("Chrome",0.04,0.04,SM(px+0.6,0.6+k*0.36,0.31),seg=10)
                A.cyl("BlackIron",0.06,0.04,SM(px+0.9,0.6+k*0.36,0.07),seg=12)
                A.dome("Light_Green" if k%2 else "Light_Red",0.05,0.04,SM(px+0.9,0.6+k*0.36,0.09),seg=12)
        elif pi==3:
            A.cyl("Light_Amber",0.34,0.05,SM(px+0.55,1.3,0.075),seg=24)
            A.cyl("BlackIron",0.12,0.2,SM(px+0.55,1.3,0.2),seg=16)
            A.lathe("Light_Red",[(0.24,0),(0.28,0.05),(0.26,0.12),(0.0,0.14)],SM(px+0.55,1.3,0.3),seg=24)
            A.uvbox("Labels",(0.7,0.02,0.35),SM(px+0.55,0.55,0.06)@T((0,0,0),(-math.pi/2,0,0)),cell_uv(2))
            for k in range(3):
                A.cyl("BlackIron",0.16,0.18,SM(px-0.55,0.6+k*0.5,0.14),seg=20)
                A.cyl("BlackIron",0.12,0.08,SM(px-0.55,0.6+k*0.5,0.27),seg=20)
                A.box("Chrome",(0.03,0.14,0.02),SM(px-0.55,0.6+k*0.5,0.32,random.uniform(-1,1))@T((0,0.05,0)))
        else:
            cols=["Light_Red","Light_Green","Light_Amber","Light_White","Light_Blue"]
            for r in range(4):
                for c in range(6):
                    x=px-0.9+c*0.36; y=0.6+r*0.38
                    A.box("BlackIron",(0.28,0.28,0.05),SM(x,y,0.075))
                    A.box(random.choice(cols),(0.21,0.21,0.05),SM(x,y,0.125),bevel=0.02)
    # upright
    A.box("PaintedMetal",(10,0.7,5.0),T((0,0.45,5.7)))
    A.box("BlackIron",(10.3,1.1,0.25),T((0,0.45,8.325)))
    for x in (-4.93,-2.5,0,2.5,4.93):
        A.box("BlackIron",(0.14,0.08,4.3),T((x,0.06,6.05)))
    A.uvbox("Labels",(2.0,0.02,0.5),T((-3.75,0.09,7.9)),cell_uv(6))
    A.uvbox("Labels",(1.6,0.02,0.4),T((1.25,0.09,7.92)),cell_uv(1))
    for x,sm in {-1.25:"Screen_Equations",1.25:"Screen_Success",3.75:"Screen_Error"}.items():
        A.box("BlackIron",(2.2,0.2,1.5),T((x,0.0,6.95)))
        A.uvbox(sm,(1.92,0.02,1.2),T((x,-0.11,6.95)))
    A.box("Chrome",(2.25,0.06,1.2),T((-3.75,0.07,6.95)))
    A.uvbox("Screen_Schematic",(2.1,0.02,1.05),T((-3.75,0.03,6.95)))
    for i,c in enumerate(["Light_Red","Light_Green","Light_Amber","Light_Green","Light_Red"]):
        lamp_y(A,c,-4.55+i*0.4,0.1,6.0,r=0.06,base_r=0.07,base_d=0.05)
    for si,x in enumerate((-3.75,-1.25,1.25,3.75)):
        for g in (-0.55,0.55):
            A.box("Chrome",(1.0,0.08,0.55),T((x+g,0.06,5.5)))
            A.uvbox("VUMeter",(0.9,0.02,0.45),T((x+g,0.01,5.5)))
        for k in range(6):
            lamp_y(A,random.choice(["Light_Red","Light_Green","Light_Amber","Light_White"]),x-0.9+k*0.36,0.1,4.95)
        for k in range(5):
            tx=x-0.72+k*0.36
            A.box("Chrome",(0.18,0.06,0.26),T((tx,0.07,4.55)))
            A.cyl("Chrome",0.025,0.2,T((tx,-0.06,4.55),X90),seg=8)
            A.dome("Chrome",0.04,0.04,T((tx,-0.16,4.55),X90),seg=10)
        A.uvbox("Labels",(0.8,0.02,0.4),T((x,0.09,4.12)),cell_uv([0,3,4,5][si]))
    for k in range(3):
        x=-4+k*0.5
        A.tube("Rubber",[(x,0.8,7.6),(x,1.1,7.6),(x,1.4,7.2),(x,1.5,6.0),(x,1.5,0.5),(x,1.5,0.0)],0.07,seg=10)
    return A.build()

def build_console_small(name="CH05_ControlConsole_Small"):
    A=Asset(name)
    A.box("BlackIron",(3.9,2.4,0.3),T((0,0,0.15)))
    A.box("PaintedMetal",(4.2,2.6,3.6),T((0,0,2.1)))
    for k in range(9):
        A.box("BlackIron",(2.6,0.05,0.08),T((0,-1.325,0.9+k*0.16)))
    A.prism_x("BlackIron",-2.1,2.1,[(-2.35,3.6),(-1.3,3.35),(-1.3,4.2),(-2.35,3.85)])
    L=math.hypot(1.05,0.35); ang=math.atan2(0.35,1.05)
    S=T((0,-2.35,3.85),(ang,0,0)); SM=lambda x,y,h: S@T((x,y,h))
    A.box("Rubber",(3.5,0.85,0.04),SM(-0.25,0.55,0.02))
    for r in range(4):
        for c in range(11):
            A.box("Light_White" if (r+c)%7 else "Light_Amber",(0.22,0.17,0.05),SM(-1.85+c*0.27,0.25+r*0.2,0.065),bevel=0.02)
    A.cyl("BlackIron",0.2,0.1,SM(1.7,0.55,0.05),seg=16)
    A.cyl("Chrome",0.04,0.4,SM(1.7,0.55,0.3),seg=8)
    A.lathe("Light_Red",[(0.06,0),(0.1,0.05),(0.1,0.1),(0.06,0.17),(0,0.18)],SM(1.7,0.55,0.5),seg=14)
    A.box("PaintedMetal",(4.2,2.6,2.7),T((0,0,5.25)))
    A.box("Light_Red",(4.2,0.1,0.15),T((0,-1.35,4.275)))
    A.box("BlackIron",(3.6,0.3,1.95),T((0,-1.45,5.4)))
    A.uvbox("Screen_Equations",(2.88,0.02,1.8),T((0,-1.61,5.4)))
    A.box("PaintedMetal",(4.2,0.45,0.225),T((0,-1.525,6.4875)))
    A.uvbox("Labels",(1.2,0.02,0.6),T((-1.2,-1.31,3.0)),cell_uv(1))
    A.uvbox("Labels",(1.0,0.02,0.5),T((1.3,-1.31,3.0)),cell_uv(0))
    for k,c in enumerate(["Light_Green","Light_Amber","Light_Red"]):
        lamp_y(A,c,0.0+k*0.3,-1.3,3.0,r=0.07,base_r=0.08,base_d=0.06)
    return A.build()
