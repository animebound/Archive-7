import bpy,math
from mathutils import Euler
def show(cn,rx=72,rz=-28,dist=None):
    for cc in bpy.context.scene.collection.children: cc.hide_viewport=(cc.name!=cn)
    c=bpy.data.collections[cn]; bpy.ops.object.select_all(action='DESELECT')
    for o in c.objects: o.hide_set(False); o.select_set(True)
    for win in bpy.context.window_manager.windows:
        for area in win.screen.areas:
            if area.type=='VIEW_3D':
                sp=area.spaces[0]; sp.shading.type='MATERIAL'; sp.overlay.show_overlays=False
                sp.region_3d.view_rotation=Euler((math.radians(rx),0,math.radians(rz))).to_quaternion()
                reg=[r for r in area.regions if r.type=='WINDOW'][0]
                with bpy.context.temp_override(window=win,area=area,region=reg): bpy.ops.view3d.view_selected()
                if dist: sp.region_3d.view_distance*=dist
    bpy.ops.object.select_all(action='DESELECT')
