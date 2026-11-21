
import math
from mathutils import Vector, Matrix
from ch5lib import *
X90=(math.pi/2,0,0)
def cell_uv(i):
    c=i%4; r=i//4
    return (c/4, 1-(r+1)/4, (c+1)/4, 1-r/4)
C=10.3         # door centre height (frame rim rests on the floor)
SLIDE=17.5
def Y(prof): return [(r,-y) for r,y in prof]     # (r, worldY) -> lathe (r,z) for R matrix
def build_vault(name="CH05_VaultDoorV2"):
    A=Asset(name)
    R=T((0,0,C),X90)
    # ---------- Frame (wall at y=0, frame protrudes to y=-0.8)
    A.lathe("Steel",Y([(7.8,0.0),(10.3,0.0),(10.3,-0.5),(10.0,-0.8),(7.8,-0.8),(7.8,0.0)]),R,seg=72,cap=False,group="Frame")
    A.lathe("Brass",Y([(7.5,-0.1),(7.8,-0.1),(7.8,-0.7),(7.5,-0.7),(7.5,-0.1)]),R,seg=72,cap=False,group="Frame")
    # ---------- Rail (top track the door hangs from) + wall brackets
    A.box("BlackIron",(37.3,2.4,0.8),T(((-10.3+27)/2,-2.0,C+9.8)),group="Rail")
    for x in (14.0,21.0,26.0):
        A.box("BlackIron",(1.2,0.8,0.8),T((x,-0.4,C+9.8)),group="Rail")
    for x in (-10.55,27.25):
        A.box("Brass",(0.5,2.6,1.0),T((x,-2.0,C+9.8)),group="Rail")
    # ---------- Door (slides along +X)
    G="Door"
    A.lathe("Steel",Y([(8.6,-0.8),(8.6,-2.6),(8.3,-2.9),(0,-2.9)]),R,seg=72,group=G)
    A.lathe("Brass",Y([(7.2,-2.9),(8.2,-2.9),(8.2,-3.1),(7.2,-3.1),(7.2,-2.9)]),R,seg=72,cap=False,group=G)
    for k in range(16):
        a=k*2*math.pi/16+math.pi/16
        A.dome("Brass",0.18,0.14,T((7.7*math.cos(a),-3.1,C+7.7*math.sin(a)),X90),seg=10,group=G)
    # radial locking bars between wheel and rim
    for k in range(8):
        a=math.pi/8+k*math.pi/4
        M=T((5.75*math.cos(a),-3.05,C+5.75*math.sin(a)),(0,-a,0))
        A.box("Chrome",(2.5,0.3,0.5),M,group=G)
        A.box("BlackIron",(0.5,0.4,0.7),M@T((1.5,-0.05,0)),group=G)
    A.uvbox("Labels",(1.8,0.02,0.9),T((0,-2.91,C+5.7)),cell_uv(6),group=G)
    A.uvbox("Labels",(1.8,0.02,0.9),T((0,-2.91,C-5.7)),cell_uv(14),group=G)
    # hub + hand wheel
    A.cyl("Brass",1.6,0.6,T((0,-3.2,C),X90),seg=32,group=G)
    A.dome("BlackIron",0.9,0.5,T((0,-3.5,C),X90),seg=24,group=G)
    A.torus("Chrome",4.0,0.22,T((0,-3.3,C),X90),seg=48,rseg=10,group=G)
    for k in range(3):
        a=math.pi/2+k*2*math.pi/3
        A.tube("Chrome",[(1.6*math.cos(a),-3.3,C+1.6*math.sin(a)),(3.78*math.cos(a),-3.3,C+3.78*math.sin(a))],0.18,seg=10,group=G)
        A.cyl("Rubber",0.25,0.9,T((4.0*math.cos(a+math.pi/3),-3.3,C+4.0*math.sin(a+math.pi/3)),(math.pi/2,0,0)) if False else Matrix.Translation((999,999,999)),group="_skip")
    # top carriage (saddle on the door arc) touching the rail underside, bottom skid on the floor
    def saddle(top, sign):
        th=math.asin(3/8.6); pts=[(-3,top)]
        for i in range(17):
            a=(math.pi/2 if sign>0 else 3*math.pi/2)+ (th-2*th*i/16)*(1 if sign>0 else -1)
            pts.append((8.6*math.cos(a), C+8.6*math.sin(a)))
        pts.append((3,top))
        return pts
    for top,sg in ((C+9.4,1),(0.0,-1)):
        pts=saddle(top,sg)
        A.prism_x("BlackIron",-2.9,-0.8,[(-x,z) for x,z in pts],T((0,0,0),(0,0,math.pi/2)) @ T((0,0,0)),group=G)
    # ---------- Lever (left of the door)
    LX=-13.5; PZ=3.8; PY=-0.8
    A.box("BlackIron",(2,1.6,3),T((LX,-0.8,1.5)),group="LeverBase")
    A.box("Brass",(2.2,1.6,0.2),T((LX,-0.8,3.1)),group="LeverBase")
    for sx in (-0.6,0.6):
        A.box("Brass",(0.25,1.0,1.0),T((LX+sx,PY,3.7)),group="LeverBase")
    A.box("Chrome",(1.0,0.08,0.55),T((LX,-1.64,2.0)),group="LeverBase")
    A.uvbox("VUMeter",(0.9,0.02,0.45),T((LX,-1.69,2.0)),group="LeverBase")
    A.uvbox("Labels",(1.4,0.02,0.6),T((LX,-1.61,1.1)),cell_uv(4),group="LeverBase")
    A.cyl("Steel",0.35,0.95,T((LX,PY,PZ),(0,math.pi/2,0)),seg=20,group="LeverPivot")
    tilt=0.0   # resting pose: straight up
    d=Vector((0,math.sin(tilt),math.cos(tilt)))
    p0=Vector((LX,PY,PZ))+d*0.33
    A.tube("Brass",[p0,p0+d*2.4],0.14,seg=12,group="LeverArm")
    A.tube("Rubber",[p0+d*2.4,p0+d*3.3],0.2,seg=14,group="LeverArm")
    hm=Matrix.Translation(p0+d*3.3) @ Vector((0,0,1)).rotation_difference(d).to_matrix().to_4x4()
    A.dome("Light_Red",0.3,0.3,hm,seg=16,group="LeverArm")
    A.parts.pop(("_skip","Rubber"),None)
    return A.build(origin_by_group={"Door":(0,-2.0,C),"LeverArm":(LX,PY,PZ),"LeverPivot":(LX,PY,PZ)})
