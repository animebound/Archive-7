
import math
from mathutils import Vector, Matrix
from ch5lib import *
X90=(math.pi/2,0,0)
def cell_uv(i):
    c=i%4; r=i//4
    return (c/4, 1-(r+1)/4, (c+1)/4, 1-r/4)
def lamp_y(A, mat, x, yface, z, r=0.07, base_r=0.09, base_d=0.06, group="Main"):
    A.cyl("BlackIron",base_r,base_d,T((x,yface-base_d/2,z),X90),seg=14,group=group)
    A.dome(mat,r,r*0.85,T((x,yface-base_d,z),X90),seg=14,group=group)
RZ=9.4; RX=1.4; RR=1.25
def build_tapedeck(name="CH05_TapeMainframe"):
    A=Asset(name)
    A.box("BlackIron",(5.8,2.8,0.3),T((0,0,0.15)))
    A.box("PaintedMetal",(6,2.4,11.4),T((0,0.3,6.0)))                 # back block y -0.9..1.5
    A.box("PaintedMetal",(6,0.6,5.9),T((0,-1.2,0.3+5.9/2)))           # lower front z 0.3..6.2
    A.box("PaintedMetal",(6,0.6,0.5),T((0,-1.2,11.45)))               # top band z 11.2..11.7
    for sx in (-2.85,2.85):
        A.box("PaintedMetal",(0.3,0.6,5.0),T((sx,-1.2,8.7)))          # stiles
    A.box("BlackIron",(6.2,3.2,0.3),T((0,0,11.85)))
    # reel bay
    A.box("BlackIron",(5.4,0.05,5.0),T((0,-0.925,8.7)))
    for sx in (-RX,RX):
        A.cyl("Chrome",0.35,0.1,T((sx,-1.0,RZ),X90),seg=20)
    A.box("BlackIron",(1.4,0.4,0.6),T((0,-1.15,7.35)))
    for sx in (-0.9,0.9):
        A.cyl("Chrome",0.15,0.4,T((sx,-1.15,7.2),X90),seg=16)
    A.uvbox("Labels",(1.2,0.02,0.6),T((0,-0.96,10.6)),cell_uv(9))
    A.uvbox("Glass",(5.4,0.04,5.0),T((0,-1.48,8.7)))
    for sx,g in ((-RX,"ReelL"),(RX,"ReelR")):
        A.cyl("Steel",RR,0.06,T((sx,-1.08,RZ),X90),seg=40,group=g)
        A.cyl("Rubber",0.95,0.2,T((sx,-1.21,RZ),X90),seg=40,group=g)
        A.lathe("Steel",[(0.95,1.31),(RR,1.31),(RR,1.37),(0.95,1.37),(0.95,1.31)],T((sx,0,RZ),X90),seg=40,cap=False,group=g)
        A.cyl("Chrome",0.3,0.14,T((sx,-1.38,RZ),X90),seg=20,group=g)
        for k in range(3):
            a=k*2*math.pi/3+0.3
            c=0.625
            A.box("Chrome",(0.65,0.06,0.18),T((sx+c*math.cos(a),-1.34,RZ+c*math.sin(a)),(0,-a,0)),group=g)
    # tape running from reel to reel under the rollers and head block
    pa=200*math.pi/180; pb=-20*math.pi/180
    path=[(-RX+0.95*math.cos(pa),-1.21,RZ+0.95*math.sin(pa)),(-1.06,-1.21,7.25),(-0.9,-1.21,7.04),(0.9,-1.21,7.04),(1.06,-1.21,7.25),(RX-0.95*math.cos(pa),-1.21,RZ+0.95*math.sin(pa))]
    A.tape("Rubber",path,0.2,thick=0.02,up=(0,1,0))
    # controls
    for sx in (-1.3,1.3):
        A.box("Chrome",(1.6,0.08,0.8),T((sx,-1.54,5.4)))
        A.uvbox("VUMeter",(1.4,0.02,0.7),T((sx,-1.59,5.4)))
    for i,x in enumerate((-2.1,-0.7,0.7,2.1)):
        A.box("BlackIron",(1.0,0.1,0.55),T((x,-1.55,4.5)))
        A.uvbox("Labels",(0.9,0.12,0.45),T((x,-1.66,4.5)),cell_uv([10,11,12,13][i]))
    pat=["Light_Red","Light_Cyan","Light_Cyan","Light_Red","Light_Cyan","Light_Cyan","Light_Red","Light_Cyan","Light_Cyan","Light_Red"]
    for i,c in enumerate(pat):
        lamp_y(A,c,-2.25+i*0.5,-1.5,3.8)
    A.uvbox("Labels",(2.0,0.02,1.0),T((-1.3,-1.51,3.0)),cell_uv(8))
    A.uvbox("Labels",(2.0,0.02,1.0),T((1.3,-1.51,3.0)),cell_uv(9))
    for k in range(9):
        A.box("BlackIron",(4.6,0.06,0.08),T((0,-1.53,0.8+k*0.18)))
    return A.build(origin_by_group={"ReelL":(-RX,-1.2,RZ),"ReelR":(RX,-1.2,RZ)})
