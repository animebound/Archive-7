random.seed(4)
SURF["Crystal"]=((.3,.1,.5),(.7,.4,1),(.1,.3),0,4,0,.2,.1,0)
begin2(7,"Cannon_University")
barrel("Copper","Brass",(.65,.4,1))
for z0,z1 in((-1.8,-1.6),(1.1,1.3),(3.1,3.3)): band("BlackIron","Rings",z0,z1,.09)
for z in(-1.7,1.2,3.2):
    for i in range(12):
        a=2*math.pi*i/12; r=rr(z)+.09; T(sphere("Brass",.04,tuple(W((math.cos(a)*r,math.sin(a)*r,z))),seg=6),"Rivets")
for s in(-1,1):
    p=[tuple(W((s*(rr(z)+.25),-.15,z))) for z in np.linspace(-2.1,3.0,10)]
    T(tube("Brass",p,.09,v=8),"Pipes")
    for z in(-2.1,3.0): T(seg("BlackIron",tuple(W((s*(rr(z)-.02),-.1,z))),tuple(W((s*(rr(z)+.25),-.15,z))),.07,v=8),"Pipes")
    T(gear("Brass",.55,14,.16,tuple(W((s*(rr(-.5)+.08),0,-.5))),rot=(0,90,0),hole=.12),"Gears")
    T(gear("Copper",.35,10,.14,tuple(W((s*(rr(.4)+.08),.0,.4+.0))),rot=(0,90,0),hole=.08),"Gears")
# pressure gauge on top
g=W((0,-(rr(-1.4)+.35),-1.4))
T(seg("Brass",tuple(W((0,-rr(-1.4),-1.4))),tuple(g),.08,v=8),"Gauge")
T(lathe("Brass",[(0,-.08),(.32,-.08),(.34,.0),(.32,.08),(0,.08)],loc=tuple(g),rot=(90,0,0),v=24),"Gauge")
T(lathe("Paper",[(0,.081),(.27,.081),(.27,.09),(0,.09)],loc=tuple(g),rot=(90,0,0),v=24),"Gauge")
# crystal reactor on breech
c=W((0,-(rr(-2.0)+.45),-2.0))
T(cyl("BlackIron",.4,.18,tuple(c),v=8),"Reactor")
for i in range(6):
    a=2*math.pi*i/6; T(seg("Brass",(c.x+math.cos(a)*.36,c.y+math.sin(a)*.36,c.z+.09),(c.x+math.cos(a)*.3,c.y+math.sin(a)*.3,c.z+.9),.04,v=6),"Reactor")
T(sphere("Crystal",.28,(c.x,c.y,c.z+.5),(1,1,1.6),seg=6,emit=(.65,.4,1)),"Crystal_Glow")
carriage("BlackIron","Brass")
for s in(-1,1):
    T(gear("Brass",.8,16,.14,(s*1.2,1.2,1.15),rot=(0,90,0),hole=.2),"Gears")
    wheel(s*1.75,"Copper","Brass","BlackIron","Brass",s=s)
    for i in range(24):
        a=2*math.pi*i/24; T(box("BlackIron",(.3,.14,.14),(s*1.75,-.6+math.cos(a)*1.58,1.55+math.sin(a)*1.58),rot=(math.degrees(a),0,0),bevel=.01),"Wheels")
R=done()
