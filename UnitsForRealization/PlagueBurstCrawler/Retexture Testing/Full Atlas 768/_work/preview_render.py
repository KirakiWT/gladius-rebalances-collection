"""Background EEVEE preview using the original retextured blend, with map images swapped in memory.
Never saves the .blend. Used for iterative visual checks and final previews.
"""
import argparse
import sys
from pathlib import Path

import bpy
from mathutils import Vector

FULL = Path(__file__).resolve().parents[1]
SRC_BLEND = FULL.parent / "PlagueBurstCrawler_retextured.blend"


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="")
    ap.add_argument("--normal", default="")
    ap.add_argument("--roughness", default="")
    ap.add_argument("--metallic", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--res", type=int, default=640)
    ap.add_argument("--cam", default="hero", choices=["hero", "plow"])
    ap.add_argument("--normal-strength", type=float, default=1.0)
    return ap.parse_args(argv)


def set_image_node(mat, node_name, image_path, colorspace):
    node = mat.node_tree.nodes.get(node_name)
    if node is None:
        raise RuntimeError(f"node not found: {node_name}")
    img = bpy.data.images.load(str(Path(image_path).resolve()), check_existing=False)
    img.colorspace_settings.name = colorspace
    node.image = img
    return node


def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def main():
    args = parse_args()
    sc = bpy.context.scene
    mat = bpy.data.materials.get("Combined_Material")
    if args.base:
        set_image_node(mat, "Image Texture", args.base, "sRGB")
    if args.normal:
        set_image_node(mat, "Image Texture.003", args.normal, "Non-Color")
    if args.roughness:
        set_image_node(mat, "Image Texture.002", args.roughness, "Non-Color")
    if args.metallic:
        set_image_node(mat, "Image Texture.001", args.metallic, "Non-Color")
    nm = mat.node_tree.nodes.get("Normal Map")
    if nm is not None:
        nm.inputs["Strength"].default_value = args.normal_strength

    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x = args.res
    sc.render.resolution_y = args.res
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.render.film_transparent = False
    try:
        sc.eevee.taa_render_samples = 64
    except Exception:
        pass
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "None"

    world = sc.world or bpy.data.worlds.new("PreviewWorld")
    sc.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.035, 0.035, 0.042, 1.0)
        bg.inputs["Strength"].default_value = 1.0

    cam_data = bpy.data.cameras.new("PreviewCam")
    cam = bpy.data.objects.new("PreviewCam", cam_data)
    sc.collection.objects.link(cam)
    if args.cam == "hero":
        cam.location = (7.2, -8.8, 5.0)
        cam_data.lens = 58
        look_at(cam, (0.0, 0.0, 1.35))
    else:
        # close-up on the front plow / skulls area
        cam.location = (7.9, -6.8, 3.2)
        cam_data.lens = 90
        look_at(cam, (2.0, -2.1, 1.25))
    sc.camera = cam

    def add_area(name, loc, energy, color, size, target=(0, 0, 1.2)):
        ld = bpy.data.lights.new(name, type="AREA")
        ld.energy = energy
        ld.color = color
        ld.size = size
        lo = bpy.data.objects.new(name, ld)
        sc.collection.objects.link(lo)
        lo.location = loc
        look_at(lo, target)
        return lo

    add_area("Key", (5.5, -5.0, 8.0), 1250, (1.0, 0.94, 0.86), 5.0)
    add_area("Fill", (-6.5, -3.0, 4.5), 650, (0.72, 0.82, 1.0), 5.5)
    add_area("Rim", (0.0, 6.5, 6.5), 1000, (1.0, 0.92, 0.8), 4.5, (0, 0, 1.6))
    add_area("FrontLow", (6.0, 3.0, 2.0), 350, (0.9, 0.92, 1.0), 4.0)
    for o in list(sc.objects):
        if o.type == "LIGHT" and o.name == "Light":
            o.hide_render = True
            o.hide_viewport = True

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    sc.render.filepath = str(Path(args.out).resolve())
    bpy.ops.render.render(write_still=True)
    print("RENDERED", Path(args.out).resolve(), flush=True)


if __name__ == "__main__":
    main()
