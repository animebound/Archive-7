begin2(6,"WallTorch"); I="BlackIron"
def T(o,n): tag(o,n); return o
TILT=Matrix.Rotation(math.radians(-16),4,'X'); PIV=Vector((0,0,1.7)); OFF=Vector((0,-.62,0))
def tp(v): return tuple((TILT@(Vector(v)-PIV))+PIV+OFF)
def place(o):
    o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4)
    o.data.transform(Matrix.Translation(-PIV)); o.data.transform(TILT); o.data.transform(Matrix.Translation(PIV+OFF)); return o
torch=[]
# twisted square handle
prof=[]
zs=np.linspace(.35,3.0,60)
for z in zs: prof.append((.075+.035*(z-.35)/2.65,z))
h=lathe(I,[(0,.34)]+prof+[(0,3.01)],v=4,cap=False)
for v in h.data.vertices:
    a=v.co.z*2.4; c,s=math.cos(a),math.sin(a); x,y=v.co.x,v.co.y; v.co.x=x*c-y*s; v.co.y=x*s+y*c
T(h,"Handle"); torch.append(h)
torch.append(T(lathe(I,[(0,.0),(.03,.06),(.06,.2),(.09,.34),(.0,.36)],v=8),"Handle"))
for z in(1.0,2.2,2.95): torch.append(T(lathe(I,[(.0,z-.06),(.13,z-.05),(.15,z),(.13,z+.05),(0,z+.06)],v=16),"Handle"))
# cage
torch.append(T(lathe(I,[(0,2.98),(.2,2.98),(.27,3.05),(.27,3.12),(0,3.12)],v=24),"Cage"))
bpy.ops.mesh.primitive_torus_add(major_radius=.3,minor_radius=.035,location=(0,0,4.0),major_segments=32,minor_segments=8); torch.append(T(_fin(bpy.context.active_object,I),"Cage"))
for i in range(8):
    a=2*math.pi*i/8; ca,sa=math.cos(a),math.sin(a)
    pts=[(ca*r,sa*r,z) for r,z in((.25,3.1),(.31,3.35),(.34,3.6),(.31,3.85),(.3,4.0))]
    torch.append(T(tube(I,pts,.03,v=6),"Cage"))
    torch.append(T(lathe(I,[(0,0),(.045,.0),(.03,.25),(.0,.42)],loc=(ca*.3,sa*.3,4.03),v=6,rot=(0,0,0)),"Cage"))
    b=Vector((ca*.3,sa*.3,4.0)); 
for i in range(4):
    a=2*math.pi*(i+.5)/4
    torch.append(T(tube(I,[(math.cos(a)*.3,math.sin(a)*.3,4.0),(math.cos(a)*.2,math.sin(a)*.2,4.25),(math.cos(a)*.12,math.sin(a)*.12,4.55)],.025,v=6,taper=.3),"Cage"))
torch.append(T(lathe("Amber",[(0,3.12),(.24,3.12),(.29,3.4),(.29,3.7),(.26,3.95),(0,3.97)],v=24,emit=(1.0,.42,.08)),"Light_Glow"))
for o in torch: place(o)
# wall plate (gothic diamond) + bracket
pl=[]
shape=[(0,2.75),(.3,2.45),(.36,1.9),(.26,1.3),(.36,.9),(0,.55),(-.36,.9),(-.26,1.3),(-.36,1.9),(-.3,2.45)]
vs=[(x,0,z) for x,z in shape]+[(x,.12,z) for x,z in shape]; n=len(shape)
fs=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
p=quad_mesh(I,vs,fs,two_sided=False,name="pl"); 
bm=bmesh.new(); bm.from_mesh(p.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(p.data); bm.free()
md=p.modifiers.new("b","BEVEL"); md.width=.025; md.segments=3
T(p,"Plate")
for z in(.85,2.5): T(lathe(I,[(0,0),(.06,0),(.05,.04),(0,.07)],loc=(0,0,z),rot=(90,0,0),v=10),"Plate")
c=Vector(tp((0,0,1.7)))
bpy.ops.mesh.primitive_torus_add(major_radius=.17,minor_radius=.045,location=tuple(c),rotation=(math.radians(-16),0,0),major_segments=24,minor_segments=8); T(_fin(bpy.context.active_object,I),"Bracket")
T(tube(I,[(0,0,1.7),(0,(c.y+.17)/2,1.72),(0,c.y+.15,c.z)],.06,v=8),"Bracket")
T(tube(I,[(0,0,1.15),(0,-.25,1.3),(0,c.y+.12,c.z-.12)],.04,v=8),"Bracket")
T(lathe(I,[(0,0),(.04,.02),(.02,.18),(0,.3)],loc=(0,0,1.15),rot=(90,0,0),v=6),"Bracket") if False else None
parts=finish2(subsurf=("Handle",))
tex=bake_asset(1024)
R=export2(); R["tex"]=tex; view()
