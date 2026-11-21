begin2(7,"LaunchButton"); Bk="BlackIron"; Wh="PaintWhite"
def T(o,n): tag(o,n); return o
R8=1.6
T(lathe(Wh,[(0,0),(R8+.35,0),(R8+.35,.35),(R8+.15,.5),(0,.5)],v=8,rot=(0,0,22.5)),"Trim")
T(lathe(Bk,[(R8,.5),(R8,3.3),(0,3.3)],v=8,rot=(0,0,22.5)),"Body")
T(lathe(Wh,[(0,3.3),(R8+.15,3.3),(R8+.35,3.45),(R8+.35,3.8),(0,3.8)],v=8,rot=(0,0,22.5)),"Trim")
ap=R8*math.cos(math.pi/8)
for i in range(8):
    a=2*math.pi*i/8; ca,sa=math.cos(a),math.sin(a)
    for k,dx in enumerate((-.35,0,.35)):
        h=1.9 if k==1 else 1.5
        px,py=ca*ap-sa*dx,sa*ap+ca*dx
        T(box("Hazard",(.06,.18,h),(px+ca*.03,py+sa*.03,1.9),rot=(0,0,math.degrees(a)),emit=(1,.42,.1),bevel=0),"Slots_Glow")
    T(cyl(Bk,.18,.12,(ca*(ap+.06)-sa*0,sa*(ap+.06),.9),rot=(0,90,math.degrees(a)),r2=.0,v=3) if False else box(Wh,(.06,.5,.18),(ca*(ap+.03),sa*(ap+.03),3.0),rot=(0,0,math.degrees(a)),bevel=0),"Trim")
T(lathe("Steel",[(0,3.8),(1.1,3.8),(1.1,4.1),(.95,4.15),(0,4.15)],v=32),"Housing")
T(lathe("Button",[(0,4.15),(.75,4.15),(.75,4.45),(.65,4.6),(0,4.65)],v=32,emit=(1,.08,.05)),"Button_Glow")
T(lathe("Glass",[(1.05,4.15),(1.05,4.6),(.9,5.0),(.5,5.25),(0,5.3)],v=32,alpha=.3,cap=False),"Dome_Glass")
bpy.ops.mesh.primitive_torus_add(major_radius=1.08,minor_radius=.05,location=(0,0,4.17),major_segments=32,minor_segments=6); T(_fin(bpy.context.active_object,"Steel"),"Housing")
# force field: geodesic lattice dome + shell
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=2.6,location=(0,0,3.8)); f=bpy.context.active_object
import bmesh as _bm
bm=_bm.new(); bm.from_mesh(f.data); _bm.ops.delete(bm,geom=[v for v in bm.verts if v.co.z< -0.05],context='VERTS'); bm.to_mesh(f.data); bm.free()
w=f.modifiers.new("w","WIREFRAME"); w.thickness=.045
T(_fin(f,"FieldCyan",(.3,.85,1)),"FieldGrid_Glow")
T(lathe("FieldGlass",[(2.58,3.8)]+[(2.58*math.cos(t),3.8+2.58*math.sin(t)) for t in np.linspace(.05,math.pi/2,16)],v=48,alpha=.15,cap=False),"Field_Glass")
bpy.ops.mesh.primitive_torus_add(major_radius=2.62,minor_radius=.09,location=(0,0,3.82),major_segments=48,minor_segments=8); T(_fin(bpy.context.active_object,"Steel"),"Housing")
for i in range(8):
    a=2*math.pi*i/8+math.pi/8; T(seg("Steel",(math.cos(a)*1.7,math.sin(a)*1.7,3.8),(math.cos(a)*2.6,math.sin(a)*2.6,3.8),.06,v=8),"Housing")
parts=finish2(); tex=bake_asset(1024); R=export2(); R["tex"]=tex; view()
