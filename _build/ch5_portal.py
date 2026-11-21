
import math
from mathutils import Vector, Matrix
from ch5lib import *
X90=(math.pi/2,0,0)
def cell_uv(i):
    c=i%4; r=i//4
    return (c/4, 1-(r+1)/4, (c+1)/4, 1-r/4)
C=13.0   # ring centre height
def build_portal(name="CH05_ChronoGate"):
    A=Asset(name)
    R=T((0,0,C),X90)      # lathe Z axis -> world -Y ; lathe 'z' = -world y
    def P(r,ang,d=0.0): return Vector((r*math.cos(ang), -d, C+r*math.sin(ang)))
    # main ring (front face at lathe z=+1 -> world y=-1)
    A.lathe("Steel",[(9.2,-0.6),(9.4,-1.0),(11.2,-1.0),(11.5,-0.7),(11.5,0.7),(11.2,1.0),(9.4,1.0),(9.2,0.6),(9.2,-0.6)],R,seg=96,cap=False)
    A.lathe("Light_Cyan",[(9.0,-0.4),(9.2,-0.4),(9.2,0.4),(9.0,0.4),(9.0,-0.4)],R,seg=96,cap=False)
    A.lathe("PortalFluid",[(9.0,-0.02),(9.0,0.02)],R,seg=96,group="Surface")
    angs=[k*math.pi/4 for k in range(8)]
    for a in angs:
        half = math.radians(14.2) if abs(a-3*math.pi/2)<1e-3 else math.radians(6)
        # outer rim clamp (sits on r=11.5 rim)
        A.arc_ring("BlackIron",[(11.5,-0.7),(12.2,-0.7),(12.2,0.7),(11.5,0.7)],a-half,a+half,R,seg=8 if half<0.2 else 16)
        # front + back face clamps on the flat annulus
        for side in (1,-1):
            A.arc_ring("BlackIron",[(9.4,side*1.0),(11.2,side*1.0),(11.2,side*1.4),(9.4,side*1.4)] if side>0 else [(9.4,-1.4),(11.2,-1.4),(11.2,-1.0),(9.4,-1.0)],a-math.radians(5),a+math.radians(5),R,seg=6)
        # brass rivets on the front clamp face
        for dr in (9.8,10.8):
            for da in (-3.2,3.2):
                p=P(dr,a+math.radians(da),1.4)
                A.dome("Brass",0.13,0.1,T(p,X90),seg=10)
    # copper windings between clamps
    for k in range(8):
        mid=angs[k]+math.pi/8
        for w in range(9):
            a=mid+math.radians(-12+w*3)
            A.arc_ring("Copper",[(11.5,-0.6),(11.78,-0.6),(11.78,0.6),(11.5,0.6)],a-math.radians(0.9),a+math.radians(0.9),R,seg=2)
        # glowing node in the gap on the front face
        for side in (1,-1):
            pr=[(9.6,side*1.0),(11.0,side*1.0),(10.9,side*1.2),(9.7,side*1.2)]
            if side<0: pr=pr[::-1]
            A.arc_ring("PaintedMetal",pr,angs[k]+math.radians(6),angs[k]+math.pi/4-math.radians(6),R,seg=12)
        p=P(10.3,mid,1.2)
        A.cyl("BlackIron",0.35,0.1,T(p-Vector((0,0.05,0)),X90),seg=16)
        A.dome("Light_Cyan",0.25,0.18,T(p-Vector((0,0.1,0)),X90),seg=16)
        for da in (-9,9):
            q=P(10.3,mid+math.radians(da),1.2)
            A.box("Chrome",(0.5,0.12,0.5),T(q-Vector((0,0.06,0)),(0,-(mid+math.radians(da)),0)))
    # pedestal: plinth + saddle whose top follows the r=12.2 clamp arc
    A.box("BlackIron",(10,4,0.5),T((0,0,0.25)))
    th=math.asin(3/12.2); pts=[(-3,0.5)]
    for i in range(17):
        a=3*math.pi/2+th-2*th*i/16
        pts.append((12.2*math.cos(a), C+12.2*math.sin(a)))
    pts.append((3,0.5))
    # prism_x extrudes along X with (y,z) points; rotate so it extrudes along Y with (x,z)
    A.prism_x("PaintedMetal",-1.4,1.4,[(-x,z) for x,z in pts],T((0,0,0),(0,0,math.pi/2)))
    A.uvbox("Labels",(2.4,0.02,0.4),T((0,-2.01,0.25)),cell_uv(1))
    A.uvbox("Labels",(1.6,0.02,0.4),T((-3.6,-2.01,0.25)),cell_uv(0))
    A.uvbox("Labels",(1.6,0.02,0.4),T((3.6,-2.01,0.25)),cell_uv(5))
    # ---- cables
    def clamp_pt(a,y): 
        return Vector((12.2*math.cos(a), y, C+12.2*math.sin(a))), Vector((math.cos(a),0,math.sin(a)))
    CEIL=30.0; WALL=25.0
    # top: three thick cables to ceiling
    for y,xe in ((-0.5,-2.0),(0.0,0.0),(0.5,2.0)):
        s,d=clamp_pt(math.pi/2,y)
        A.tube("Rubber",cable_path(s,d,(xe,y,CEIL-0.2),(0,0,1),slack=0.3),0.2,seg=12)
    A.box("Steel",(5.2,1.6,0.2),T((0,0,CEIL-0.1)))
    # diagonals up to ceiling
    for a,xe in ((math.pi/4,13.5),(3*math.pi/4,-13.5)):
        for y in (-0.3,0.3):
            s,d=clamp_pt(a,y)
            A.tube("Rubber",cable_path(s,d,(xe,y,CEIL-0.2),(0,0,1),slack=0.45),0.2,seg=12)
        s,d=clamp_pt(a,0.0)
        A.tube("Copper",cable_path(s,d,(xe,0.0,CEIL-0.2),(0,0,1),slack=0.45),0.08,seg=8)
        A.box("Steel",(1.4,1.4,0.2),T((xe,0,CEIL-0.1)))
    # sides to the walls
    for a,xe,sg in ((0.0,WALL-0.2,1),(math.pi,-(WALL-0.2),-1)):
        for y in (-0.3,0.3):
            s,d=clamp_pt(a,y)
            pth=cable_path(s,d,(xe,y,19.0),(sg,0,0),slack=0.5)
            for p in pth[1:-1]: p.z-= 2.2*math.sin(math.pi*(abs(p.x)-12.2)/(WALL-12.4)) if 12.2<abs(p.x)<WALL-0.2 else 0
            A.tube("Rubber",pth,0.2,seg=12)
        s,d=clamp_pt(a,0.0)
        pth=cable_path(s,d,(xe,0.0,19.0),(sg,0,0),slack=0.5)
        for p in pth[1:-1]: p.z-= 2.2*math.sin(math.pi*(abs(p.x)-12.2)/(WALL-12.4)) if 12.2<abs(p.x)<WALL-0.2 else 0
        A.tube("Copper",pth,0.08,seg=8)
        A.box("Steel",(0.2,1.4,1.4),T((sg*(WALL-0.1),0,19.0)))
    # lower diagonals down to floor sockets
    for a,xe in ((5*math.pi/4,-15.0),(7*math.pi/4,15.0)):
        for y in (-0.3,0.3):
            s,d=clamp_pt(a,y)
            A.tube("Rubber",cable_path(s,d,(xe,y,0.3),(0,0,-1),slack=0.4),0.2,seg=12)
        A.box("BlackIron",(1.6,1.6,0.3),T((xe,0,0.15)))
    return A.build(origin_by_group={"Main":(0,0,0),"Surface":(0,0,C)})
