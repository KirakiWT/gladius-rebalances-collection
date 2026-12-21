import argparse
import os
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

TRIAL = Path(__file__).resolve().parents[2]
X0, Y_TOP, SIZE = 1984, 3072, 768


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--patch", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--label", default="")
    return ap.parse_args(argv)


def apply_patch_to_base(patch_path: str):
    base = bpy.data.images.get("Retextured_base_4096")
    if base is None:
        raise RuntimeError("Retextured_base_4096 not found")
    w, h = base.size
    buf = np.empty(w * h * 4, dtype=np.float32)
    base.pixels.foreach_get(buf)
    arr = buf.reshape((h, w, 4))
    patch = bpy.data.images.load(patch_path, check_existing=False)
    pw, ph = patch.size
    if (pw, ph) != (SIZE, SIZE):
        raise RuntimeError(f"patch size {pw}x{ph} != {SIZE}")
    pbuf = np.empty(pw * ph * 4, dtype=np.float32)
    patch.pixels.foreach_get(pbuf)
    parr = pbuf.reshape((ph, pw, 4))
    y0 = h - Y_TOP - SIZE
    arr[y0:y0 + SIZE, X0:X0 + SIZE, :] = parr
    base.pixels.foreach_set(buf)
    base.update()
    bpy.data.images.remove(patch)
    print(f"PATCHED base at x={X0}..{X0+SIZE}, blender_y_bottom={y0}..{y0+SIZE}", flush=True)


def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def setup_and_render(out_path: str):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x = 640
    sc.render.resolution_y = 640
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.render.film_transparent = False
    try:
        sc.eevee.taa_render_samples = 48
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
    cam.location = (7.2, -8.8, 5.0)
    cam_data.lens = 58
    cam_data.sensor_width = 36
    look_at(cam, (0.0, 0.0, 1.35))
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

    # hide existing light from collection if present so lighting is deterministic
    for o in list(sc.objects):
        if o.type == "LIGHT" and o.name == "Light":
            o.hide_render = True
            o.hide_viewport = True

    sc.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print("RENDERED", out_path, flush=True)


def main():
    args = parse_args()
    if args.patch:
        apply_patch_to_base(args.patch)
    setup_and_render(args.out)


if __name__ == "__main__":
    main()
