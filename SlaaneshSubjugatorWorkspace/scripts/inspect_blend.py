import bpy, json, sys
out = {"file": bpy.data.filepath, "objects": [], "actions": [a.name for a in bpy.data.actions], "images": [(i.name, i.filepath, tuple(i.size)) for i in bpy.data.images]}
for o in bpy.data.objects:
    d = {"name": o.name, "type": o.type, "loc": tuple(round(v,3) for v in o.location), "scale": tuple(round(v,3) for v in o.scale), "dims": tuple(round(v,3) for v in o.dimensions), "parent": o.parent.name if o.parent else None, "mods": [(m.name,m.type) for m in o.modifiers]}
    if o.type == 'MESH':
        d.update({"verts": len(o.data.vertices), "polys": len(o.data.polygons), "mats": [s.material.name if s.material else None for s in o.material_slots], "uv": [u.name for u in o.data.uv_layers], "vgs": len(o.vertex_groups)})
    if o.type == 'ARMATURE':
        d.update({"bones": [b.name for b in o.data.bones]})
    out["objects"].append(d)
print("INSPECT_JSON=" + json.dumps(out, ensure_ascii=False))
