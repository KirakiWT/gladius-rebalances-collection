import bpy, math, os
from mathutils import Vector
scene=bpy.context.scene
# Hide lights/cameras irrelevant
meshes=[o for o in scene.objects if o.type=='MESH' and not o.hide_render]
mn=Vector((1e9,)*3); mx=Vector((-1e9,)*3)
for o in meshes:
    for c in o.bound_box:
        w=o.matrix_world@Vector(c)
        mn=Vector((min(mn[i],w[i]) for i in range(3))); mx=Vector((max(mx[i],w[i]) for i in range(3)))
ctr=(mn+mx)/2; size=mx-mn
print('BOUNDS', tuple(round(v,2) for v in mn), tuple(round(v,2) for v in mx), 'center', tuple(round(v,2) for v in ctr), 'size', tuple(round(v,2) for v in size))
cam_data=bpy.data.cameras.new('RefCam'); cam=bpy.data.objects.new('RefCam',cam_data); scene.collection.objects.link(cam); scene.camera=cam
cam_data.lens=55
scene.render.engine='BLENDER_WORKBENCH'
scene.display.shading.light='STUDIO'; scene.display.shading.color_type='MATERIAL'; scene.display.shading.show_cavity=True; scene.display.shading.show_shadows=True; scene.display.shading.show_object_outline=False
scene.render.resolution_x=800; scene.render.resolution_y=800; scene.render.resolution_percentage=100; scene.render.film_transparent=False; scene.render.image_settings.file_format='PNG'
scene.world.color=(0.08,0.08,0.09)
def look_at(obj, target):
    d=(target-obj.location); obj.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
views={'front_34':(ctr+Vector((15,10,7))),'side':(ctr+Vector((0,18,3))),'top':(ctr+Vector((0,0.01,20))),'back_34':(ctr+Vector((-15,10,7)))}
for name,pos in views.items():
    cam.location=pos; look_at(cam,ctr)
    scene.render.filepath=os.path.join(r'C:\Users\Tinacia\Documents\Proxy Studios\Gladius\ModsProjection\gladius-rebalances-collection\SlaaneshSubjugatorWorkspace\reference', f'ref_{name}.png')
    bpy.ops.render.render(write_still=True)
# Action bone animation report
import json
for act in bpy.data.actions:
    bones=set()
    try:
        for slot in act.slots:
            cb=act.layers[0].strips[0].channelbag(slot)
            if cb:
                for fc in cb.fcurves:
                    dp=fc.data_path
                    if dp.startswith('pose.bones['):
                        bones.add(dp.split('"')[1])
    except Exception as e:
        pass
    print('ACTBONES', act.name, sorted(bones)[:30])
