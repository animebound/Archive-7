begin2(6,"Skeleton"); B="Bone"
def T(o,n): tag(o,n); return o
sk=[raw_sphere(1,(0,.06,5.67),(.29,.36,.31),seg=32,ring=16),raw_sphere(1,(0,-.14,5.52),(.25,.2,.22),seg=32,ring=16),
 raw_sphere(1,(0,-.22,5.34),(.17,.15,.11),seg=24,ring=12),raw_sphere(1,(0,-.29,5.6),(.24,.06,.05),seg=24,ring=12)]
for s_ in(-1,1):
    sk+=[raw_sphere(1,(s_*.19,-.2,5.43),(.08,.09,.06),seg=16,ring=8),raw_sphere(1,(s_*.24,.06,5.42),(.05,.06,.07),seg=12,ring=6)]
    sk.append(tube(B,[(s_*.2,-.18,5.42),(s_*.26,-.02,5.44),(s_*.27,.06,5.45)],.025,v=8))
cran=sculpt(sk,.01,6)
for s_ in(-1,1):
    boolop(cran,raw_sphere(1,(s_*.115,-.36,5.53),(.085,.13,.075),seg=24,ring=12))
nz=raw_cyl(.06,.3,(0,-.4,5.41),rot=(90,0,180),v=3,r2=.03); boolop(cran,nz)
boolop(cran,raw_box((1,1,.4),(0,-.1,5.03)))
for s_ in(-1,1): boolop(cran,raw_sphere(.025,(s_*.29,.06,5.45),seg=10,ring=6))
decim_to(cran,7000)
T(_fin(cran,B),"Skull")
for i in range(14):
    a=math.radians(-160+i*(140/13)); T(box(B,(.028,.034,.045),(.12*math.cos(a),-.22+.125*math.sin(a),5.215),rot=(0,0,math.degrees(a)+90),bevel=.008),"Skull")
jw=[tube(B,[(.14*math.cos(math.radians(a)),-.21+.15*math.sin(math.radians(a)),5.13) for a in range(-175,-4,10)],.04,v=10)]
for s_ in(-1,1):
    jw.append(raw_box((.03,.1,.26),(s_*.165,-.05,5.26),rot=(-25,s_*-8,0)))
    jw.append(raw_sphere(1,(s_*.18,.03,5.4),(.035,.045,.03),seg=12,ring=6))
jw.append(raw_sphere(1,(0,-.36,5.11),(.05,.035,.04),seg=12,ring=6))
T(_fin(sculpt(jw,.008,4),B),"Jaw")
for i in range(14):
    a=math.radians(-160+i*(140/13)); T(box(B,(.026,.03,.04),(.13*math.cos(a),-.21+.14*math.sin(a),5.175),rot=(0,0,math.degrees(a)+90),bevel=.008),"Jaw")
def ysp(z):
    if z<3.8: return lerp(.12,.2,(z-3.3)/.5)
    if z<4.95: return .2+.05*math.sin((z-3.8)/1.15*math.pi)
    return lerp(.2,.1,(z-4.95)/.35)
z=3.32
for i in range(24):
    st=.1 if i<5 else .095 if i<17 else .046; r=.085 if i<5 else .072 if i<17 else .05
    zc=z+st*.36; y=ysp(zc)
    T(cyl(B,r,st*.72,(0,y,zc),v=14),"Spine"); T(cyl(B,r*.92,st*.28,(0,y,z+st*.86),v=14),"Spine")
    T(box(B,(.035,r*1.8,.035),(0,y+r+r*.85,zc-.02),rot=(-25,0,0),bevel=.01),"Spine")
    T(box(B,(r*3.4,.03,.03),(0,y+r*.6,zc),bevel=.008),"Spine"); z+=st
for s in(-1,1):
    for i in range(12):
        z0=4.86-.088*i; rx=.2+.28*math.sin(math.pi*(i+1.5)/14); drop=.3+.02*i
        aend=-86 if i<7 else -55 if i<10 else 5; pts=[]
        for k in range(22):
            t=k/21; a=math.radians(lerp(78,aend,t)); pts.append((s*rx*math.cos(a),.02+.28*math.sin(a)+.02*(1-t),z0-drop*t**1.4))
        T(tube(B,pts[::2]+[pts[-1]],.03 if i>0 else .036,v=8,taper=.8),"RibCage")
        if 7<=i<10:
            e=Vector(pts[-1]); T(tube(B,[tuple(e),tuple(e+Vector((-s*.06,-.04,.12))),(s*.05,-.3,4.2)],.022,v=6),"RibCage")
T(lathe(B,[(0,4.18),(.035,4.19),(.045,4.4),(.05,4.7),(.08,4.78),(.08,4.86),(0,4.88)],loc=(0,-.305,0),sy=.35,v=16),"RibCage")
for s in(-1,1):
    T(tube(B,[(s*.06,-.3,4.86),(s*.25,-.27,4.93),(s*.45,-.12,4.93),(s*.62,.04,4.93)],.032,v=8),"RibCage")
    v3=[(s*.17,.33,4.86),(s*.56,.27,4.9),(s*.25,.37,4.18)]
    T(quad_mesh(B,[(x,y,z) for x,y,z in v3]+[(x,y+.04,z) for x,y,z in v3],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)],two_sided=False,name="sc"),"RibCage")
    T(tube(B,[(s*.2,.4,4.78),(s*.4,.38,4.8),(s*.58,.24,4.87)],.025,v=6),"RibCage")
pv=[]
for s in(-1,1):
    w=raw_sphere(1,(s*.24,.06,3.2),(.2,.15,.2),seg=32,ring=16)
    boolop(w,raw_sphere(1,(s*.2,-.03,3.24),(.19,.15,.2),seg=32,ring=16)); boolop(w,raw_box((.8,.8,.5),(s*.24,.06,2.88)))
    pv.append(w); pv.append(raw_sphere(1,(s*.27,-.02,2.99),(.1,.1,.1),seg=16,ring=8))
    pv.append(tube(B,[(s*.25,-.06,2.95),(s*.15,-.15,2.88),(s*.03,-.17,2.86)],.035,v=8))
    pv.append(tube(B,[(s*.26,.03,2.92),(s*.22,.05,2.78),(s*.14,-.02,2.77),(s*.06,-.13,2.8),(s*.03,-.17,2.84)],.035,v=8))
    pv.append(tube(B,[(s*.27,-.02,3.03),(s*.24,.06,3.12)],.06,v=10))
pv.append(lathe(B,[(0,2.98),(.05,3.0),(.09,3.15),(.11,3.3),(.1,3.34),(0,3.36)],loc=(0,.16,0),sy=.5,v=14))
T(_fin(sculpt(pv,.012,4),B),"Pelvis")
for s,sn in((-1,"R"),(1,"L")):
    U="UpperArm_"+sn; F="Forearm_"+sn; H="Hand_"+sn
    T(ell(B,.09,(s*.655,.07,4.83),seg_=16),U); T(bone(B,(s*.67,.06,4.84),(s*.74,.05,3.86),.042,.06,.08),U)
    for dx in(-.045,.045): T(ell(B,.052,(s*.74+dx,.05,3.84),seg_=12),U)
    T(bone(B,(s*.705,.08,3.86),(s*.73,.06,2.98),.026,.05,.03),F); T(bone(B,(s*.785,.03,3.79),(s*.785,.0,2.98),.026,.04,.05),F)
    for i in range(8): T(ell(B,.028,(s*(.72+(i%4)*.025),.01,2.935-(i//4)*.05),(1,1.1,1),seg_=8),H)
    fy=[-.055,-.02,.015,.05]; Ls=[.12,.13,.12,.1]
    for k,y in enumerate(fy):
        q=Vector((s*.765,y*1.25,2.62)); T(bone(B,(s*.75,y,2.88),tuple(q),.012,.018,.02,v=8),H); c=.12
        for j,ln in enumerate((Ls[k],Ls[k]*.66,Ls[k]*.5)):
            n=q+Vector((-s*math.sin(c),0,-math.cos(c)))*ln; T(bone(B,tuple(q),tuple(n),.01,.015 if j==0 else .012,.012,v=8),H); q=n; c+=.25
    q=Vector((s*.75,-.12,2.72)); T(bone(B,(s*.74,-.06,2.88),tuple(q),.013,.02,.02,v=8),H)
    for ln in(.09,.07):
        n=q+Vector((-s*.03,-.03,-ln)); T(bone(B,tuple(q),tuple(n),.011,.016,.012,v=8),H); q=n
for s,sn in((-1,"R"),(1,"L")):
    Th="Thigh_"+sn; Sh="Shin_"+sn; Fo="Foot_"+sn
    T(ell(B,.085,(s*.27,-.02,2.97),seg_=16),Th); T(bone(B,(s*.29,-.02,2.97),(s*.44,0,2.88),.045,.05,.05),Th)
    T(ell(B,.075,(s*.46,.03,2.93),(1,1,1.2),seg_=12),Th); T(bone(B,(s*.44,0,2.92),(s*.25,0,1.75),.052,.07,.09),Th)
    for dx in(-.055,.055): T(ell(B,.07,(s*.25+dx,.02,1.72),seg_=14),Th)
    T(ell(B,.06,(s*.25,-.085,1.75),(1,.5,1.2),seg_=12),Th)
    T(lathe(B,[(0,1.6),(.06,1.6),(.11,1.62),(.11,1.65),(0,1.651)],loc=(s*.25,.02,0),v=16),Sh)
    T(bone(B,(s*.25,.02,1.6),(s*.25,0,.3),.045,.08,.06),Sh); T(bone(B,(s*.35,.04,1.6),(s*.35,.03,.26),.022,.035,.045,v=8),Sh)
    T(ell(B,.075,(s*.25,0,.22),(1,1.3,.8),seg_=12),Fo); T(ell(B,.07,(s*.25,.1,.12),(1,1.7,1.1),seg_=12),Fo); T(ell(B,.07,(s*.25,-.11,.15),(1.3,.9,.9),seg_=12),Fo)
    for k in range(5):
        x=s*(.18+k*.035); q=Vector((x+s*(k-2)*.01,-.42+k*.02,.05)); T(bone(B,(x,-.15,.14),tuple(q),.013,.022,.022,v=8),Fo)
        for ln in((.08,.05) if k else (.1,.07)):
            n=q+Vector((0,-ln,-.012)); T(bone(B,tuple(q),tuple(n),.011,.016,.013,v=8),Fo); q=n
parts=finish2(subsurf=("Spine","UpperArm","Forearm","Thigh","Shin"))
tex=bake_asset(2048)
R=export2(); R["tex"]=tex; view()
