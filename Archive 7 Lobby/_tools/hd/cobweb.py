rng=np.random.default_rng(3)
N=2048; acc=np.zeros((N,N),np.float32)
def splat(x,y,w):
    x0=np.floor(x).astype(int);y0=np.floor(y).astype(int);fx=x-x0;fy=y-y0
    for dx,dy,ww in((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)):
        xi=np.clip(x0+dx,0,N-1);yi=np.clip(y0+dy,0,N-1); np.add.at(acc,(yi,xi),ww*w)
def line(p,q,w=1.0,sag=0.0,thick=1):
    p=np.array(p,float);q=np.array(q,float);L=np.linalg.norm(q-p);n=max(2,int(L*1.6))
    t=np.linspace(0,1,n); pts=p+(q-p)*t[:,None]
    d=(q-p)/max(L,1e-6); nr=np.array([-d[1],d[0]]); pts+=nr*(sag*4*t*(1-t))[:,None]
    for k in range(thick):
        o=(k-(thick-1)/2)*.7; splat(pts[:,0]+nr[0]*o,pts[:,1]+nr[1]*o,w)
def web(cx,cy,R,a0,a1,nrad,torn=0.0,box=None):
    full=abs(a1-a0)>6
    ang=np.linspace(a0,a1,nrad,endpoint=not full)+rng.normal(0,.04,nrad)
    rad=R*(.85+.15*rng.random(nrad))
    hub=np.array([cx,cy])
    ends=[hub+r*np.array([math.cos(a),math.sin(a)]) for a,r in zip(ang,rad)]
    dead=set()
    if torn:
        s=rng.integers(0,nrad); dead={(s+k)%nrad for k in range(int(nrad*torn))}
    for i,e in enumerate(ends):
        if i in dead: 
            line(hub,hub+(e-hub)*rng.uniform(.2,.5),1.0,thick=2)
            q=hub+(e-hub)*rng.uniform(.25,.5); line(q,q+np.array([rng.normal(0,15),-rng.uniform(60,220)]),.7,sag=rng.normal(0,8))
            continue
        line(hub,e,1.25,thick=2)
    # spiral
    turns=int(R/42); seg=nrad if not full else nrad
    m=len(ends)
    for k in range(turns*m):
        i=k%m; j=(i+1)%m
        if not full and j==0: continue
        f0=.1+.88*k/(turns*m)+rng.normal(0,.008); f1=.1+.88*(k+1)/(turns*m)+rng.normal(0,.008)
        if i in dead or j in dead: continue
        if rng.random()<.07: continue
        p=hub+(ends[i]-hub)*f0; q=hub+(ends[j]-hub)*f1
        line(p,q,.8,sag=-np.linalg.norm(q-p)*rng.uniform(.06,.16))
    # hub mesh
    for k in range(40):
        a=rng.uniform(0,2*math.pi); b=a+rng.normal(0,.8); r1=rng.uniform(0,R*.07); r2=rng.uniform(0,R*.09)
        line(hub+r1*np.array([math.cos(a),math.sin(a)]),hub+r2*np.array([math.cos(b),math.sin(b)]),.5)
    # stray
    for k in range(8):
        i=rng.integers(0,m); f=rng.uniform(.3,1); p=hub+(ends[i]-hub)*f
        line(p,p+np.array([rng.normal(0,25),-rng.uniform(30,140)]),.5,sag=rng.normal(0,6))
H=N//2; pad=40
web(H/2,H/2,H/2-pad,0,2*math.pi,22)                                       # Q0 round
web(H+pad,pad,H-2*pad,0.03,math.pi/2-.03,9)                               # Q1 corner (hub at corner)
for e in[(H+pad,pad+(H-2*pad)),(H+pad+(H-2*pad),pad)]: pass
web(H/2,H+H/2,H/2-pad,0,2*math.pi,20,torn=.3)                             # Q2 torn
# Q3 draped: messy sagging threads
tops=[(H+pad+k*(H-2*pad)/12+rng.normal(0,15),N-pad) for k in range(13)]
for k in range(70):
    p=np.array(tops[rng.integers(0,13)],float); q=p+np.array([rng.normal(0,260),-rng.uniform(250,H-2*pad)])
    q[0]=np.clip(q[0],H+pad,N-pad); q[1]=max(q[1],H+pad)
    line(p,q,.8,sag=rng.normal(0,60))
for k in range(40):
    y=rng.uniform(H+pad+100,N-pad-60); x0=rng.uniform(H+pad,N-pad-200); x1=x0+rng.uniform(120,500)
    line((x0,y),(min(x1,N-pad),y+rng.normal(0,40)),.6,sag=-rng.uniform(20,80))
for k in range(25):
    x=rng.uniform(H+pad,N-pad); y=rng.uniform(H+pad+200,N-pad); line((x,y),(x+rng.normal(0,8),y-rng.uniform(80,260)),.5)
f=np.fft.fftfreq(N); k2=f[None,:]**2+f[:,None]**2; g=np.exp(-2*np.pi**2*1.1**2*k2)
a=np.real(np.fft.ifft2(np.fft.fft2(acc)*g)); a=np.clip(a*2.0,0,1)**.75
rgba=np.zeros((N,N,4),np.float32); rgba[...,0]=.88;rgba[...,1]=.87;rgba[...,2]=.83;rgba[...,3]=a
fol=chdir(6,"Textures"); path=os.path.join(fol,"Cobwebs_Color.png")
save_rgba(rgba,path)   # numpy row0 = image bottom in blender; uv v=row/N
begin2(6,"Cobwebs")
m=bpy.data.materials.get("M_Cobwebs")
if m: bpy.data.materials.remove(m)
m=bpy.data.materials.new("M_Cobwebs"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]
im=bpy.data.images.load(path,check_existing=False); t=nt.nodes.new("ShaderNodeTexImage"); t.image=im
nt.links.new(t.outputs[0],b.inputs["Base Color"]); nt.links.new(t.outputs[1],b.inputs["Alpha"]); b.inputs["Roughness"].default_value=1
try: m.surface_render_method='DITHERED'
except Exception: pass
def sheet(name,verts,uvs,faces):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces+[tuple(reversed(f)) for f in faces]); me.update()
    uv=me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for li,vi in zip(poly.loop_indices,poly.vertices): uv.data[li].uv=uvs[vi]
    o=bpy.data.objects.new(name,me); CUR["coll"].objects.link(o); o.data.materials.append(m)
    for p in me.polygons: p.use_smooth=True
    return o
def grid(name,fn,u0,v0,u1,v1,nu=14,nv=14):
    vs=[];us=[];fs=[]
    for j in range(nv+1):
        for i in range(nu+1):
            s=i/nu;t=j/nv; vs.append(fn(s,t)); us.append((lerp(u0,u1,s),lerp(v0,v1,t)))
    for j in range(nv):
        for i in range(nu):
            a=j*(nu+1)+i; fs.append((a,a+1,a+nu+2,a+nu+1))
    return sheet(name,vs,us,fs)
S=6.0
# Round: hanging vertical web, slight billow
o=grid("Cobwebs__Round",lambda s,t:((s-.5)*S,-.35*math.sin(math.pi*s)*math.sin(math.pi*t),(t-.5)*S+S/2),0,0,.5,.5); o.location=(-14,0,0)
# Corner: hub in corner where two walls (x=0,y=0 planes) meet ceiling; sheet spans diagonally and sags
o=grid("Cobwebs__Corner",lambda s,t:(s*S*(1-.0),t*S,-(.6*S)*(s*t)**.8*0 - .9*math.sin(math.pi*min(1,(s+t)/1.4))*(s*t)**.5),.5,0,1,.5)
o.rotation_euler=(0,0,math.radians(-135)); o.location=(-3,0,7)
# Torn
o=grid("Cobwebs__Torn",lambda s,t:((s-.5)*S,-.25*math.sin(math.pi*s)*math.sin(math.pi*t),(t-.5)*S+S/2),0,.5,.5,1); o.location=(6,0,0)
# Draped: hangs between two points, catenary
o=grid("Cobwebs__Draped",lambda s,t:((s-.5)*S*1.6,-.8*math.sin(math.pi*s)*t,S*.8-(1-t)*S*.6-1.2*math.sin(math.pi*s)*(1-t)),.5,.5,1,1); o.location=(16,0,0)
R={"fbx":None}
for o in CUR["coll"].objects:
    bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.transform_apply(location=False,rotation=True,scale=True)
R=export2(); R["tex"]=["Cobwebs_Color.png"]; view()
