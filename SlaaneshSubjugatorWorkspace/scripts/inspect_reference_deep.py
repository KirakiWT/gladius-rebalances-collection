import bpy, json
arm = next(o for o in bpy.data.objects if o.type=='ARMATURE')
print('ARM', arm.name, 'loc', tuple(arm.location), 'rot', tuple(arm.rotation_euler), 'scale', tuple(arm.scale))
for b in arm.data.bones:
    print('BONE', b.name, 'parent', b.parent.name if b.parent else '-', 'head', tuple(round(v,3) for v in b.head_local), 'tail', tuple(round(v,3) for v in b.tail_local), 'deform', b.use_deform)
for o in bpy.data.objects:
    if o.type=='MESH':
        print('MESH', o.name, 'verts', len(o.data.vertices), 'tris', sum(len(p.vertices)-2 for p in o.data.polygons), 'vgs', [g.name for g in o.vertex_groups], 'dims', tuple(round(v,2) for v in o.dimensions), 'hide', o.hide_get(), o.hide_render)
print('ACTIONS', len(bpy.data.actions))
for a in bpy.data.actions:
    print('ACTION', a.name, 'frame_range', tuple(round(v,1) for v in a.frame_range), 'fcurves', len(a.fcurves) if hasattr(a,'fcurves') else 'n/a')
for img in bpy.data.images:
    print('IMG', img.name, img.filepath, 'exists', __import__('os').path.exists(bpy.path.abspath(img.filepath)) if img.filepath else False, tuple(img.size))
