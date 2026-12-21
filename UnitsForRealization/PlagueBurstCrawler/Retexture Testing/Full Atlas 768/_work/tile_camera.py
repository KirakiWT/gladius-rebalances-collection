"""Map 4x4 atlas tiles (1024px in 4096) to world-space regions on Combined, and suggest cameras.
Read-only on the source blend; writes JSON under Full Atlas 768/_work/.
"""
import json
import math
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

FULL = Path(__file__).resolve().parents[1]
OUT = FULL / "_work" / "zone_model_map.json"


def main():
    obj = bpy.data.objects["Combined"]
    me = obj.data
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    mw = obj.matrix_world
    uv_layer = mesh.uv_layers.get("AtlasUV")
    if uv_layer is None:
        uv_layer = mesh.uv_layers.active
    uvs = np.empty(len(mesh.loops) * 2, dtype=np.float32)
    uv_layer.data.foreach_get("uv", uvs)
    uvs = uvs.reshape((-1, 2))
    # world-space face centers and normals
    nfaces = len(mesh.polygons)
    centers = np.empty(nfaces * 3, dtype=np.float32)
    normals = np.empty(nfaces * 3, dtype=np.float32)
    areas = np.empty(nfaces, dtype=np.float32)
    for i, poly in enumerate(mesh.polygons):
        c = mw @ poly.center
        n = (mw.to_3x3() @ poly.normal)
        centers[i * 3:i * 3 + 3] = c
        normals[i * 3:i * 3 + 3] = n
        areas[i] = poly.area
    centers = centers.reshape((-1, 3))
    normals = normals.reshape((-1, 3))
    # face mean UV
    face_uv_sum = np.zeros((nfaces, 2), dtype=np.float64)
    loop_start = np.empty(nfaces, dtype=np.int32)
    loop_total = np.empty(nfaces, dtype=np.int32)
    for i, poly in enumerate(mesh.polygons):
        loop_start[i] = poly.loop_start
        loop_total[i] = poly.loop_total
    for i in range(nfaces):
        s = loop_start[i]
        e = s + loop_total[i]
        face_uv_sum[i] = uvs[s:e].mean(axis=0)
    face_uv = face_uv_sum / np.array(mesh.materials[0].resolution) if False else face_uv_sum
    model_center = np.array([0.0, 0.0, 1.55])
    result = {}
    for r in range(4):
        for c in range(4):
            u0, u1 = c / 4.0, (c + 1) / 4.0
            v0, v1 = 1.0 - (r + 1) / 4.0, 1.0 - r / 4.0
            m = (face_uv[:, 0] >= u0) & (face_uv[:, 0] < u1) & (face_uv[:, 1] >= v0) & (face_uv[:, 1] < v1)
            if r == 3:
                m |= (face_uv[:, 0] >= u0) & (face_uv[:, 0] < u1) & (face_uv[:, 1] >= 0.0) & (face_uv[:, 1] <= v1)
            if c == 3:
                m |= (face_uv[:, 0] >= u0) & (face_uv[:, 0] <= 1.0) & (face_uv[:, 1] >= v0) & (face_uv[:, 1] < v1)
            idx = np.where(m)[0]
            key = f"r{r}c{c}"
            if len(idx) == 0:
                result[key] = {"faces": 0}
                continue
            w = areas[idx]
            wsum = float(w.sum()) or 1.0
            cen = (centers[idx] * w[:, None]).sum(axis=0) / wsum
            nor = (normals[idx] * w[:, None]).sum(axis=0)
            nn = np.linalg.norm(nor)
            nor = nor / nn if nn > 1e-6 else np.array([0.0, -1.0, 0.4])
            # ensure normal points outward from model center
            out_vec = cen - model_center
            if np.dot(nor, out_vec) < 0:
                nor = -nor
            # Candidate camera directions (from target toward camera): all above the ground.
            cand_dirs = {
                "front_left_high": (0.55, -0.68, 0.48),
                "front_left_low": (0.66, -0.70, 0.27),
                "front_right": (0.72, -0.55, 0.42),
                "right_high": (0.86, -0.18, 0.48),
                "left_front": (-0.62, -0.66, 0.43),
                "left_high": (-0.82, -0.16, 0.55),
                "top": (0.12, -0.10, 0.99),
                "back_left": (-0.55, 0.70, 0.45),
                "back_right": (0.55, 0.72, 0.42),
            }
            best = None
            for cname, dv in cand_dirs.items():
                d = np.array(dv, dtype=np.float64)
                d = d / np.linalg.norm(d)
                vis = float((w * np.clip(normals[idx] @ d, 0.0, 1.0)).sum() / wsum)
                score = vis
                if best is None or score > best[0]:
                    best = (score, cname, d, vis)
            _, cname, dirv, vis = best
            # widen camera if the tile's faces spread across a large part of the model
            d = np.linalg.norm(centers[idx] - cen, axis=1)
            radius = max(1.2, float(np.percentile(d, 92)))
            dist = max(5.0, radius * 2.45 + 2.0)
            cam = cen + dirv * dist
            result[key] = {
                "faces": int(len(idx)),
                "area": round(float(wsum), 3),
                "centroid": [round(float(x), 3) for x in cen],
                "normal_avg": [round(float(x), 3) for x in nor],
                "radius": round(radius, 3),
                "view": cname,
                "visibility_score": round(vis, 3),
                "cam_dir": [round(float(x), 3) for x in dirv],
                "cam_loc": [round(float(x), 3) for x in cam],
                "cam_target": [round(float(x), 3) for x in cen],
                "distance": round(float(dist), 3),
                "lens": 52,
                "bbox_min": [round(float(x), 3) for x in centers[idx].min(axis=0)],
                "bbox_max": [round(float(x), 3) for x in centers[idx].max(axis=0)],
            }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    for k, v in result.items():
        print(k, v.get("faces"), "cen", v.get("centroid"), "r", v.get("radius"), "cam", v.get("cam_loc"))
    print("WROTE", OUT)


if __name__ == "__main__":
    main()
