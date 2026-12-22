"""Build the Gladius -> Blender preview scene (Blender 5.1).

Run from the repository root (or anywhere):
  blender.exe --factory-startup --background --python build_preview.py -- [--pilot] [--no-render]

Files are written only inside this directory:
  preview.blend, preview.png  (normal run)
  _pilot.blend, _pilot.png    (--pilot)

The script uses the installed Gladius Import 1.6.0 add-on module read-only for
mesh import, exact Unit.spv SIC material graph and team-color property. It does
not register/modify the add-on, the game data or Blender preferences.
"""
from __future__ import annotations

import math
import os
import sys
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path

# Keep Blender temp files (if any) inside the working folder when launched by the helper.
os.environ.setdefault("TEMP", str(Path(__file__).resolve().parent / "_tmp"))
os.environ.setdefault("TMP", str(Path(__file__).resolve().parent / "_tmp"))

import bpy
from mathutils import Vector

WORK_DIR = Path(__file__).resolve().parent
REPO_ROOT = WORK_DIR.parent
DATA_ROOT = Path(
    r"E:\SteamLibrary\steamapps\common\Warhammer 40000 Gladius - Relics of War\Data"
)
FACTION_MANAGER = DATA_ROOT / "World" / "Blueprints" / "FactionManager.xml"

# Row order: user's list. Each unit is one figure (squad sizes are not duplicated).
FACTIONS = [
    {
        "name": "Adepta Sororitas",
        "collection": "01_Adepta_Sororitas",
        "paint": "Underhive Ash",
        "units": [
            {"short": "Seraphim", "id": "SistersOfBattle/Seraphim", "ru": "Серафим"},
            {"short": "Imagifier", "id": "SistersOfBattle/Imagifier", "ru": "Икононосицы"},
        ],
    },
    {
        "name": "Adeptus Mechanicus",
        "collection": "02_Adeptus_Mechanicus",
        "paint": "Evil Sunz Scarlet",
        "units": [
            {
                "short": "TechPriestManipulus",
                "id": "AdeptusMechanicus/TechPriestManipulus",
                "ru": "Техножрец Манипулус",
            },
        ],
    },
    {
        "name": "Astra Militarum",
        "collection": "03_Astra_Militarum",
        "paint": "Deathworld Forest",
        "units": [
            {"short": "Guardsman", "id": "AstraMilitarum/Guardsman", "ru": "Гвардейцы"},
            {
                "short": "LordCommissar",
                "id": "AstraMilitarum/LordCommissar",
                "ru": "Комиссар",
            },
        ],
    },
    {
        "name": "Drukhari",
        "collection": "04_Drukhari",
        "paint": "Genestealer Purple",
        "units": [{"short": "Archon", "id": "Drukhari/Archon", "ru": "Архонт"}],
    },
    {
        "name": "Space Marines",
        "collection": "05_Space_Marines",
        "paint": "Altdorf Guard Blue",
        "units": [
            {
                "short": "TacticalSpaceMarine",
                "id": "SpaceMarines/TacticalSpaceMarine",
                "ru": "Тактическое отделение",
            },
        ],
    },
    {
        "name": "Chaos Space Marines",
        "collection": "06_Chaos_Space_Marines",
        "paint": "Doombull Brown",
        "units": [
            {
                "short": "KhorneBerzerker",
                "id": "ChaosSpaceMarines/KhorneBerzerker",
                "ru": "Берсерки Кхорна",
            },
        ],
    },
    {
        "name": "Necrons",
        "collection": "07_Necrons",
        "paint": "Warpstone Glow",
        "units": [{"short": "Lord", "id": "Necrons/Lord", "ru": "Лорд"}],
    },
    {
        "name": "Orks",
        "collection": "08_Orks",
        "paint": "Ryza Rust",
        "units": [{"short": "Warboss", "id": "Orks/Warboss", "ru": "Варбосс"}],
    },
    {
        "name": "T'au",
        "collection": "09_Tau",
        "paint": "Yriel Yellow",
        "units": [{"short": "Commander", "id": "Tau/Commander", "ru": "Командующий"}],
    },
    {
        "name": "Tyranids",
        "collection": "10_Tyranids",
        "paint": "Gorthor Brown",
        "units": [
            {"short": "TyranidPrime", "id": "Tyranids/TyranidPrime", "ru": "Тиранид Прайм"},
        ],
    },
    {
        "name": "Craftworld Eldar",
        "collection": "11_Craftworld_Eldar",
        "paint": "White Scar",
        "units": [{"short": "Autarch", "id": "Eldar/Autarch", "ru": "Автарх"}],
    },
]

PILOT_SHORTS = {"TechPriestManipulus", "Guardsman", "Seraphim", "Lord"}


def log(message: str) -> None:
    print(f"[preview] {message}", flush=True)


def load_paint_colors() -> dict[str, tuple[float, float, float]]:
    root = ET.parse(FACTION_MANAGER).getroot()
    colors: dict[str, tuple[float, float, float]] = {}
    for element in root.iter("color"):
        name = element.get("name")
        raw = element.get("value", "").split()
        if name and len(raw) == 3:
            colors[name] = tuple(float(value) for value in raw)
    return colors


def rgb_hex(rgb: tuple[float, float, float]) -> str:
    return "#" + "".join(f"{max(0, min(255, round(channel * 255))):02X}" for channel in rgb)


def validate_texture_paths(paths: dict[str, str], label: str) -> None:
    for role in ("diffuse", "normal", "sic"):
        path = paths.get(role, "")
        if not path or not os.path.isfile(path):
            raise RuntimeError(f"{label}: missing {role} texture: {path!r}")


def assign_material(ig, mesh_obj, paths: dict[str, str], material_name: str):
    """Create/reuse the add-on's engine-accurate material and bind it to the mesh."""
    validate_texture_paths(paths, material_name)
    errors: list[str] = []
    material_stem = os.path.basename(material_name.replace("\\", "/"))
    material = ig.create_gladius_material(paths, name_hint=material_stem, error_out=errors)
    if material is None:
        raise RuntimeError(f"Cannot create material for {material_name}: {errors}")
    for warning in errors:
        log(f"material warning ({material_name}): {warning}")
    mesh_obj.data.materials.clear()
    mesh_obj.data.materials.append(material)
    material["gladius_source_material"] = material_name
    material["gladius_sic_channels"] = (
        "R=specular highlight, G=glow/emission, B=team-colour mask, A=specular exponent/roughness"
    )
    for node in material.node_tree.nodes:
        if (
            node.type == "GROUP"
            and node.node_tree is not None
            and node.node_tree.get("gladius_node_group") == ig._UNIT_SIC_GROUP
        ):
            node.label = "Gladius SIC: R spec · G glow · B team · A gloss"
    return material


def move_collection_objects(source_coll, dest_coll, hidden: bool = False) -> list:
    """Move all objects out of one import component collection into the unit collection."""
    objects = list(source_coll.objects)
    for obj in objects:
        source_coll.objects.unlink(obj)
        dest_coll.objects.link(obj)
        if hidden:
            obj.hide_render = True
            obj.hide_viewport = True
            try:
                obj.hide_set(True)
            except RuntimeError:
                pass
    bpy.data.collections.remove(source_coll)
    return objects


def vector_attribute(element, name: str, default: tuple[float, float, float]):
    value = element.get(name)
    if not value:
        return default
    items = [float(item) for item in value.split()]
    if len(items) != 3 or not all(math.isfinite(item) for item in items):
        raise ValueError(f"Invalid {element.tag} {name}: {value}")
    if name == "scale" and 0.0 in items:
        raise ValueError(f"Zero {element.tag} scale: {value}")
    return tuple(items)


def enforce_rest_pose(rig) -> None:
    """Force one armature into the original rest/bind pose with no animation data."""
    if rig is None or rig.type != "ARMATURE":
        return
    if rig.animation_data is not None:
        rig.animation_data_clear()
    for pose_bone in rig.pose.bones:
        pose_bone.matrix_basis.identity()
    rig.data.pose_position = "REST"


def import_unit(ig, context, faction_cfg: dict, unit_cfg: dict, paint_rgb, faction_index: int, row_index: int):
    short = unit_cfg["short"]
    unit_id = unit_cfg["id"]
    source_unit = unit_id.split("/")[-1]
    xml_path = DATA_ROOT / "World" / "Units" / f"{unit_id}.xml"
    if not xml_path.is_file():
        raise RuntimeError(f"Unit XML not found: {xml_path}")
    roots = ig._source_roots_for_xml(str(xml_path), None)
    definition = ig._load_effective_unit_xml(str(xml_path), roots)

    model = next(
        (
            definition.find("model/" + tag)
            for tag in ("unit", "structureUnit", "webwayGate")
            if definition.find("model/" + tag) is not None
        ),
        None,
    )
    if model is None or not model.get("mesh") or not model.get("material"):
        raise RuntimeError(f"Unsupported unit XML: {xml_path}")
    model_position = vector_attribute(model, "position", (0.0, 0.0, 0.0))
    model_scale = vector_attribute(model, "scale", (1.0, 1.0, 1.0))

    components = []
    for weapon in definition.findall("./weapons/weapon"):
        for component in weapon.findall("./model/*"):
            mesh_name = component.get("mesh")
            material_name = component.get("material")
            if not mesh_name:
                continue
            if not material_name:
                raise RuntimeError(f"Weapon {weapon.get('name', '')} has a mesh but no material")
            part_scale = vector_attribute(component, "scale", (1.0, 1.0, 1.0))
            upgraded = bool(weapon.get("requiredUpgrade"))
            enabled = weapon.get("enabled", "1") != "0"
            variants = []
            if upgraded and component.get("unavailableMesh"):
                variants.append(
                    (
                        component.get("unavailableMesh"),
                        component.get("unavailableMaterial") or material_name,
                        True,
                        True,
                    )
                )
            variants.append((mesh_name, material_name, not upgraded and enabled, False))
            for part_mesh, part_material, visible, unavailable in variants:
                part_path = ig._resolve_asset(roots, "Video/Meshes", part_mesh, ".msh")
                if not os.path.isfile(part_path):
                    raise RuntimeError(f"Weapon mesh not found: {part_path}")
                components.append(
                    {
                        "weapon_name": weapon.get("name", ""),
                        "component": component,
                        "mesh_path": part_path,
                        "material_name": part_material,
                        "texture_paths": ig._texture_paths_for_material(roots, part_material),
                        "visible": visible,
                        "part_scale": part_scale,
                        "unavailable": unavailable,
                    }
                )

    body_mesh_path = ig._resolve_asset(roots, "Video/Meshes", model.get("mesh"), ".msh")
    if not os.path.isfile(body_mesh_path):
        raise RuntimeError(f"Body mesh not found: {body_mesh_path}")
    body_material_name = model.get("material")
    body_paths = ig._texture_paths_for_material(roots, body_material_name)
    validate_texture_paths(body_paths, body_material_name)

    faction_coll = bpy.data.collections[faction_cfg["collection"]]
    unit_coll = bpy.data.collections.new(short)
    faction_coll.children.link(unit_coll)
    import_id = uuid.uuid4().hex

    def report(level, message):
        text = " ".join(level) if isinstance(level, (set, list, tuple)) else str(level)
        log(f"{source_unit}: [{text}] {message}")

    body_coll, body_mesh, rig, bounds = ig._import_msh_component(
        context, body_mesh_path, scale=1.0, frame_viewport=False, report_fn=report
    )
    body_objects = move_collection_objects(body_coll, unit_coll, hidden=False)

    # Name the body objects clearly and keep the original add-on metadata.
    body_mesh.name = f"{short}_Body"
    if body_mesh.data is not None:
        body_mesh.data.name = f"{short}_BodyMesh"
    if rig is not None:
        rig.name = f"{short}_Rig"
        rig.data.name = f"{short}_Armature"
        rig.show_in_front = False

    ig._tag_gladius_component(body_mesh, rig, source_unit, import_id, paint_rgb)
    body_material = assign_material(ig, body_mesh, body_paths, body_material_name)

    assembly = bpy.data.objects.new(f"{short}_Assembly", None)
    model_root = bpy.data.objects.new(f"{short}_Model", None)
    for empty in (assembly, model_root):
        empty.empty_display_type = "PLAIN_AXES"
        empty.empty_display_size = 0.35
        unit_coll.objects.link(empty)
    model_root.parent = assembly
    model_root.location = model_position
    model_root.scale = model_scale
    (rig or body_mesh).parent = model_root
    ig._set_team_color([assembly, model_root], paint_rgb)

    enforce_rest_pose(rig)

    metadata = {
        "gladius_faction": faction_cfg["name"],
        "gladius_faction_index": faction_index,
        "gladius_unit_id": unit_id,
        "gladius_unit_ru": unit_cfg["ru"],
        "gladius_unit_row_index": row_index,
        "gladius_source_xml": str(xml_path),
        "gladius_data_root": str(DATA_ROOT),
        "gladius_team_paint": faction_cfg["paint"],
        "gladius_team_color_srgb": [float(value) for value in paint_rgb],
        "gladius_team_color_hex": rgb_hex(paint_rgb),
        "gladius_model_scale": [float(value) for value in model_scale],
        "gladius_pose": "T-pose (armature REST, no actions)",
    }
    for obj in (assembly, model_root, rig or body_mesh):
        for key, value in metadata.items():
            obj[key] = value

    # Bounds empties come from the add-on's MSH metadata; keep them hidden and out of layout.
    for bound in bounds:
        bound.hide_render = True
        bound.hide_viewport = True
        try:
            bound.hide_set(True)
        except RuntimeError:
            pass
    for obj in body_objects:
        obj["gladius_source_unit"] = source_unit
        obj["gladius_import_id"] = import_id

    visible_meshes = [body_mesh]
    all_objects = list(body_objects) + [assembly, model_root]
    hidden_objects = []
    materials = {body_material.name: body_material}
    weapon_info = []

    for comp in components:
        part_coll, part_mesh, part_rig, part_bounds = ig._import_msh_component(
            context, comp["mesh_path"], scale=1.0, frame_viewport=False, report_fn=report
        )
        moved = move_collection_objects(part_coll, unit_coll, hidden=not comp["visible"])
        if not comp["visible"]:
            hidden_objects.extend(moved)
        else:
            all_objects.extend(moved)

        orig_mesh_name = part_mesh.name
        label = f"{short}_{orig_mesh_name}"
        part_mesh.name = label
        if part_mesh.data is not None:
            part_mesh.data.name = f"{label}Mesh"
        if part_rig is not None:
            part_rig.name = f"{label}_Rig"
            part_rig.data.name = f"{label}_Armature"
            part_rig.show_in_front = False

        ig._tag_gladius_component(part_mesh, part_rig, source_unit, import_id, paint_rgb)
        part_material = assign_material(ig, part_mesh, comp["texture_paths"], comp["material_name"])
        materials[part_material.name] = part_material
        part_root = part_rig or part_mesh

        bone_name = comp["component"].get("bone")
        if bone_name:
            if rig is None:
                raise RuntimeError(f"{source_unit}: weapon needs bone {bone_name} but body has no rig")
            bone = next(
                (
                    item
                    for item in rig.data.bones
                    if item.get("gladius_source_name", item.name) == bone_name
                ),
                None,
            )
            if bone is None:
                raise RuntimeError(f"{source_unit}: attachment bone {bone_name} not found")
            ig._attach_to_bone_bind(part_root, rig, bone, comp["part_scale"])
        else:
            part_root.parent = model_root
            part_root.scale = comp["part_scale"]
        # Weapon rigs also stay in original rest/bind pose (including the hidden squig rig).
        enforce_rest_pose(part_rig)

        for obj in moved:
            obj["gladius_source_unit"] = source_unit
            obj["gladius_import_id"] = import_id
        for bound in part_bounds:
            bound.hide_render = True
            bound.hide_viewport = True
            try:
                bound.hide_set(True)
            except RuntimeError:
                pass

        if comp["visible"]:
            visible_meshes.append(part_mesh)
        weapon_info.append(
            {
                "object": part_mesh.name,
                "mesh": orig_mesh_name,
                "material": comp["material_name"],
                "bone": bone_name,
                "visible": comp["visible"],
                "unavailable": comp["unavailable"],
                "hide_render": bool(part_mesh.hide_render),
            }
        )

    return {
        "short": short,
        "unit_id": unit_id,
        "source_unit": source_unit,
        "faction": faction_cfg["name"],
        "faction_collection": faction_cfg["collection"],
        "unit_collection": unit_coll.name,
        "paint": faction_cfg["paint"],
        "paint_rgb": tuple(float(v) for v in paint_rgb),
        "assembly": assembly,
        "model_root": model_root,
        "rig": rig,
        "body_mesh": body_mesh,
        "visible_meshes": visible_meshes,
        "hidden_objects": hidden_objects,
        "all_objects": all_objects,
        "materials": materials,
        "weapons": weapon_info,
        "model_scale": model_scale,
        "import_id": import_id,
        "row_index": row_index,
        "faction_index": faction_index,
    }


def world_bbox(objects):
    depsgraph = bpy.context.evaluated_depsgraph_get()
    depsgraph.update()
    mins = Vector((math.inf, math.inf, math.inf))
    maxs = Vector((-math.inf, -math.inf, -math.inf))
    count = 0
    for obj in objects:
        if obj is None or obj.type != "MESH":
            continue
        if obj.hide_render:
            continue
        eval_obj = obj.evaluated_get(depsgraph)
        mesh = eval_obj.to_mesh()
        matrix = eval_obj.matrix_world
        try:
            for vertex in mesh.vertices:
                point = matrix @ vertex.co
                mins.x = min(mins.x, point.x)
                mins.y = min(mins.y, point.y)
                mins.z = min(mins.z, point.z)
                maxs.x = max(maxs.x, point.x)
                maxs.y = max(maxs.y, point.y)
                maxs.z = max(maxs.z, point.z)
                count += 1
        finally:
            eval_obj.to_mesh_clear()
    if count == 0:
        raise RuntimeError("No vertices in bounding box calculation")
    return mins, maxs


def layout_units(units):
    """Face units toward camera (-Y), feet on Z=0, single row along X, centered on X=0."""
    # Gladius +X is model forward. Rotate -90 deg around Z so every model faces -Y (camera side).
    for unit in units:
        unit["assembly"].rotation_euler = (0.0, 0.0, math.radians(-90.0))
    bpy.context.view_layer.update()

    for unit in units:
        mins, maxs = world_bbox(unit["visible_meshes"])
        unit["bounds_local"] = (mins.copy(), maxs.copy())
        unit["width"] = maxs.x - mins.x
        unit["depth"] = maxs.y - mins.y
        unit["height"] = maxs.z - mins.z

    heights = sorted(unit["height"] for unit in units)
    median_height = heights[len(heights) // 2]
    base_gap = 0.38 * median_height
    faction_gap = 1.75 * base_gap

    cursor = 0.0
    placements = []
    previous_faction = None
    for unit in units:
        if previous_faction is not None:
            cursor += base_gap if unit["faction"] == previous_faction else faction_gap
        placements.append((unit, cursor, cursor + unit["width"]))
        cursor += unit["width"]
        previous_faction = unit["faction"]
    total_width = cursor
    offset_x = -total_width / 2.0
    for row_index, (unit, left, right) in enumerate(placements):
        center = offset_x + (left + right) / 2.0
        mins, maxs = unit["bounds_local"]
        dx = center - (mins.x + maxs.x) / 2.0
        dy = -(mins.y + maxs.y) / 2.0
        dz = -mins.z
        unit["assembly"].location = (dx, dy, dz)
        bpy.context.view_layer.update()
        world_mins, world_maxs = world_bbox(unit["visible_meshes"])
        unit["world_bounds"] = (world_mins.copy(), world_maxs.copy())
        unit["slot_center_x"] = center
        unit["assembly"]["gladius_slot_center_x"] = float(center)
        unit["assembly"]["gladius_slot_left_x"] = float(offset_x + left)
        unit["assembly"]["gladius_slot_right_x"] = float(offset_x + right)
        unit["assembly"]["gladius_row_index"] = row_index

    max_height = max(unit["world_bounds"][1].z for unit in units)
    min_z = min(unit["world_bounds"][0].z for unit in units)
    return {
        "total_width": total_width,
        "max_height": max_height,
        "min_z": min_z,
        "min_x": offset_x,
        "max_x": offset_x + total_width,
        "median_height": median_height,
        "base_gap": base_gap,
        "faction_gap": faction_gap,
    }


def make_cyclorama(collection, width, front_y, back_start_y, radius, wall_height, material, segments=24):
    profile = [(front_y, 0.0), (back_start_y, 0.0)]
    for index in range(1, segments + 1):
        angle = (math.pi / 2.0) * index / segments
        profile.append((back_start_y + radius * math.sin(angle), radius * (1.0 - math.cos(angle))))
    profile.append((back_start_y + radius, wall_height))
    n = len(profile)
    vertices = []
    for x in (-width / 2.0, width / 2.0):
        for y, z in profile:
            vertices.append((x, y, z))
    faces = []
    for index in range(n - 1):
        a = index
        b = index + 1
        d = n + index
        c = n + index + 1
        faces.append((a, d, c, b))
    mesh = bpy.data.meshes.new("Studio_Cyclorama_Mesh")
    mesh.from_pydata(vertices, [], faces)
    mesh.materials.append(material)
    for polygon in mesh.polygons:
        polygon.use_smooth = True
    obj = bpy.data.objects.new("Studio_Cyclorama", mesh)
    collection.objects.link(obj)
    return obj


def look_at_rotation(direction: Vector):
    return Vector(direction).normalized().to_track_quat("-Z", "Y").to_euler()


def add_sun(collection, name, travel_dir, energy, color, angle_deg, shadow=True):
    data = bpy.data.lights.new(name + "_Data", type="SUN")
    data.energy = energy
    data.color = color
    data.angle = math.radians(angle_deg)
    data.use_shadow = shadow
    obj = bpy.data.objects.new(name, data)
    collection.objects.link(obj)
    obj.rotation_euler = look_at_rotation(Vector(travel_dir))
    return obj


def build_studio(scene, studio_coll, layout: dict):
    total_width = layout["total_width"]
    max_height = max(layout["max_height"], 1e-3)
    max_depth = max(unit["depth"] for unit in layout["units"])
    max_width = max(unit["width"] for unit in layout["units"])

    # --- World ambient ---
    world = bpy.data.worlds.new("Studio_World")
    world.use_nodes = True
    bg = next(node for node in world.node_tree.nodes if node.type == "BACKGROUND")
    bg.inputs["Color"].default_value = (0.012, 0.016, 0.024, 1.0)
    bg.inputs["Strength"].default_value = 0.25
    scene.world = world

    # --- Cyclorama floor + curved backdrop ---
    backdrop_mat = bpy.data.materials.new("Studio_Cyclorama_Material")
    backdrop_mat.use_nodes = True
    bsdf = next(node for node in backdrop_mat.node_tree.nodes if node.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (0.020, 0.025, 0.034, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.50
    bsdf.inputs["Specular IOR Level"].default_value = 0.22
    bsdf.inputs["Metallic"].default_value = 0.0

    camera_distance = 4.0 * max_height + max_depth + 2.0
    front_y = -camera_distance - 2.5 * max_height - 2.0
    back_start_y = max_depth * 0.85 + 1.7 * max_height
    radius = max(1.0 * max_height, 1.0)
    wall_height = max(5.0 * max_height + 2.0, 6.0)
    cyc_width = max(total_width * 1.45 + 6.0 * max_height, 12.0)
    make_cyclorama(
        studio_coll,
        cyc_width,
        front_y,
        back_start_y,
        radius,
        wall_height,
        backdrop_mat,
        segments=32,
    )

    # --- Orthographic front camera, automatic panorama framing ---
    margin_x = 0.045
    margin_bottom = 0.07
    margin_top = 0.11
    req_w = total_width * (1.0 + 2.0 * margin_x)
    view_bottom = -margin_bottom * max_height
    view_top = max_height * (1.0 + margin_top)
    view_h = view_top - view_bottom
    view_center_z = (view_top + view_bottom) / 2.0
    target_h = 1024
    needed_aspect = req_w / view_h
    width_px = max(4096, int(math.ceil(target_h * needed_aspect / 128.0)) * 128)
    height_px = target_h
    aspect = width_px / height_px
    ortho_scale = max(req_w, view_h * aspect)
    # If ortho_scale had to grow, vertical span stays view_h only when aspect > needed_aspect.
    cam_data = bpy.data.cameras.new("Studio_Camera_Data")
    cam_data.type = "ORTHO"
    cam_data.ortho_scale = ortho_scale
    cam_data.clip_start = 0.05
    cam_data.clip_end = camera_distance + 20.0 * max_height + 100.0
    cam_obj = bpy.data.objects.new("Studio_Camera", cam_data)
    studio_coll.objects.link(cam_obj)
    # Slightly elevated orthographic camera looking 4 deg down so the floor and contact
    # shadows are visible; without the tilt the floor plane is invisible edge-on.
    camera_tilt = math.radians(4.0)
    cam_obj.location = (
        0.0,
        -camera_distance,
        view_center_z + camera_distance * math.tan(camera_tilt),
    )
    cam_obj.rotation_euler = look_at_rotation(Vector((0.0, 0.0, view_center_z)) - cam_obj.location)
    scene.camera = cam_obj

    scene.render.resolution_x = width_px
    scene.render.resolution_y = height_px
    scene.render.resolution_percentage = 100
    scene.render.pixel_aspect_x = 1.0
    scene.render.pixel_aspect_y = 1.0

    # --- Lighting: directional key/fill/rim so an arbitrarily wide row gets even light ---
    add_sun(
        studio_coll,
        "Light_Key",
        travel_dir=(0.40, 1.0, -0.95),
        energy=2.8,
        color=(1.0, 0.955, 0.89),
        angle_deg=10.0,
        shadow=True,
    )
    add_sun(
        studio_coll,
        "Light_Fill",
        travel_dir=(-0.75, 0.85, -0.35),
        energy=0.9,
        color=(0.72, 0.83, 1.0),
        angle_deg=28.0,
        shadow=False,
    )
    add_sun(
        studio_coll,
        "Light_Rim_Right",
        travel_dir=(-0.35, -0.95, -0.55),
        energy=2.0,
        color=(0.78, 0.88, 1.0),
        angle_deg=10.0,
        shadow=False,
    )
    add_sun(
        studio_coll,
        "Light_Rim_Left",
        travel_dir=(0.45, -0.9, -0.4),
        energy=1.0,
        color=(1.0, 0.82, 0.68),
        angle_deg=14.0,
        shadow=False,
    )
    # Soft top/front area light gives material sheen and gentle frontal modelling.
    area_data = bpy.data.lights.new("Light_TopSoft_Data", type="AREA")
    area_data.shape = "RECTANGLE"
    area_data.size = max(total_width * 0.55, 4.0 * max_height)
    area_data.size_y = max(2.0 * max_height, 2.0)
    # Power for a broad soft source (~0.55 W/m^2 at the row after inverse-square falloff).
    area_data.energy = 18.0 * (max_height ** 2)
    area_data.color = (1.0, 0.97, 0.93)
    area_obj = bpy.data.objects.new("Light_TopSoft", area_data)
    studio_coll.objects.link(area_obj)
    area_obj.location = (0.0, -1.5 * max_height, 3.2 * max_height)
    area_obj.rotation_euler = look_at_rotation(
        Vector((0.0, 0.0, 0.40 * max_height)) - area_obj.location
    )

    # --- Render settings ---
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.film_transparent = False
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.color_depth = "8"
    scene.render.image_settings.compression = 20
    scene.eevee.taa_render_samples = 64
    try:
        scene.eevee.use_shadows = True
    except Exception:
        pass
    try:
        scene.eevee.use_raytracing = True
        scene.eevee.use_fast_gi = True
    except Exception:
        pass
    scene.view_settings.view_transform = "AgX"
    for look in ("AgX - Medium High Contrast", "Medium High Contrast"):
        try:
            scene.view_settings.look = look
            break
        except TypeError:
            continue
    scene.view_settings.exposure = 0.0
    scene.view_settings.gamma = 1.0

    # Frame check: all visible unit points must project inside the camera with margins.
    from bpy_extras.object_utils import world_to_camera_view

    bpy.context.view_layer.update()
    min_u = min_v = math.inf
    max_u = max_v = -math.inf
    for unit in layout["units"]:
        mins, maxs = unit["world_bounds"]
        for x in (mins.x, maxs.x):
            for y in (mins.y, maxs.y):
                for z in (mins.z, maxs.z):
                    co = world_to_camera_view(scene, cam_obj, Vector((x, y, z)))
                    min_u, max_u = min(min_u, co.x), max(max_u, co.x)
                    min_v, max_v = min(min_v, co.y), max(max_v, co.y)
    log(
        "camera framing: "
        f"{width_px}x{height_px} ortho_scale={ortho_scale:.3f} "
        f"u=[{min_u:.3f},{max_u:.3f}] v=[{min_v:.3f},{max_v:.3f}]"
    )
    if min_u < 0.005 or max_u > 0.995 or min_v < 0.005 or max_v > 0.995:
        raise RuntimeError("Camera does not contain the full row with margins")

    return {
        "camera": cam_obj,
        "resolution": (width_px, height_px),
        "ortho_scale": ortho_scale,
        "view_bounds": (min_u, max_u, min_v, max_v),
        "cyclorama": cyc_width,
        "lights": [obj.name for obj in studio_coll.objects if obj.type == "LIGHT"],
    }


def pack_images():
    packed = 0
    missing = []
    for image in bpy.data.images:
        if image.source != "FILE":
            continue
        if image.size[0] <= 0 or image.size[1] <= 0:
            missing.append(image.name)
            continue
        if image.packed_file is None:
            image.pack()
            packed += 1
    if missing:
        raise RuntimeError(f"Textures failed to decode: {missing}")
    return packed


def print_summary(units, layout, studio, output_blend: Path, output_png: Path):
    log(f"units={len(units)}")
    for unit in units:
        mins, maxs = unit["world_bounds"]
        log(
            f"  {unit['row_index']:02d} {unit['faction']} / {unit['short']}: "
            f"meshes={len(unit['visible_meshes'])} hidden={len(unit['hidden_objects'])} "
            f"width={unit['width']:.3f} height={unit['height']:.3f} "
            f"x=[{mins.x:.3f},{maxs.x:.3f}] z=[{mins.z:.3f},{maxs.z:.3f}] "
            f"paint={unit['paint']} {rgb_hex(unit['paint_rgb'])} "
            f"mats={sorted(unit['materials'])}"
        )
    log(
        f"row: width={layout['total_width']:.3f} max_height={layout['max_height']:.3f} "
        f"gap={layout['base_gap']:.3f} faction_gap={layout['faction_gap']:.3f}"
    )
    log(
        f"studio: {studio['resolution'][0]}x{studio['resolution'][1]} "
        f"ortho={studio['ortho_scale']:.3f} cyclorama_width={studio['cyclorama']:.3f}"
    )
    log(f"materials={len(bpy.data.materials)} images={len(bpy.data.images)} collections={len(bpy.data.collections)}")
    log(f"saved blend={output_blend}")
    log(f"render target={output_png}")


def main():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    pilot = "--pilot" in argv
    no_render = "--no-render" in argv
    if pilot:
        output_blend = WORK_DIR / "_pilot.blend"
        output_png = WORK_DIR / "_pilot.png"
    else:
        output_blend = WORK_DIR / "preview.blend"
        output_png = WORK_DIR / "preview.png"

    log(f"Blender {bpy.app.version_string}; mode={'pilot' if pilot else 'full'}; data={DATA_ROOT}")
    if not DATA_ROOT.is_dir():
        raise RuntimeError(f"Gladius Data folder not found: {DATA_ROOT}")

    if not bpy.app.background:
        raise RuntimeError("Run this script in Blender background mode (it rebuilds a clean scene).")

    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = "Preview"
    context = bpy.context

    import import_gladius as ig

    log(f"import_gladius version={ig.bl_info.get('version')} module={ig.__file__}")
    paint_colors = load_paint_colors()

    studio_coll = bpy.data.collections.new("00_Studio")
    scene.collection.children.link(studio_coll)
    units_root = bpy.data.collections.new("01_Units")
    scene.collection.children.link(units_root)

    faction_collections = {}
    for faction in FACTIONS:
        coll = bpy.data.collections.new(faction["collection"])
        units_root.children.link(coll)
        faction_collections[faction["name"]] = coll

    units = []
    row_index = 0
    for faction_index, faction_cfg in enumerate(FACTIONS):
        paint = faction_cfg["paint"]
        if paint not in paint_colors:
            raise RuntimeError(f"Paint colour not found in FactionManager.xml: {paint}")
        paint_rgb = paint_colors[paint]
        for unit_cfg in faction_cfg["units"]:
            if pilot and unit_cfg["short"] not in PILOT_SHORTS:
                continue
            log(
                f"importing {faction_cfg['name']} / {unit_cfg['short']} "
                f"({unit_cfg['id']}) paint={paint} {paint_rgb} {rgb_hex(paint_rgb)}"
            )
            unit = import_unit(
                ig, context, faction_cfg, unit_cfg, paint_rgb, faction_index, row_index
            )
            units.append(unit)
            row_index += 1

    # Every armature in the scene (body, visible weapon rigs and hidden squig rig) must be REST.
    all_armatures = [obj for obj in bpy.data.objects if obj.type == "ARMATURE"]
    for armature_obj in all_armatures:
        enforce_rest_pose(armature_obj)
    non_rest = [obj.name for obj in all_armatures if obj.data.pose_position != "REST"]
    if non_rest:
        raise RuntimeError(f"Armatures not in REST pose: {non_rest}")
    log(f"armatures_in_rest={len(all_armatures)}")

    # Drop zero-user fallback materials created by the mesh importer.
    for material in list(bpy.data.materials):
        if material.users == 0:
            bpy.data.materials.remove(material)

    layout = layout_units(units)
    layout["units"] = units
    studio = build_studio(scene, studio_coll, layout)

    # --- Scene metadata for easy inspection ---
    scene["gladius_preview"] = "Gladius -> Blender lineup preview"
    scene["gladius_data_root"] = str(DATA_ROOT)
    scene["gladius_units"] = len(units)
    scene["gladius_row_width"] = float(layout["total_width"])
    scene["gladius_max_height"] = float(layout["max_height"])
    scene["gladius_render_resolution"] = f"{studio['resolution'][0]}x{studio['resolution'][1]}"
    scene["gladius_pose"] = "T-pose (armature REST, no actions)"
    scene["gladius_sic_channels"] = (
        "R=specular highlight, G=glow/emission, B=team-colour mask, A=specular exponent/roughness"
    )
    if scene.world is not None:
        scene.world["studio_note"] = "Neutral dark studio cyclorama, sun key/fill/rim + soft top area"

    packed = pack_images()
    log(f"packed_images={packed} (already packed or generated: {sum(1 for i in bpy.data.images if i.source == 'FILE') - packed})")

    # Save before rendering: the .blend itself must contain the final scene and packed textures.
    scene.render.filepath = str(output_png)
    bpy.ops.wm.save_as_mainfile(filepath=str(output_blend))
    print_summary(units, layout, studio, output_blend, output_png)

    if not no_render:
        if pilot:
            scene.eevee.taa_render_samples = min(scene.eevee.taa_render_samples, 32)
        log("rendering...")
        bpy.ops.render.render(write_still=True)
        log(f"render done: {output_png}")


if __name__ == "__main__":
    main()
