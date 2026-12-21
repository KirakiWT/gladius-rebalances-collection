"""Build 768px source atlas and per-material inpaint masks from the existing 2048px maps."""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

FULL = Path(__file__).resolve().parent
RETEXT = FULL.parent
SRC_BASE = RETEXT / "textures" / "PlagueBurstCrawler_base_4096.png"
MAT = RETEXT / "materials"
SIZE = 768

APP = {
    "armor_metal": (104, 128, 98),
    "dark_iron": (74, 76, 88),
    "brass_gold": (218, 172, 68),
    "bone_cloth": (224, 218, 204),
    "flesh_pink": (208, 98, 120),
    "tracks": (86, 122, 214),
}
SRCM = {
    "main_tank": (96, 120, 104),
    "weapons": (226, 140, 52),
    "tracks_src": (86, 122, 214),
}


def classify_map(path, swatches, tol=24):
    im = Image.open(path).convert("RGB").crop((0, 0, 2048, 2048))
    a = np.asarray(im, dtype=np.int16)
    names = list(swatches)
    cols = np.array([swatches[n] for n in names], dtype=np.int16)
    d = np.abs(a[:, :, None, :] - cols[None, None, :, :]).max(axis=3)
    idx = d.argmin(axis=2)
    ok = d.min(axis=2) <= tol
    # unknown -> -1
    idx = np.where(ok, idx, -1).astype(np.int16)
    return idx, names


def resize_idx(idx, names, size):
    # nearest resize each class in a one-hot way using PIL nearest on a label image is fine,
    # but anti-aliasing is avoided by nearest neighbor.
    pil = Image.fromarray((idx + 1).astype(np.uint8), "L").resize((size, size), Image.Resampling.NEAREST)
    return np.asarray(pil).astype(np.int16) - 1


def main():
    src = Image.open(SRC_BASE).convert("RGB")
    atlas = src.resize((SIZE, SIZE), Image.Resampling.LANCZOS)
    atlas.save(FULL / "source_atlas_768.png")

    a = np.asarray(atlas, dtype=np.float32) / 255.0
    fg = a.max(axis=2) > 0.05

    app_idx, app_names = classify_map(MAT / "atlas_appearance.png", APP)
    src_idx, src_names = classify_map(MAT / "atlas_source_materials.png", SRCM)
    app_768 = resize_idx(app_idx, app_names, SIZE)
    src_768 = resize_idx(src_idx, src_names, SIZE)

    # Reassign foreground pixels that land on source-map background using nearest labeled pixel.
    def fill_unknown(idx):
        out = idx.copy()
        unknown = out < 0
        if unknown.any():
            # nearest known index
            ind = ndi.distance_transform_edt(unknown, return_distances=False, return_indices=True)
            out[unknown] = out[tuple(ind[:, unknown])]
        return out

    app_f = fill_unknown(app_768)
    src_f = fill_unknown(src_768)
    app_armor, app_dark, app_brass, app_bone, app_flesh, app_tracks = range(6)
    src_tank, src_weapons, src_tracks = range(3)

    # groups: name, bool array
    groups = {}
    groups["armor_painted"] = fg & (app_f == app_armor) & (src_f == src_tank)
    groups["weapons_metal"] = fg & (
        ((app_f == app_armor) & (src_f == src_weapons)) | (app_f == app_dark)
    )
    groups["brass_gold"] = fg & (app_f == app_brass)
    groups["bone_cloth"] = fg & (app_f == app_bone)
    groups["flesh_pink"] = fg & (app_f == app_flesh)
    groups["tracks"] = fg & (app_f == app_tracks)

    union = np.zeros((SIZE, SIZE), dtype=bool)
    stats = {}
    overlay = np.zeros((SIZE, SIZE, 3), dtype=np.float32)
    palette = {
        "armor_painted": (0.36, 0.55, 0.30),
        "weapons_metal": (0.42, 0.47, 0.58),
        "brass_gold": (0.90, 0.62, 0.16),
        "bone_cloth": (0.90, 0.86, 0.78),
        "flesh_pink": (0.82, 0.30, 0.45),
        "tracks": (0.14, 0.55, 0.90),
    }
    for name, m in groups.items():
        union |= m
        # light dilation to cover anti-aliased island edges, restricted to non-black foreground
        m_img = Image.fromarray((m.astype(np.uint8) * 255), "L").filter(ImageFilter.MaxFilter(3))
        m_d = (np.asarray(m_img) > 0) & fg
        soft = Image.fromarray((m_d.astype(np.uint8) * 255), "L").filter(ImageFilter.GaussianBlur(1.1))
        ms = np.asarray(soft)
        # keep exact zero outside foreground halo
        ms = np.where(m_d | m, ms, 0).astype(np.uint8)
        Image.fromarray(ms, "L").save(FULL / "masks" / f"{name}.png")
        Image.fromarray((m_d.astype(np.uint8) * 255), "L").save(FULL / "masks" / f"{name}_hard.png")
        stats[name] = {
            "core_px": int(m.sum()), "dilated_px": int(m_d.sum()),
            "fg_fraction": round(float(m.sum() / max(1, fg.sum())), 4),
        }
        overlay[m_d] = palette[name]

    # uncovered foreground pixels? (they remain source; report only)
    uncovered = fg & ~union
    stats["foreground_px"] = int(fg.sum())
    stats["covered_px"] = int(union.sum())
    stats["covered_fraction_of_fg"] = round(float(union[fg].mean()), 4)
    stats["uncovered_fg_px"] = int(uncovered.sum())
    (FULL / "_work" / "mask_stats.json").write_text(json.dumps(stats, indent=2), encoding="utf-8")

    # overlay on darkened source for visual check
    base = a[..., :3]
    vis = np.where(fg[..., None], base * 0.35 + overlay * 0.65, 0.06)
    vis[uncovered] = (1.0, 0.0, 1.0)
    Image.fromarray(np.rint(np.clip(vis, 0, 1) * 255).astype(np.uint8), "RGB").save(
        FULL / "_analysis" / "groups_overlay_768.png")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
