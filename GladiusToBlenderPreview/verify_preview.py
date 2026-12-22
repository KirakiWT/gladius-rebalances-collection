"""Verify the saved preview.blend in a fresh Blender 5.1 background process.

Run:
  blender.exe --factory-startup --background --python verify_preview.py -- [preview.blend]

Checks (read-only): unit/row inventory, T-pose/rest state, SIC material graph
(R/G/B/A + Normal + Diffuse + team property), packed original DDS textures,
camera framing, lighting/studio and absence of animation actions.
"""
from __future__ import annotations

import math
import os
import struct
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

WORK_DIR = Path(__file__).resolve().parent
REPO_ROOT = WORK_DIR.parent
os.environ.setdefault("TEMP", str(WORK_DIR / "_tmp"))
os.environ.setdefault("TMP", str(WORK_DIR / "_tmp"))
sys.path.insert(0, str(WORK_DIR))

import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

from build_preview import FACTIONS, DATA_ROOT, FACTION_MANAGER, load_paint_colors, rgb_hex

EXPECTED_VISIBLE_MESHES = {
    "Seraphim": 1,
    "Imagifier": 1,
    "TechPriestManipulus": 1,
    "Guardsman": 2,
    "LordCommissar": 3,
    "Archon": 1,
    "TacticalSpaceMarine": 2,
    "KhorneBerzerker": 2,
    "Lord": 3,
    "Warboss": 2,
    "Commander": 1,
    "TyranidPrime": 2,
    "Autarch": 1,
}
EXPECTED_UNIT_SCALE = {
    "Seraphim": (0.75, 0.75, 0.75),
    "Imagifier": (0.9, 0.9, 0.9),
    "TechPriestManipulus": (1.0, 1.0, 1.0),
    "Guardsman": (1.0, 1.0, 1.0),
    "LordCommissar": (1.0, 1.0, 1.0),
    "Archon": (0.7, 0.7, 0.7),
    "TacticalSpaceMarine": (0.9, 0.9, 0.9),
    "KhorneBerzerker": (0.8, 0.8, 0.8),
    "Lord": (1.2, 1.2, 1.2),
    "Warboss": (1.0, 1.0, 1.0),
    "Commander": (1.4, 1.4, 1.4),
    "TyranidPrime": (1.2, 1.2, 1.2),
    "Autarch": (1.1, 1.1, 1.1),
}

CHECKS = 0
FAILURES: list[str] = []
NOTES: list[str] = []


def check(condition: bool, message: str) -> bool:
    global CHECKS
    CHECKS += 1
    if not condition:
        FAILURES.append(message)
    return bool(condition)


def approx(a, b, eps=1e-5) -> bool:
    return abs(float(a) - float(b)) <= eps


def vec_approx(a, b, eps=1e-5) -> bool:
    return len(a) == len(b) and all(approx(x, y, eps) for x, y in zip(a, b))


def upstream_edges(tree, target_node, target_input_name):
    """All link edges upstream of one node input, as (from_node, from_socket_name, to_node, to_socket_name)."""
    edges = [
        (l.from_node, l.from_socket, l.to_node, l.to_socket)
        for l in tree.links
    ]
    result = []
    seen = set()
    target_ident = target_node.inputs[target_input_name].identifier
    stack = [(target_node, target_ident)]
    while stack:
        tn, ts_ident = stack.pop()
        key = (tn.as_pointer(), ts_ident)
        if key in seen:
            continue
        seen.add(key)
        for fn, fs, to_node, to_sock in edges:
            if to_node == tn and to_sock.identifier == ts_ident:
                result.append((fn, fs, to_node, to_sock))
                for inp in fn.inputs:
                    stack.append((fn, inp.identifier))
    return result


def node_by_type(tree, bl_idname):
    return [n for n in tree.nodes if n.bl_idname == bl_idname]


def validate_material(mat, material_xml_cache):
    name = mat.name
    check(mat.use_nodes, f"{name}: use_nodes false")
    tree = mat.node_tree
    check(tree is not None, f"{name}: no node tree")
    if tree is None:
        return
    nodes = tree.nodes
    links = tree.links

    principled = node_by_type(tree, "ShaderNodeBsdfPrincipled")
    # Blender 5.1 creates the Glossy BSDF as ShaderNodeBsdfAnisotropic (type BSDF_GLOSSY).
    glossy = [n for n in tree.nodes if n.type == "BSDF_GLOSSY"]
    add_shaders = node_by_type(tree, "ShaderNodeAddShader")
    outputs = node_by_type(tree, "ShaderNodeOutputMaterial")
    normal_maps = node_by_type(tree, "ShaderNodeNormalMap")
    groups = node_by_type(tree, "ShaderNodeGroup")
    teximages = node_by_type(tree, "ShaderNodeTexImage")
    attrs = [n for n in node_by_type(tree, "ShaderNodeAttribute") if n.attribute_name == "gladius_team_color"]

    check(len(principled) == 1, f"{name}: expected 1 Principled BSDF, got {len(principled)}")
    check(len(glossy) == 1, f"{name}: expected 1 Glossy BSDF, got {len(glossy)}")
    check(len(add_shaders) == 1, f"{name}: expected 1 Add Shader, got {len(add_shaders)}")
    check(len(outputs) == 1, f"{name}: expected 1 Material Output, got {len(outputs)}")
    check(len(normal_maps) == 1, f"{name}: expected 1 Normal Map, got {len(normal_maps)}")
    check(len(groups) == 1, f"{name}: expected 1 Gladius SIC group, got {len(groups)}")
    check(len(attrs) == 1, f"{name}: expected 1 gladius_team_color Attribute node, got {len(attrs)}")
    if not (principled and glossy and add_shaders and outputs and normal_maps and groups and attrs and teximages):
        return
    bsdf, glos, add, out = principled[0], glossy[0], add_shaders[0], outputs[0]
    nmap = normal_maps[0]
    group = groups[0]
    attr = attrs[0]
    check(attr.attribute_type == "OBJECT", f"{name}: team Attribute type is {attr.attribute_type}, expected OBJECT")

    # Diffuse / Normal / SIC image nodes are identifiable by add-on labels (and by colorspace/suffix).
    role_nodes = {n.label: n for n in teximages if n.label in ("diffuse", "normal", "sic")}
    check(set(role_nodes) == {"diffuse", "normal", "sic"}, f"{name}: image nodes are {sorted(role_nodes)}, expected diffuse/normal/sic")
    if set(role_nodes) != {"diffuse", "normal", "sic"}:
        return
    for role, suffix, colorspace in (
        ("diffuse", "Diffuse.dds", "sRGB"),
        ("normal", "Normal.dds", "Non-Color"),
        ("sic", "SIC.dds", "Non-Color"),
    ):
        img = role_nodes[role].image
        check(img is not None, f"{name}: {role} image missing")
        if img is None:
            continue
        check(img.source == "FILE", f"{name}: {role} image source is {img.source}")
        check(img.packed_file is not None, f"{name}: {role} image is not packed")
        check(img.size[0] > 0 and img.size[1] > 0, f"{name}: {role} image has no decoded pixels")
        check(img.colorspace_settings.name == colorspace, f"{name}: {role} colorspace {img.colorspace_settings.name!r} != {colorspace!r}")
        check(img.name.lower().endswith(suffix.lower()) or img.filepath.lower().endswith(suffix.lower()),
              f"{name}: {role} filename is {img.name!r}/{img.filepath!r}, expected *{suffix}")
        check("Video" in img.filepath.replace("\\", "/") and "Textures" in img.filepath.replace("\\", "/"),
              f"{name}: {role} path is not under game Video/Textures: {img.filepath}")
    # Compare texture references with source material XML (first 3 entries: Diffuse, Normal, SIC).
    src_material = mat.get("gladius_source_material")
    check(bool(src_material), f"{name}: missing gladius_source_material property")
    if src_material:
        xml_path = DATA_ROOT / "Video" / "Materials" / f"{src_material}.xml"
        if xml_path not in material_xml_cache:
            root = ET.parse(xml_path).getroot()
            material_xml_cache[xml_path] = [t.get("name", "") for t in root.findall("./textures/texture")]
        refs = material_xml_cache[xml_path][:3]
        for role, ref in zip(("diffuse", "normal", "sic"), refs):
            img = role_nodes[role].image
            expected_stem = Path(ref.replace("\\", "/")).name
            check(img is not None and img.name.lower().startswith(expected_stem.lower()),
                  f"{name}: {role} image {getattr(img, 'name', None)!r} does not match XML texture {ref!r}")

    # === Material-level wiring ===
    check(approx(bsdf.inputs["Emission Strength"].default_value, 1.0),
          f"{name}: Principled Emission Strength should be 1.0")
    check(approx(bsdf.inputs["Specular IOR Level"].default_value, 0.0), f"{name}: Principled Specular IOR Level should be 0 (glossy layer handles highlights)")
    check(glos.inputs["Color"].is_linked, f"{name}: Glossy Color is not linked (SIC.R reflectivity missing)")
    check(glos.inputs["Roughness"].is_linked, f"{name}: Glossy Roughness is not linked (SIC.A gloss missing)")
    check(glos.inputs["Normal"].is_linked, f"{name}: Glossy Normal is not linked")

    # Output surface: Principled + Glossy -> Add -> Output.
    surface_ok = False
    for link in out.inputs["Surface"].links:
        if link.from_node == add:
            inputs = [sub.from_node for inp in add.inputs for sub in inp.links]
            surface_ok = bsdf in inputs and glos in inputs
    check(surface_ok, f"{name}: Material Output surface is not Principled + Glossy Add Shader")

    # Normal map feeds both BSDFs.
    normal_targets = {l.to_node for l in nmap.outputs["Normal"].links}
    check(bsdf in normal_targets and glos in normal_targets, f"{name}: Normal Map does not feed both Principled and Glossy")
    check(role_nodes["normal"].outputs["Color"].is_linked, f"{name}: Normal TexImage Color is not linked")

    # SIC group wiring.
    grp_tree = group.node_tree
    check(grp_tree is not None and grp_tree.name == "Gladius Unit SIC", f"{name}: unexpected SIC node group {getattr(grp_tree, 'name', None)}")
    if grp_tree is None:
        return
    check(group.inputs["Diffuse"].is_linked, f"{name}: SIC group Diffuse unlinked")
    check(group.inputs["SIC"].is_linked, f"{name}: SIC group SIC unlinked")
    check(group.inputs["SIC Alpha"].is_linked, f"{name}: SIC group SIC Alpha unlinked (SIC.A channel not connected)")
    check(group.inputs["Team Colour"].is_linked, f"{name}: SIC group Team Colour unlinked")
    if group.inputs["Diffuse"].is_linked:
        check(group.inputs["Diffuse"].links[0].from_node == role_nodes["diffuse"], f"{name}: Diffuse group input not from diffuse TexImage")
    if group.inputs["SIC"].is_linked:
        check(group.inputs["SIC"].links[0].from_node == role_nodes["sic"] and group.inputs["SIC"].links[0].from_socket.name == "Color",
              f"{name}: SIC group input not from SIC TexImage Color")
    if group.inputs["SIC Alpha"].is_linked:
        check(group.inputs["SIC Alpha"].links[0].from_node == role_nodes["sic"] and group.inputs["SIC Alpha"].links[0].from_socket.name == "Alpha",
              f"{name}: SIC Alpha group input not from SIC TexImage Alpha")

    # Principled inputs from group / diffuse / normal / alpha.
    check(bsdf.inputs["Base Color"].links and bsdf.inputs["Base Color"].links[0].from_node == group and bsdf.inputs["Base Color"].links[0].from_socket.name == "Base Color",
          f"{name}: Principled Base Color not from SIC group Base Color")
    check(bsdf.inputs["Emission Color"].links and bsdf.inputs["Emission Color"].links[0].from_node == group and bsdf.inputs["Emission Color"].links[0].from_socket.name == "Emission",
          f"{name}: Principled Emission Color not from SIC group Emission")
    check(bsdf.inputs["Normal"].is_linked and bsdf.inputs["Normal"].links[0].from_node == nmap, f"{name}: Principled Normal not from Normal Map")
    # Diffuse alpha >= 0.5 mask feeds Principled Alpha and masks the specular layer.
    alpha_tests = [
        n for n in node_by_type(tree, "ShaderNodeMath")
        if n.operation == "GREATER_THAN"
        and any(l.from_node == role_nodes["diffuse"] and l.from_socket.name == "Alpha" for l in n.inputs[0].links)
    ]
    check(len(alpha_tests) == 1, f"{name}: expected 1 diffuse-alpha GREATER_THAN test fed by Diffuse Alpha, got {len(alpha_tests)}")
    alpha_test = alpha_tests[0] if alpha_tests else None
    if alpha_test is not None:
        check(approx(alpha_test.inputs[1].default_value, 0.499999, 1e-5),
              f"{name}: alpha cutoff is {alpha_test.inputs[1].default_value}, expected 0.499999")
        check(bool(bsdf.inputs["Alpha"].links) and bsdf.inputs["Alpha"].links[0].from_node == alpha_test,
              f"{name}: Principled Alpha not driven by diffuse alpha >= 0.5 test")
    check(bsdf.inputs["Alpha"].is_linked, f"{name}: Principled Alpha is not linked")
    check(glos.inputs["Roughness"].links[0].from_node == group and glos.inputs["Roughness"].links[0].from_socket.name == "Roughness",
          f"{name}: Glossy Roughness not from SIC group Roughness (SIC.A)")
    # Glossy Color = group Specular * alpha mask via VectorMath SCALE.
    gloss_color_link = glos.inputs["Color"].links[0]
    spec_node = gloss_color_link.from_node
    check(spec_node.bl_idname == "ShaderNodeVectorMath" and spec_node.operation == "SCALE",
          f"{name}: Glossy Color source is not VectorMath.SCALE of SIC group Specular")
    if spec_node.bl_idname == "ShaderNodeVectorMath":
        src0 = spec_node.inputs[0].links[0].from_node if spec_node.inputs[0].is_linked else None
        check(src0 == group and spec_node.inputs[0].links[0].from_socket.name == "Specular",
              f"{name}: Glossy Color scale input is not SIC group Specular (SIC.R)")
        scale_links = spec_node.inputs["Scale"].links
        check(bool(scale_links) and alpha_test is not None and scale_links[0].from_node == alpha_test,
              f"{name}: Glossy Color Scale is not the diffuse alpha >= 0.5 mask")

    # Team attribute -> team Mix -> group Team Colour.
    team_mixes = [n for n in node_by_type(tree, "ShaderNodeMix") if n.label == "Team colour"]
    check(len(team_mixes) == 1, f"{name}: expected team colour Mix node")
    if team_mixes and group.inputs["Team Colour"].is_linked:
        mix = team_mixes[0]
        check(group.inputs["Team Colour"].links[0].from_node == mix, f"{name}: Team Colour input not from team Mix")
        check(any(l.from_node == attr and l.from_socket.name == "Color" for inp in mix.inputs for l in inp.links),
              f"{name}: gladius_team_color Attribute Color not wired into team Mix")
        check(any(l.from_node == attr and l.from_socket.name == "Alpha" for inp in mix.inputs for l in inp.links),
              f"{name}: gladius_team_color Attribute Alpha not wired into team Mix factor")

    # === Inside Gladius Unit SIC: separate colour + SIC alpha usage ===
    sep_nodes = node_by_type(grp_tree, "ShaderNodeSeparateColor")
    check(len(sep_nodes) == 1, f"{name}: SIC group has {len(sep_nodes)} Separate Color nodes")
    if sep_nodes:
        sep = sep_nodes[0]
        check(sep.inputs[0].is_linked, f"{name}: SIC group Separate Color has no input")
        # Trace upstream edges from each Group Output socket inside the SIC node tree.
        group_outputs = [n for n in grp_tree.nodes if n.bl_idname == "NodeGroupOutput"]
        check(len(group_outputs) == 1, f"{name}: expected one Group Output inside SIC group")
        if group_outputs:
            go = group_outputs[0]
            b_edges = upstream_edges(grp_tree, go, "Base Color")
            e_edges = upstream_edges(grp_tree, go, "Emission")
            s_edges = upstream_edges(grp_tree, go, "Specular")
            r_edges = upstream_edges(grp_tree, go, "Roughness")

            def has(edges, node_bl_idname, socket_name):
                return any(
                    fn.bl_idname == node_bl_idname and fs.name == socket_name
                    for fn, fs, tn, ts in edges
                )

            # B channel must drive the team tint factor; Base Color also uses Diffuse + Team Colour.
            check(has(b_edges, "ShaderNodeSeparateColor", "Blue"),
                  f"{name}: SIC.B (blue) not wired into Base Color / team tint")
            check(has(b_edges, "NodeGroupInput", "Diffuse"),
                  f"{name}: Diffuse not wired inside SIC group Base Color")
            check(has(b_edges, "NodeGroupInput", "Team Colour"),
                  f"{name}: Team Colour not wired inside SIC group Base Color")
            check(has(e_edges, "ShaderNodeSeparateColor", "Green"),
                  f"{name}: SIC.G (green) not wired into Emission")
            check(has(e_edges, "ShaderNodeSeparateColor", "Blue"),
                  f"{name}: SIC.B not wired into Emission through the tinted colour")
            check(has(s_edges, "ShaderNodeSeparateColor", "Red"),
                  f"{name}: SIC.R (red) not wired into Specular")
            check(has(s_edges, "NodeGroupInput", "SIC Alpha"),
                  f"{name}: SIC.A not wired into Specular exponent/denominator")
            check(has(r_edges, "NodeGroupInput", "SIC Alpha"),
                  f"{name}: SIC.A (alpha) not wired into Roughness")

            # Engine constants: team multiplier 1.5 and Blinn exponent fallback 4 at SIC.A == 1.
            team_scale_ok = any(
                n.bl_idname == "ShaderNodeVectorMath"
                and n.operation == "SCALE"
                and n.inputs[0].is_linked
                and n.inputs[0].links[0].from_node.bl_idname == "NodeGroupInput"
                and n.inputs[0].links[0].from_socket.name == "Team Colour"
                and approx(n.inputs["Scale"].default_value, 1.5, 1e-5)
                for n in grp_tree.nodes
            )
            check(team_scale_ok, f"{name}: Team Colour × 1.5 multiplier not found in SIC group")
            exponent_fallback_ok = False
            for n in node_by_type(grp_tree, "ShaderNodeMix"):
                if n.data_type != "FLOAT":
                    continue
                a_float = next((s for s in n.inputs if s.identifier == "A_Float"), None)
                factor = next((s for s in n.inputs if s.identifier == "Factor_Float"), None)
                if a_float is None or factor is None or not approx(a_float.default_value, 4.0, 1e-5):
                    continue
                if any(
                    l.from_node.bl_idname == "ShaderNodeMath"
                    and l.from_node.operation == "LESS_THAN"
                    and l.from_node.inputs[0].is_linked
                    and l.from_node.inputs[0].links[0].from_node.bl_idname == "NodeGroupInput"
                    and l.from_node.inputs[0].links[0].from_socket.name == "SIC Alpha"
                    for l in factor.links
                ):
                    exponent_fallback_ok = True
            check(exponent_fallback_ok, f"{name}: SIC.A exponent=4 fallback / LessThan(SIC Alpha, 1) not found in SIC group")
        if sep.inputs[0].is_linked:
            check(sep.inputs[0].links[0].from_node.bl_idname == "NodeGroupInput",
                  f"{name}: SIC Separate Color input is not the SIC group input")


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    blend_path = Path(args[0]).resolve() if args else WORK_DIR / "preview.blend"
    png_path = blend_path.with_suffix(".png")
    print(f"[verify] opening {blend_path}")
    if not blend_path.is_file():
        raise RuntimeError(f"Blend not found: {blend_path}")
    bpy.ops.wm.open_mainfile(filepath=str(blend_path))

    scene = bpy.context.scene
    expected_units = []
    for fi, faction in enumerate(FACTIONS):
        for unit in faction["units"]:
            expected_units.append((fi, faction, unit))
    paint_colors = load_paint_colors()

    # === Scene & studio ===
    check(scene.name == "Preview", f"scene name is {scene.name!r}")
    check(scene.render.engine == "BLENDER_EEVEE", f"render engine is {scene.render.engine!r}")
    res_x, res_y = scene.render.resolution_x, scene.render.resolution_y
    check(res_y == 1024 and res_x >= 4096 and res_x % 128 == 0, f"unexpected panorama resolution {res_x}x{res_y}")
    check(scene.render.resolution_percentage == 100, "resolution_percentage != 100")
    check(scene.camera is not None and scene.camera.data.type == "ORTHO", "missing orthographic scene camera")
    check(not any(o.type == "FONT" for o in bpy.data.objects), "unexpected text objects (labels disabled by user)")
    check(any(o.type == "MESH" and "Cyclorama" in o.name for o in bpy.data.objects), "studio cyclorama missing")
    lights = [o for o in bpy.data.objects if o.type == "LIGHT"]
    check(len(lights) >= 3, f"expected studio lights, got {len(lights)}")
    check(scene.world is not None, "scene world missing")
    check(len(bpy.data.libraries) == 0, "external linked libraries present in blend")

    # === Unit inventory ===
    assemblies = [o for o in bpy.data.objects if o.get("gladius_unit_id") and o.name.endswith("_Assembly")]
    check(len(assemblies) == 13, f"expected 13 unit assemblies, got {len(assemblies)}")
    by_row = sorted(assemblies, key=lambda o: int(o.get("gladius_unit_row_index", -1)))
    check([int(o["gladius_unit_row_index"]) for o in by_row] == list(range(13)), "row indices are not 0..12")
    expected_ids = [f"{f['name']}|{u['id']}" for _, f, u in expected_units]
    actual_ids = [f"{o.get('gladius_faction')}|{o.get('gladius_unit_id')}" for o in by_row]
    check(actual_ids == expected_ids, f"unit order mismatch:\n expected={expected_ids}\n actual={actual_ids}")

    units_for_layout = []
    material_xml_cache = {}
    used_materials = set()
    total_visible = 0
    total_hidden_meshes = 0
    rig_count = 0
    unit_rigs = set()

    for row_idx, (fi, faction_cfg, unit_cfg) in enumerate(expected_units):
        short = unit_cfg["short"]
        unit_id = unit_cfg["id"]
        paint = faction_cfg["paint"]
        expected_rgb = tuple(float(v) for v in paint_colors[paint])
        expected_hex = rgb_hex(expected_rgb)
        matches = [o for o in assemblies if o.get("gladius_unit_id") == unit_id and o.get("gladius_faction") == faction_cfg["name"]]
        if not check(len(matches) == 1, f"{unit_id}: expected 1 assembly, got {len(matches)}"):
            continue
        assembly = matches[0]
        check(int(assembly.get("gladius_row_index", -1)) == row_idx, f"{short}: wrong row index metadata")
        check(assembly.get("gladius_faction_index") == fi, f"{short}: wrong faction index metadata")
        check(assembly.get("gladius_team_paint") == paint, f"{short}: paint metadata {assembly.get('gladius_team_paint')!r} != {paint!r}")
        stored_rgb = tuple(float(v) for v in assembly.get("gladius_team_color_srgb", ()))
        check(vec_approx(stored_rgb, expected_rgb, 1e-6), f"{short}: team RGB {stored_rgb} != {expected_rgb}")
        check(assembly.get("gladius_team_color_hex") == expected_hex, f"{short}: hex metadata {assembly.get('gladius_team_color_hex')!r} != {expected_hex!r}")
        expected_scale = EXPECTED_UNIT_SCALE[short]
        check(vec_approx(assembly.get("gladius_model_scale", ()), expected_scale, 1e-6), f"{short}: model scale metadata mismatch")
        check(vec_approx(assembly.get("gladius_team_color", ()), expected_rgb, 1e-6), f"{short}: assembly gladius_team_color mismatch")

        # Model root & scale.
        roots = [c for c in assembly.children if c.name.endswith("_Model")]
        check(len(roots) == 1, f"{short}: expected 1 model root, got {len(roots)}")
        if roots:
            model_root = roots[0]
            check(vec_approx(tuple(model_root.scale), expected_scale, 1e-5), f"{short}: model root scale {tuple(model_root.scale)} != {expected_scale}")
            check(vec_approx(model_root.get("gladius_team_color", ()), expected_rgb, 1e-6), f"{short}: model root gladius_team_color mismatch")

        # Unit collection membership.
        unit_coll = bpy.data.collections.get(short)
        check(unit_coll is not None, f"{short}: unit collection missing")
        if unit_coll is None:
            continue
        check(any(pc.name == faction_cfg["collection"] for pc in bpy.data.collections if unit_coll.name in pc.children),
              f"{short}: unit collection is not inside {faction_cfg['collection']}")

        coll_objects = list(unit_coll.objects)
        meshes = [o for o in coll_objects if o.type == "MESH"]
        visible_meshes = [o for o in meshes if not o.hide_render]
        hidden_meshes = [o for o in meshes if o.hide_render]
        total_visible += len(visible_meshes)
        total_hidden_meshes += len(hidden_meshes)
        check(len(visible_meshes) == EXPECTED_VISIBLE_MESHES[short],
              f"{short}: visible meshes {len(visible_meshes)} != {EXPECTED_VISIBLE_MESHES[short]}")
        if short == "Warboss":
            check(len(hidden_meshes) == 1 and "WarbossSquig" in hidden_meshes[0].name,
                  f"Warboss: expected 1 hidden WarbossSquig mesh, got {[o.name for o in hidden_meshes]}")
            check(all(o.hide_viewport for o in hidden_meshes), "Warboss: hidden squig mesh not hidden in viewport")
        else:
            check(len(hidden_meshes) == 0, f"{short}: unexpected hidden meshes {[o.name for o in hidden_meshes]}")

        # Team colour on every visible mesh object; materials valid.
        for obj in visible_meshes:
            stored = tuple(float(v) for v in obj.get("gladius_team_color", ()))
            check(vec_approx(stored, expected_rgb, 1e-6), f"{obj.name}: gladius_team_color {stored} != {expected_rgb}")
            check(len(obj.data.materials) == 1, f"{obj.name}: expected exactly 1 material, got {len(obj.data.materials)}")
            for mat in obj.data.materials:
                if mat is not None:
                    used_materials.add(mat)
            check(len(obj.data.uv_layers) >= 1, f"{obj.name}: no UV layer")
            check(obj.parent is not None, f"{obj.name}: unparented / unattached mesh")

        # Armature / T-pose state: check every rig in the unit, including weapon rigs and hidden rigs.
        rigs = [o for o in coll_objects if o.type == "ARMATURE"]
        check(len(rigs) >= 1, f"{short}: no armature in unit collection")
        for rig in rigs:
            rig_count += 1
            unit_rigs.add(rig)
            check(rig.data.pose_position == "REST", f"{rig.name}: pose_position={rig.data.pose_position}, expected REST")
            check(rig.animation_data is None or (rig.animation_data.action is None and len(rig.animation_data.nla_tracks) == 0),
                  f"{rig.name}: rig has animation data/actions")
            ident_ok = all(
                all(abs(pb.matrix_basis[r][c] - (1.0 if r == c else 0.0)) < 1e-5 for r in range(4) for c in range(4))
                for pb in rig.pose.bones
            )
            check(ident_ok, f"{rig.name}: non-identity pose bone matrix")

        # World bbox of visible meshes, recomputed from evaluated rest geometry.
        units_for_layout.append((short, row_idx, fi, visible_meshes, assembly))

    check(len(bpy.data.actions) == 0, f"unexpected animation actions in blend: {[a.name for a in bpy.data.actions]}")
    all_armatures = [o for o in bpy.data.objects if o.type == "ARMATURE"]
    check(len(all_armatures) == 23, f"expected 23 armatures (13 body + 9 visible weapon + 1 hidden squig), got {len(all_armatures)}")
    check(rig_count == 23, f"expected 23 unit armatures checked in REST pose, got {rig_count}")
    check(set(all_armatures) == unit_rigs, "some armatures are outside unit collections")
    hidden_rigs = [r for r in all_armatures if r.hide_render]
    check(len(hidden_rigs) == 1 and "WarbossSquig" in hidden_rigs[0].name,
          f"expected 1 hidden WarbossSquig rig, got {[r.name for r in hidden_rigs]}")
    check(total_visible == sum(EXPECTED_VISIBLE_MESHES.values()), f"total visible unit meshes {total_visible} != {sum(EXPECTED_VISIBLE_MESHES.values())}")
    check(total_hidden_meshes == 1, f"expected 1 hidden unit mesh, got {total_hidden_meshes}")
    check(not any(m.name.startswith("Gladius_Untextured") for m in bpy.data.materials), "fallback Gladius_Untextured material remains")

    # === Materials ===
    char_materials = sorted(
        [m for m in bpy.data.materials if m.name != "Studio_Cyclorama_Material" and m.users > 0],
        key=lambda m: m.name,
    )
    check(len(char_materials) == 19, f"expected 19 textured Gladius materials, got {len(char_materials)}")
    for mat in char_materials:
        validate_material(mat, material_xml_cache)
    check(all(m.users > 0 for m in bpy.data.materials), f"unused materials: {[m.name for m in bpy.data.materials if m.users == 0]}")
    images = [i for i in bpy.data.images if i.source == "FILE"]
    check(len(images) == 57, f"expected exactly 57 original character texture images, got {len(images)}")
    check(all(i.packed_file is not None for i in images), f"unpacked file images: {[i.name for i in images if i.packed_file is None]}")
    check(all(i.size[0] > 0 and i.size[1] > 0 for i in images), "some images did not decode on reopen")
    check(all(i.colorspace_settings.name in ("sRGB", "Non-Color") for i in images), "unexpected image colorspace")
    nodes_groups = [g.name for g in bpy.data.node_groups if g.name.startswith("Gladius")]
    check(nodes_groups == ["Gladius Unit SIC"], f"expected a single shared 'Gladius Unit SIC' node group, got {nodes_groups}")

    # === Layout ===
    depsgraph = bpy.context.evaluated_depsgraph_get()
    depsgraph.update()
    cam = scene.camera
    boxes = {}
    for short, row_idx, fi, visible_meshes, assembly in units_for_layout:
        mins = Vector((math.inf, math.inf, math.inf))
        maxs = Vector((-math.inf, -math.inf, -math.inf))
        for obj in visible_meshes:
            eval_obj = obj.evaluated_get(depsgraph)
            mesh = eval_obj.to_mesh()
            try:
                for v in mesh.vertices:
                    p = eval_obj.matrix_world @ v.co
                    mins.x = min(mins.x, p.x); mins.y = min(mins.y, p.y); mins.z = min(mins.z, p.z)
                    maxs.x = max(maxs.x, p.x); maxs.y = max(maxs.y, p.y); maxs.z = max(maxs.z, p.z)
            finally:
                eval_obj.to_mesh_clear()
        boxes[short] = (mins, maxs)
        check(abs(mins.z) <= 1e-3, f"{short}: lowest point z={mins.z:.6f}, expected 0")
        check((maxs.x - mins.x) > 0.1 and (maxs.z - mins.z) > 0.1, f"{short}: degenerate bounds")
        # all corners inside camera frame
        for x in (mins.x, maxs.x):
            for y in (mins.y, maxs.y):
                for z in (mins.z, maxs.z):
                    co = world_to_camera_view(scene, cam, Vector((x, y, z)))
                    check(0.005 <= co.x <= 0.995 and 0.005 <= co.y <= 0.995,
                          f"{short}: bbox corner outside camera frame ({co.x:.3f},{co.y:.3f})")

    # Row ordering and gaps.
    ordered = sorted(boxes.items(), key=lambda kv: kv[1][0].x)
    check([k for k, _ in ordered] == [u[2]["short"] for u in expected_units], "left-to-right spatial order differs from configured order")
    row_gaps = []
    for (short_a, (amin_a, amax_a)), (short_b, (amin_b, amax_b)) in zip(ordered, ordered[1:]):
        gap = amin_b.x - amax_a.x
        row_gaps.append((short_a, short_b, gap))
        check(gap > 0.0, f"{short_a} -> {short_b}: overlapping/touching bounds (gap {gap:.3f})")
    if row_gaps:
        expected_min_gap = 0.38 * sorted((b[1].z - b[0].z) for b in boxes.values())[len(boxes) // 2]
        check(min(g for *_, g in row_gaps) >= expected_min_gap - 0.05,
              f"minimum row gap {min(g for *_, g in row_gaps):.3f} < expected base gap {expected_min_gap:.3f}")

    # Camera projection margins + PNG size.
    all_u = []
    all_v = []
    for mins, maxs in boxes.values():
        for x in (mins.x, maxs.x):
            for y in (mins.y, maxs.y):
                for z in (mins.z, maxs.z):
                    co = world_to_camera_view(scene, cam, Vector((x, y, z)))
                    all_u.append(co.x); all_v.append(co.y)
    check(min(all_u) >= 0.01 and max(all_u) <= 0.99, f"horizontal camera margins too small: {min(all_u):.3f}..{max(all_u):.3f}")
    check(min(all_v) >= 0.01 and max(all_v) <= 0.99, f"vertical camera margins too small: {min(all_v):.3f}..{max(all_v):.3f}")
    check(png_path.is_file(), f"render image not found: {png_path}")
    if png_path.is_file():
        with png_path.open("rb") as fh:
            header = fh.read(24)
        if header[:8] == b"\x89PNG\r\n\x1a\n":
            png_w, png_h = struct.unpack(">II", header[16:24])
            check((png_w, png_h) == (res_x, res_y), f"preview.png is {png_w}x{png_h}, expected {res_x}x{res_y}")
            check(png_path.stat().st_size > 100_000, "preview.png suspiciously small")
        else:
            check(False, "preview.png is not a PNG")

    # === Summary ===
    print(f"[verify] checks={CHECKS} failures={len(FAILURES)}")
    print(f"[verify] units={len(assemblies)} visible_unit_meshes={total_visible} hidden_unit_meshes={total_hidden_meshes} rigs_rest={rig_count}")
    print(f"[verify] character_materials={len(char_materials)} images={len(images)} actions={len(bpy.data.actions)}")
    print(f"[verify] render={res_x}x{res_y} camera={cam.name} ortho_scale={cam.data.ortho_scale:.3f}")
    print(f"[verify] camera uv: u=[{min(all_u):.3f},{max(all_u):.3f}] v=[{min(all_v):.3f},{max(all_v):.3f}]")
    for short in [u[2]["short"] for u in expected_units]:
        mins, maxs = boxes[short]
        print(f"[verify]   {short}: x=[{mins.x:.2f},{maxs.x:.2f}] z=[{mins.z:.2f},{maxs.z:.2f}] h={maxs.z - mins.z:.2f}")
    if FAILURES:
        print("[verify] FAILURES:")
        for failure in FAILURES:
            print("  -", failure)
        raise RuntimeError(f"Verification failed with {len(FAILURES)} error(s)")
    print("[verify] ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
