random.seed(1)
begin2(7,"Cannon_Manor")
barrel("BlackIron","Gold",(1,.3,.25))
# gold filigree scrolls on top of barrel
for z0 in(-1.9,.6,1.8):
    for s in(-1,1):
        pts=[]
        for k in range(22):
            t=k/21; a=s*(.3+t*2.4); r=.12*(1-t*.7)
            zz=z0+t*.55; rad=rr(zz)+.03
            ang=math.radians(90)+s*(.25+ r*math.sin(a)*1.0)+ s*.15*t
            pts.append(tuple(W((math.cos(ang)*rad*0+ s*(.05+t*.35)+ r*math.cos(a)*.0, 0, zz))+Vector((0,0,0))))
        pts=[tuple(W((s*(.06+.3*t*(1-.4*t)), -(rr(z0+.6*t)+.03)*math.cos(s*(.06+.3*t)/max(rr(z0+.6*t),.1)) , z0+.6*t))) for t in np.linspace(0,1,14)]
        T(tube("Gold",pts,.035,v=6),"Ornament")
        c=Vector(pts[-1]); T(sphere("Gold",.07,tuple(c),seg=10),"Ornament")
T(bl("Gold",[(0,-3.05),(.14,-3.0),(.2,-2.85),(.14,-2.75)],"Ornament",20),"Ornament")
carriage("Wood","Gold")
for s in(-1,1):
    T(lathe("Gold",[(0,0),(.4,0),(.42,.05),(.3,.1),(0,.11)],loc=(s*1.13,.6,1.3),rot=(0,s*90,0),v=24),"Ornament")
    wheel(s*1.75,"Wood","Wood","BlackIron","Gold",s=s)
R=done()
