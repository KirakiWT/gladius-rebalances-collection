"""Stage, light, cameras and preview renders for the Subjugator blend.
Usage: blender --background SlaaneshSubjugator.blend --python sl_stage_render.py -- [--views hero,top,...] [--res 1024] [--samples 48] [--save] [--engine EEVEE|CYCLES]
"""
import bpy
import math
import os
import sys
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)
RENDERS = os.path.join(WORKSPACE, "renders")
os.makedirs(RENDERS, exist_ok=True)

argv = sys.argv
argv = argv[argv.index("--") + 1:] if "--" in argv else []
opts = {"views": "hero,top,front,side,back", "res": "1024", "samples": "48", "save": "0", "engine": "EEVEE", "out": "", "prefix": ""}
i = 0
while i < len(argv):
    a = argv[i].lstrip("-")
    if a in opts and i + 1 < len(argv):
        opts[a] = argv[i + 1]
        i += 2
    elif a == "save":
        opts["save"] = "1"
        i += 1
    else:
        i += 1

scene = bpy.context.scene
res = int(opts["res"])
samples = int(opts["samples"])

# ---- collections
stage = bpy.data.collections.get("Stage")
if stage is None:
    stage = bpy.data.collections.new("Stage")
    scene.collection.children.link(stage)

def link_stage(obj):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    stage.objects.link(obj)

def ensure_mat(name, base, metallic=0.0, rough=0.6):
    m = bpy.data.materials.get(name)
    if m is None:
        m = bpy.data.materials.new(name)
        m.use_nodes = True
        b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
        b.inputs['Base Color'].default_value = base
        b.inputs['Metallic'].default_value = metallic
        b.inputs['Roughness'].default_value = rough
    return m

# ground plane handled by the seamless cyclorama below
ground = bpy.data.objects.get("Stage_Ground")
if ground is not None:
    bpy.data.objects.remove(ground, do_unlink=True)

# circular display dais with pink energy groove
dais = bpy.data.objects.get("Stage_Dais")
if dais is None:
    ringspec = [(0.0, 0.08), (5.1, 0.08), (5.25, 0.14), (5.42, 0.14), (5.56, 0.06), (5.62, 0.0), (0.0, 0.0)]
    segs = 96
    verts, faces = [], []
    # top disc fan rings
    prof = [(0.0, 0.0), (5.02, 0.0), (5.14, 0.06), (5.36, 0.06), (5.50, -0.05), (5.56, -0.14)]
    for r, z in prof:
        for s in range(segs):
            ang = 2 * math.pi * s / segs
            verts.append((r * math.cos(ang), r * math.sin(ang), z))
    for k in range(len(prof) - 1):
        for s in range(segs):
            s2 = (s + 1) % segs
            faces.append([k * segs + s, k * segs + s2, (k + 1) * segs + s2, (k + 1) * segs + s])
    mesh = bpy.data.meshes.new("Stage_DaisMesh")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    dais = bpy.data.objects.new("Stage_Dais", mesh)
    stage.objects.link(dais)
    dm = ensure_mat("M_Stage_Dais", (0.035, 0.033, 0.045, 1), 0.35, 0.42)
    dais.data.materials.append(dm)
# glowing pink groove ring
groove = bpy.data.objects.get("Stage_DaisGlow")
if groove is None:
    bpy.ops.mesh.primitive_torus_add(major_radius=5.08, minor_radius=0.035, major_segments=96, minor_segments=10, location=(0, 0, 0.007))
    groove = bpy.context.active_object
    groove.name = "Stage_DaisGlow"
    link_stage(groove)
    gm = ensure_mat("M_Stage_Glow", (0.04, 0.01, 0.03, 1), 0.0, 0.3)
    b = next(n for n in gm.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Emission Color'].default_value = (0.8, 0.06, 0.30, 1)
    b.inputs['Emission Strength'].default_value = 1.2
    groove.data.materials.clear()
    groove.data.materials.append(gm)


# seamless dark cyclorama: floor curving smoothly up into a 360-degree studio wall
if bpy.data.objects.get("Stage_Backdrop") is None:
    prof = [(0.02, 0.0), (5.5, 0.0), (10.0, 0.0), (17.0, 0.0), (22.0, 0.01), (26.0, 0.06),
            (29.0, 0.26), (32.0, 0.75), (35.0, 1.7), (38.0, 3.4), (41.0, 6.0), (43.5, 9.6),
            (45.5, 14.5), (47.0, 21.0), (48.2, 32.0), (49.0, 55.0)]
    segs = 96
    verts, faces = [], []
    for r, z in prof:
        for s in range(segs):
            ang = 2 * math.pi * s / segs
            verts.append((r * math.cos(ang), r * math.sin(ang), z))
    for k in range(len(prof) - 1):
        for s in range(segs):
            s2 = (s + 1) % segs
            faces.append([k * segs + s, k * segs + s2, (k + 1) * segs + s2, (k + 1) * segs + s])
    bm = bpy.data.meshes.new("Stage_BackdropMesh")
    bm.from_pydata(verts, [], faces)
    bm.update()
    for p in bm.polygons:
        p.use_smooth = True
    back = bpy.data.objects.new("Stage_Backdrop", bm)
    stage.objects.link(back)
    bmat = bpy.data.materials.new("M_Stage_Backdrop")
    bmat.use_nodes = True
    bnt = bmat.node_tree
    for n in list(bnt.nodes):
        bnt.nodes.remove(n)
    bo = bnt.nodes.new('ShaderNodeOutputMaterial')
    bp = bnt.nodes.new('ShaderNodeBsdfPrincipled')
    bp.inputs['Base Color'].default_value = (0.013, 0.015, 0.027, 1.0)
    bp.inputs['Roughness'].default_value = 0.46
    bp.inputs['Metallic'].default_value = 0.0
    bp.inputs['Specular IOR Level'].default_value = 0.38
    bp.inputs['Emission Color'].default_value = (0.0045, 0.0060, 0.0150, 1.0)
    bp.inputs['Emission Strength'].default_value = 0.75
    bnt.links.new(bp.outputs['BSDF'], bo.inputs['Surface'])
    back.data.materials.append(bmat)


def add_area(name, loc, target, energy, size, color):
    o = bpy.data.objects.get(name)
    if o is None:
        ld = bpy.data.lights.new(name + "Data", 'AREA')
        o = bpy.data.objects.new(name, ld)
        stage.objects.link(o)
    o.data.type = 'AREA'
    o.data.energy = energy
    o.data.shape = 'DISK'
    o.data.size = size
    o.data.color = color
    o.location = Vector(loc)
    d = Vector(target) - Vector(loc)
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return o

KEY = dict(loc=(9.5, 7.5, 12.0), target=(0.1, 0, 6.0), energy=1750, size=6.5, color=(1.0, 0.95, 0.90))
add_area("Light_Key", KEY['loc'], KEY['target'], KEY['energy'], KEY['size'], KEY['color'])
add_area("Light_Fill", (3.5, -9.5, 5.6), (0.0, 0.0, 5.8), 720, 8.0, (0.42, 0.60, 1.0))
add_area("Light_RimPink", (-7.5, 2.8, 11.0), (-0.2, 0, 6.6), 2000, 5.5, (1.0, 0.20, 0.58))
add_area("Light_RimBlue", (-4.0, -8.5, 8.2), (0.0, 0, 6.2), 1450, 5.5, (0.24, 0.50, 1.0))
add_area("Light_Top", (0.5, 0.5, 18.0), (0.0, 0, 6.0), 900, 10.0, (0.85, 0.92, 1.0))
add_area("Light_FrontEye", (13.5, 0.0, 6.6), (1.0, 0, 6.0), 380, 4.0, (0.90, 0.95, 1.0))

# world
if scene.world is None:
    scene.world = bpy.data.worlds.new("World_Subjugator")
w = scene.world
w.use_nodes = True
nt = w.node_tree
for n in list(nt.nodes):
    nt.nodes.remove(n)
out = nt.nodes.new('ShaderNodeOutputWorld')
bg = nt.nodes.new('ShaderNodeBackground')
bg.inputs['Color'].default_value = (0.040, 0.050, 0.085, 1.0)
bg.inputs['Strength'].default_value = 0.72
nt.links.new(bg.outputs['Background'], out.inputs['Surface'])

# cameras
def add_cam(name, loc, target, lens=52, ortho=None, up=None):
    o = bpy.data.objects.get(name)
    if o is None:
        cd = bpy.data.cameras.new(name + "Data")
        o = bpy.data.objects.new(name, cd)
        stage.objects.link(o)
    o.data.type = 'ORTHO' if ortho else 'PERSP'
    if ortho:
        o.data.ortho_scale = ortho
    else:
        o.data.lens = lens
    o.data.sensor_width = 36
    o.location = Vector(loc)
    d = Vector(target) - Vector(loc)
    if up is not None:
        # build rotation with explicit up vector
        z = (-d).normalized()
        x = Vector(up).cross(z)
        if x.length < 1e-5:
            x = Vector((1, 0, 0))
        x.normalize()
        y = z.cross(x).normalized()
        from mathutils import Matrix
        o.rotation_euler = Matrix((x, y, z)).transposed().to_euler()
    else:
        o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return o

add_cam("Camera_Hero", (16.8, 12.2, 9.6), (0.25, 0.0, 5.65), lens=52)
add_cam("Camera_Hero2", (16.8, -12.2, 9.6), (0.25, 0.0, 5.65), lens=52)
add_cam("Camera_Top", (0.30, 0.0, 26.0), (0.30, 0.0, 5.5), ortho=10.5, up=(0, 1, 0))
add_cam("Camera_Front", (25.0, 0.0, 6.5), (0.25, 0.0, 5.72), lens=60)
add_cam("Camera_Side", (0.30, 28.5, 6.4), (0.30, 0.0, 5.72), lens=58)
add_cam("Camera_Back34", (-16.5, -12.5, 11.5), (0.20, 0.0, 5.85), lens=52)
add_cam("Camera_CloseUp", (10.6, 5.2, 7.4), (0.85, 0.08, 6.15), lens=62)

# render settings
engine = opts["engine"].upper()
if engine == "CYCLES":
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 6
else:
    try:
        scene.render.engine = 'BLENDER_EEVEE'
    except Exception:
        scene.render.engine = 'BLENDER_EEVEE_NEXT'
    ee = scene.eevee
    for attr, val in [("taa_render_samples", samples), ("use_raytracing", True), ("use_shadows", True), ("use_gtao", True)]:
        if hasattr(ee, attr):
            try:
                setattr(ee, attr, val)
            except Exception:
                pass
scene.render.resolution_x = res
scene.render.resolution_y = res
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGBA'
scene.render.film_transparent = False
scene.view_settings.view_transform = 'AgX'
for look in ("AgX - Medium High Contrast", "AgX - High Contrast", "Medium High Contrast", "AgX - Punchy"):
    try:
        scene.view_settings.look = look
        break
    except Exception:
        continue
scene.view_settings.exposure = 0.0

cam_map = {
    "hero": "Camera_Hero", "hero2": "Camera_Hero2", "top": "Camera_Top", "front": "Camera_Front",
    "side": "Camera_Side", "back": "Camera_Back34", "closeup": "Camera_CloseUp",
}
scene.camera = bpy.data.objects["Camera_Hero"]

if opts["save"] == "1":
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WORKSPACE, "SlaaneshSubjugator.blend"))

views = [v.strip() for v in opts["views"].split(",") if v.strip()]
prefix = opts["prefix"] or ("stage_" if engine != "CYCLES" else "cy_")
for v in views:
    cn = cam_map.get(v)
    if cn not in bpy.data.objects:
        print("[STAGE] missing camera", cn)
        continue
    scene.camera = bpy.data.objects[cn]
    outpath = os.path.join(RENDERS, f"{prefix}{v}.png")
    scene.render.filepath = outpath
    print(f"[STAGE] rendering {v} -> {outpath}", flush=True)
    bpy.ops.render.render(write_still=True)
scene.camera = bpy.data.objects["Camera_Hero"]
print("[STAGE] done")
