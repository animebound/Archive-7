K=r"C:\Users\Kevin\Desktop\Archive 7\Archive 7 Lobby\_tools"
for f in("a7kit","a7kit2","a7kit3","a7bake"): exec(open(K+"\\"+f+".py").read())
if bpy.context.object and bpy.context.object.mode!='OBJECT': bpy.ops.object.mode_set(mode='OBJECT')
for o in bpy.data.objects: o.hide_set(False) if o.name in bpy.context.view_layer.objects else None
for m in [m for m in bpy.data.materials if m.name.startswith("PROC_") and m.users==0]: bpy.data.materials.remove(m)
for m in [m for m in bpy.data.materials if m.name.startswith("PROC_")]: m.name="OLD_"+m.name
