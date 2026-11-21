begin2(7,"Hourglass"); G="Gold"
SURF["Gold"]=((.4,.26,.06),(.85,.66,.25),(.2,.45),1,6,.05,.7,.2,.6)
SURF["Sand"]=((.48,.36,.2),(.78,.64,.42),(.9,1),0,20,0,.3,.4,0)
def T(o,n): tag(o,n); return o
plate=[(0,0),(2.15,0),(2.2,.08),(2.1,.16),(2.15,.22),(2.0,.32),(1.9,.36),(1.9,.42),(0,.42)]
T(lathe(G,plate,v=48),"Plates")
T(lathe(G,[(z,6.4-y) for z,y in plate],v=48),"Plates")
for i in range(6):
    a=2*math.pi*i/6+math.pi/6; T(sphere(G,.16,(math.cos(a)*1.65,math.sin(a)*1.65,-.12),(1,1,.8),seg=12),"Feet") if False else None
bal=[(0,0),(.12,0),(.12,.15),(.18,.25),(.1,.4),(.08,.8),(.14,1.0),(.08,1.2),(.07,2.0),(.12,2.35),(.17,2.6),(.12,2.85),(.07,3.2),(.07,4.0),(.14,4.2),(.08,4.4),(.08,5.0),(.18,5.15),(.12,5.4),(.12,5.56),(0,5.56)]
for i in range(4):
    a=2*math.pi*i/4+math.pi/4; T(lathe(G,bal,loc=(math.cos(a)*1.72,math.sin(a)*1.72,.42),v=16),"Pillars")
# gothic tracery panels (pointed arches) top and bottom between pillars
def garch(cx,cy,ang,z0,w,h,flip=False):
    pts=[]
    for t in np.linspace(0,1,14):
        x=(t-.5)*w; zz=h*(1-(2*abs(t-.5))**1.6)
        pts.append((cx+math.cos(ang)*x,cy+math.sin(ang)*x,z0+(-zz if flip else zz)))
    return T(tube(G,pts,.04,v=6),"Tracery")
for i in range(4):
    a=2*math.pi*i/4+math.pi/4; b=a+math.pi/2
    p=Vector((math.cos(a),math.sin(a),0))*1.72; q=Vector((math.cos(b),math.sin(b),0))*1.72; m=(p+q)/2; ang=math.atan2(q.y-p.y,q.x-p.x); w=(q-p).length
    for k in(-1,0,1):
        garch(m.x+math.cos(ang)*k*w/3,m.y+math.sin(ang)*k*w/3,ang,.45,w/3,.75)
        garch(m.x+math.cos(ang)*k*w/3,m.y+math.sin(ang)*k*w/3,ang,5.95,w/3,.75,True)
    for k in range(4):
        x=-.5+k/3; T(seg(G,(m.x+math.cos(ang)*x*w,m.y+math.sin(ang)*x*w,.42),(m.x+math.cos(ang)*x*w,m.y+math.sin(ang)*x*w,.45+(.0)),.04,v=6),"Tracery") if False else None
bulb=[(.0,.43),(.95,.43),(1.15,.7),(1.2,1.2),(1.1,1.9),(.75,2.6),(.3,3.05),(.12,3.2),(.3,3.35),(.75,3.8),(1.1,4.5),(1.2,5.2),(1.15,5.7),(.95,5.97),(0,5.97)]
T(lathe("Glass",bulb,v=32,alpha=.28),"Bulbs_Glass")
T(lathe(G,[(.1,3.12),(.25,3.12),(.25,3.28),(.1,3.28),(.1,3.12)],v=24,cap=False),"Waist")
T(lathe("Sand",[(0,.44),(.94,.44),(1.1,.7),(1.0,1.0),(.6,1.4),(.2,1.65),(0,1.7)],v=32),"Sand")
T(lathe("Sand",[(0,4.3),(.25,3.85),(.6,4.0),(1.0,4.5),(1.14,4.9),(0,4.95)],v=32),"Sand")
T(seg("Sand",(0,0,1.7),(0,0,3.9),.03,v=6),"Sand")
parts=finish2(); tex=bake_asset(1024); R=export2(); R["tex"]=tex; view()
