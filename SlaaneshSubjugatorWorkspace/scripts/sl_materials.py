"""Procedural PBR materials + painted-atlas overlay for the Slaanesh Subjugator."""
import bpy
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.dirname(HERE)
PAINT_ATLAS = os.path.join(WORKSPACE, "textures", "paint_atlas.png")
MATS = {}


def srgb(v):
    s = v / 255.0
    return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4


def col(r, g, b, a=1.0):
    return (srgb(r), srgb(g), srgb(b), a)


def setup_mat(name):
    old = bpy.data.materials.get(name)
    if old:
        bpy.data.materials.remove(old)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    out.location = (950, 0)
    bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
    bsdf.location = (600, 0)
    nt.links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
    return mat, nt, bsdf, out


def _noise(nt, loc, scale, detail=5.0, rough=0.55, distortion=0.0, vec=None):
    n = nt.nodes.new('ShaderNodeTexNoise')
    n.location = loc
    n.inputs['Scale'].default_value = scale
    n.inputs['Detail'].default_value = detail
    n.inputs['Roughness'].default_value = rough
    n.inputs['Distortion'].default_value = distortion
    if vec is not None:
        nt.links.new(vec, n.inputs['Vector'])
    return n


def _ramp(nt, loc, stops, input_socket=None, interp='LINEAR'):
    r = nt.nodes.new('ShaderNodeValToRGB')
    r.location = loc
    ramp = r.color_ramp
    ramp.interpolation = interp
    while len(ramp.elements) < len(stops):
        ramp.elements.new(0.5)
    for i, (pos, color) in enumerate(stops):
        e = ramp.elements[i]
        e.position = pos
        e.color = color
    if input_socket is not None:
        nt.links.new(input_socket, r.inputs['Fac'])
    return r


def _mixrgb(nt, loc, fac_socket, c1, c2, blend='MIX'):
    m = nt.nodes.new('ShaderNodeMixRGB')
    m.location = loc
    m.blend_type = blend
    if hasattr(fac_socket, 'name'):
        nt.links.new(fac_socket, m.inputs['Fac'])
    else:
        m.inputs['Fac'].default_value = fac_socket
    if hasattr(c1, 'name'):
        nt.links.new(c1, m.inputs['Color1'])
    else:
        m.inputs['Color1'].default_value = c1
    if hasattr(c2, 'name'):
        nt.links.new(c2, m.inputs['Color2'])
    else:
        m.inputs['Color2'].default_value = c2
    return m


def _maprange(nt, loc, socket, fmin, fmax, tmin, tmax):
    mr = nt.nodes.new('ShaderNodeMapRange')
    mr.location = loc
    mr.clamp = True
    nt.links.new(socket, mr.inputs['Value'])
    mr.inputs['From Min'].default_value = fmin
    mr.inputs['From Max'].default_value = fmax
    mr.inputs['To Min'].default_value = tmin
    mr.inputs['To Max'].default_value = tmax
    return mr


def _bump(nt, loc, height_socket, strength, distance, normal_out_socket):
    b = nt.nodes.new('ShaderNodeBump')
    b.location = loc
    b.inputs['Strength'].default_value = strength
    b.inputs['Distance'].default_value = distance
    nt.links.new(height_socket, b.inputs['Height'])
    nt.links.new(b.outputs['Normal'], normal_out_socket)
    return b


def add_paint_overlay(mat, atlas_path=PAINT_ATLAS):
    """Mix the painting in textures/paint_atlas.png over a material via its PaintUV layer."""
    if not os.path.exists(atlas_path):
        print("[MAT] paint atlas missing:", atlas_path)
        return mat
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    base_link = bsdf.inputs['Base Color'].links[0]
    original_source = base_link.from_socket
    nt.links.remove(base_link)
    img = bpy.data.images.load(atlas_path, check_existing=True)
    img.colorspace_settings.name = 'sRGB'
    tex = nt.nodes.new('ShaderNodeTexImage')
    tex.location = (100, 320)
    tex.image = img
    tex.extension = 'CLIP'
    tex.interpolation = 'Linear'
    uv = nt.nodes.new('ShaderNodeUVMap')
    uv.location = (-180, 360)
    uv.uv_map = 'PaintUV'
    nt.links.new(uv.outputs['UV'], tex.inputs['Vector'])
    mix = nt.nodes.new('ShaderNodeMixRGB')
    mix.location = (370, 280)
    mix.blend_type = 'MIX'
    nt.links.new(tex.outputs['Alpha'], mix.inputs['Fac'])
    nt.links.new(original_source, mix.inputs['Color1'])
    nt.links.new(tex.outputs['Color'], mix.inputs['Color2'])
    nt.links.new(mix.outputs['Color'], bsdf.inputs['Base Color'])
    # paint is a satin enamel coat: pull roughness toward 0.36 where paint lies
    rough_in = bsdf.inputs['Roughness']
    if rough_in.links:
        rsrc = rough_in.links[0].from_socket
        nt.links.remove(rough_in.links[0])
        rmix = nt.nodes.new('ShaderNodeMixRGB')
        rmix.location = (370, -60)
        rmix.blend_type = 'MIX'
        nt.links.new(tex.outputs['Alpha'], rmix.inputs['Fac'])
        nt.links.new(rsrc, rmix.inputs['Color1'])
        rmix.inputs['Color2'].default_value = (0.36, 0.36, 0.36, 1.0)
        nt.links.new(rmix.outputs['Color'], rough_in)
    else:
        val = rough_in.default_value
        rmix = nt.nodes.new('ShaderNodeMixRGB')
        rmix.location = (370, -60)
        rmix.blend_type = 'MIX'
        nt.links.new(tex.outputs['Alpha'], rmix.inputs['Fac'])
        rmix.inputs['Color1'].default_value = (val, val, val, 1.0)
        rmix.inputs['Color2'].default_value = (0.36, 0.36, 0.36, 1.0)
        nt.links.new(rmix.outputs['Color'], rough_in)
    # painted areas are matte enamel, not bare metal
    met_in = bsdf.inputs['Metallic']
    mmix = nt.nodes.new('ShaderNodeMixRGB')
    mmix.location = (360, -250)
    mmix.blend_type = 'MIX'
    nt.links.new(tex.outputs['Alpha'], mmix.inputs['Fac'])
    if met_in.links:
        msrc = met_in.links[0].from_socket
        nt.links.remove(met_in.links[0])
        nt.links.new(msrc, mmix.inputs['Color1'])
    else:
        mv = met_in.default_value
        mmix.inputs['Color1'].default_value = (mv, mv, mv, 1.0)
    mmix.inputs['Color2'].default_value = (0.05, 0.05, 0.05, 1.0)
    nt.links.new(mmix.outputs['Color'], met_in)
    return mat


def make_mottled(name, col_a, col_b, vein_col=None, vein_strength=0.0, vein_scale=6.0, vein_width=0.045,
                 noise_scale=2.2, detail=6.0, rough=0.55, distortion=0.5, rough_a=0.38, rough_b=0.62,
                 metallic=0.0, bump_strength=0.22, bump_dist=0.12, bump_scale=22.0, coat=0.0, coat_rough=0.15,
                 emission_col=None, emission_strength=0.0, specular=0.5, seed_offset=(0.0, 0.0, 0.0)):
    mat, nt, bsdf, out = setup_mat(name)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    tc.location = (-1350, 100)
    vec = tc.outputs['Object']
    if seed_offset != (0.0, 0.0, 0.0):
        mp = nt.nodes.new('ShaderNodeMapping')
        mp.location = (-1150, 100)
        mp.inputs['Location'].default_value = seed_offset
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
        vec = mp.outputs['Vector']
    n1 = _noise(nt, (-900, 260), noise_scale, detail, 0.58, distortion, vec)
    r1 = _ramp(nt, (-640, 280), [(0.28, col_a), (0.72, col_b)], n1.outputs['Fac'])
    base_socket = r1.outputs['Color']
    if vein_col is not None and vein_strength > 0:
        vor = nt.nodes.new('ShaderNodeTexVoronoi')
        vor.location = (-900, -60)
        vor.feature = 'DISTANCE_TO_EDGE'
        vor.inputs['Scale'].default_value = vein_scale
        vor.inputs['Randomness'].default_value = 0.85
        nt.links.new(vec, vor.inputs['Vector'])
        vr = _ramp(nt, (-660, -60), [(0.0, (1, 1, 1, 1)), (vein_width, (0, 0, 0, 1))], vor.outputs['Distance'])
        fac = nt.nodes.new('ShaderNodeMath')
        fac.operation = 'MULTIPLY'
        fac.location = (-410, 40)
        fac.inputs[1].default_value = vein_strength
        nt.links.new(vr.outputs['Color'], fac.inputs[0])
        mix = _mixrgb(nt, (-150, 220), fac.outputs['Value'], base_socket, vein_col, 'MIX')
        base_socket = mix.outputs['Color']
    nt.links.new(base_socket, bsdf.inputs['Base Color'])
    n2 = _noise(nt, (-900, -330), 7.5, 4.0, 0.5, 0.8, vec)
    mr = _maprange(nt, (-640, -330), n2.outputs['Fac'], 0.28, 0.72, rough_a, rough_b)
    nt.links.new(mr.outputs['Result'], bsdf.inputs['Roughness'])
    bsdf.inputs['Metallic'].default_value = metallic
    bsdf.inputs['Specular IOR Level'].default_value = specular
    if coat > 0:
        bsdf.inputs['Coat Weight'].default_value = coat
        bsdf.inputs['Coat Roughness'].default_value = coat_rough
    if emission_col is not None and emission_strength > 0:
        bsdf.inputs['Emission Color'].default_value = emission_col
        bsdf.inputs['Emission Strength'].default_value = emission_strength
    n3 = _noise(nt, (-900, -600), bump_scale, 5.0, 0.62, 0.4, vec)
    _bump(nt, (270, -380), n3.outputs['Fac'], bump_strength, bump_dist, bsdf.inputs['Normal'])
    return mat


def make_claw(name):
    mat, nt, bsdf, out = setup_mat(name)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    tc.location = (-1500, 100)
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    sep.location = (-1250, 260)
    nt.links.new(tc.outputs['Object'], sep.inputs['Vector'])
    mr = _maprange(nt, (-1040, 260), sep.outputs['Z'], 1.98, 4.72, 1.0, 0.0)
    n1 = _noise(nt, (-1250, -20), 2.8, 5.0, 0.6, 1.0, tc.outputs['Object'])
    n1m = _maprange(nt, (-1040, -20), n1.outputs['Fac'], 0.25, 0.75, -0.16, 0.16)
    add = nt.nodes.new('ShaderNodeMath')
    add.operation = 'ADD'
    add.use_clamp = True
    add.location = (-820, 200)
    nt.links.new(mr.outputs['Result'], add.inputs[0])
    nt.links.new(n1m.outputs['Result'], add.inputs[1])
    ramp = _ramp(nt, (-600, 240), [
        (0.00, col(18, 8, 34)),
        (0.30, col(50, 15, 82)),
        (0.55, col(106, 24, 124)),
        (0.75, col(172, 38, 140)),
        (0.92, col(222, 64, 154)),
        (1.00, col(248, 110, 192)),
    ], add.outputs['Value'])
    vor = nt.nodes.new('ShaderNodeTexVoronoi')
    vor.location = (-900, -300)
    vor.feature = 'DISTANCE_TO_EDGE'
    vor.inputs['Scale'].default_value = 4.2
    vor.inputs['Randomness'].default_value = 0.9
    nt.links.new(tc.outputs['Object'], vor.inputs['Vector'])
    vr = _ramp(nt, (-660, -300), [(0.0, (1, 1, 1, 1)), (0.06, (0, 0, 0, 1))], vor.outputs['Distance'])
    mix = _mixrgb(nt, (-150, 180), 0.30, ramp.outputs['Color'], col(20, 10, 34), 'MIX')
    mix2 = _mixrgb(nt, (200, 180), vr.outputs['Color'], ramp.outputs['Color'], mix.outputs['Color'], 'MIX')
    nt.links.new(mix2.outputs['Color'], bsdf.inputs['Base Color'])
    rn = _noise(nt, (-850, -560), 9.0, 4.0, 0.55, 0.5, tc.outputs['Object'])
    rmr = _maprange(nt, (-600, -560), rn.outputs['Fac'], 0.25, 0.75, 0.26, 0.42)
    nt.links.new(rmr.outputs['Result'], bsdf.inputs['Roughness'])
    bsdf.inputs['Metallic'].default_value = 0.0
    bsdf.inputs['Specular IOR Level'].default_value = 0.58
    bsdf.inputs['Coat Weight'].default_value = 0.32
    bsdf.inputs['Coat Roughness'].default_value = 0.12
    nb = _noise(nt, (-1250, -640), 30.0, 6.0, 0.6, 0.5, tc.outputs['Object'])
    _bump(nt, (270, -400), nb.outputs['Fac'], 0.24, 0.09, bsdf.inputs['Normal'])
    return mat


def make_eye(name):
    mat, nt, bsdf, out = setup_mat(name)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    tc.location = (-1100, 100)
    lw = nt.nodes.new('ShaderNodeLayerWeight')
    lw.location = (-900, 260)
    lw.inputs['Blend'].default_value = 0.35
    lwr = _ramp(nt, (-680, 260), [(0.0, col(52, 170, 240)), (0.55, col(26, 112, 208)), (1.0, col(7, 35, 98))], lw.outputs['Facing'])
    n = _noise(nt, (-880, -40), 3.0, 4.0, 0.5, 0.7, tc.outputs['Object'])
    nr = _ramp(nt, (-650, -40), [(0.35, col(68, 190, 246)), (0.68, col(24, 116, 212))], n.outputs['Fac'])
    mix = _mixrgb(nt, (-380, 180), 0.40, lwr.outputs['Color'], nr.outputs['Color'], 'MIX')
    nt.links.new(mix.outputs['Color'], bsdf.inputs['Base Color'])
    bsdf.inputs['Roughness'].default_value = 0.04
    bsdf.inputs['Metallic'].default_value = 0.0
    bsdf.inputs['Specular IOR Level'].default_value = 0.68
    bsdf.inputs['Coat Weight'].default_value = 0.85
    bsdf.inputs['Coat Roughness'].default_value = 0.025
    bsdf.inputs['Emission Color'].default_value = col(24, 102, 196)
    bsdf.inputs['Emission Strength'].default_value = 0.10
    nb = _noise(nt, (-880, -340), 24.0, 3.0, 0.5, 0.0, tc.outputs['Object'])
    _bump(nt, (270, -360), nb.outputs['Fac'], 0.05, 0.04, bsdf.inputs['Normal'])
    return mat


def make_metal(name, col_a, col_b, rough_a, rough_b, metallic=0.88, scratch_col=None, bump_strength=0.14):
    return make_mottled(name, col_a, col_b, vein_col=scratch_col, vein_strength=0.24 if scratch_col else 0.0,
                        vein_scale=11.0, vein_width=0.030, noise_scale=4.2, detail=5.0, rough=0.6, distortion=0.35,
                        rough_a=rough_a, rough_b=rough_b, metallic=metallic, bump_strength=bump_strength, bump_dist=0.06,
                        bump_scale=40.0, coat=0.0, coat_rough=0.15, specular=0.5)


def make_simple(name, base_color, rough, metallic=0.0, emission_col=None, emission_strength=0.0, coat=0.0, coat_rough=0.1):
    mat, nt, bsdf, out = setup_mat(name)
    bsdf.inputs['Base Color'].default_value = base_color
    bsdf.inputs['Roughness'].default_value = rough
    bsdf.inputs['Metallic'].default_value = metallic
    if emission_col is not None:
        bsdf.inputs['Emission Color'].default_value = emission_col
        bsdf.inputs['Emission Strength'].default_value = emission_strength
    if coat > 0:
        bsdf.inputs['Coat Weight'].default_value = coat
        bsdf.inputs['Coat Roughness'].default_value = coat_rough
    return mat


def build_all_materials():
    MATS.clear()
    # ---------- painted slate carapace (open shells, tail, club, thigh, shin)
    MATS['carapace_painted'] = make_mottled(
        'M_Carapace_Painted', col(20, 23, 35), col(66, 72, 96),
        vein_col=col(106, 100, 142), vein_strength=0.20, vein_scale=4.0, vein_width=0.020,
        noise_scale=1.55, detail=6.0, distortion=0.45, rough_a=0.42, rough_b=0.62,
        bump_strength=0.24, bump_dist=0.085, bump_scale=23.0, coat=0.14, coat_rough=0.30,
        seed_offset=(0.31, 0.17, 0.42))
    add_paint_overlay(MATS['carapace_painted'])
    MATS['carapace'] = make_mottled(
        'M_Carapace_Slate', col(22, 25, 38), col(72, 77, 102),
        vein_col=col(112, 106, 150), vein_strength=0.18, vein_scale=4.6, vein_width=0.020,
        noise_scale=1.7, detail=6.0, distortion=0.5, rough_a=0.42, rough_b=0.62,
        bump_strength=0.22, bump_dist=0.08, bump_scale=24.0, coat=0.14, coat_rough=0.30,
        seed_offset=(0.23, 0.71, 0.12))
    MATS['carapace_dark'] = make_mottled(
        'M_Carapace_Deep', col(12, 14, 23), col(42, 46, 66),
        vein_col=col(82, 74, 116), vein_strength=0.16, vein_scale=5.2, vein_width=0.018,
        noise_scale=2.1, detail=6.0, distortion=0.42, rough_a=0.46, rough_b=0.66,
        bump_strength=0.20, bump_dist=0.075, bump_scale=26.0, coat=0.12, coat_rough=0.32,
        seed_offset=(0.73, 0.29, 0.11))
    # ---------- pink armor for the beak (form piece; painted shins live in atlas)
    MATS['pink_armor'] = make_mottled(
        'M_Pink_Armor', col(118, 26, 84), col(220, 64, 144),
        vein_col=col(255, 124, 188), vein_strength=0.22, vein_scale=4.0, vein_width=0.045,
        noise_scale=1.9, detail=7.0, distortion=1.1, rough_a=0.32, rough_b=0.50,
        bump_strength=0.22, bump_dist=0.10, bump_scale=15.0, coat=0.24, coat_rough=0.24,
        seed_offset=(0.47, 0.08, 0.77))
    # ---------- metal (medium grey gunmetal, not black plastic)
    MATS['metal_dark'] = make_metal('M_Metal_Dark', col(48, 52, 66), col(102, 110, 130), 0.38, 0.56, 0.66,
                                    scratch_col=col(150, 158, 178), bump_strength=0.14)
    MATS['metal_mid'] = make_metal('M_Metal_Gunmetal', col(78, 84, 102), col(150, 158, 178), 0.28, 0.44, 0.76,
                                   scratch_col=col(204, 210, 224), bump_strength=0.12)
    MATS['metal_silver'] = make_metal('M_Metal_Silver', col(124, 132, 150), col(194, 202, 216), 0.23, 0.37, 0.84,
                                      scratch_col=col(240, 244, 250), bump_strength=0.10)
    MATS['metal_brass'] = make_metal('M_Metal_Brass', col(132, 98, 52), col(204, 160, 98), 0.30, 0.46, 0.82,
                                     scratch_col=col(236, 204, 144), bump_strength=0.10)
    MATS['metal_painted'] = make_metal('M_Metal_Painted', col(52, 58, 74), col(120, 128, 150), 0.34, 0.52, 0.72,
                                       scratch_col=col(168, 176, 196), bump_strength=0.12)
    add_paint_overlay(MATS['metal_painted'])
    MATS['rubber'] = make_mottled(
        'M_Rubber_Core', col(8, 9, 13), col(30, 31, 42), vein_col=col(62, 34, 84), vein_strength=0.16,
        vein_scale=8.0, vein_width=0.032, noise_scale=5.0, detail=5.0, distortion=0.4,
        rough_a=0.56, rough_b=0.80, bump_strength=0.20, bump_dist=0.07, bump_scale=32.0, specular=0.32,
        seed_offset=(0.61, 0.14, 0.37))
    MATS['underflesh'] = make_mottled(
        'M_Underflesh', col(18, 9, 24), col(52, 19, 56),
        vein_col=col(146, 36, 102), vein_strength=0.28, vein_scale=4.2, vein_width=0.050,
        noise_scale=3.0, detail=6.0, distortion=1.1, rough_a=0.42, rough_b=0.62,
        bump_strength=0.26, bump_dist=0.10, bump_scale=18.0, coat=0.12, coat_rough=0.30,
        seed_offset=(0.83, 0.44, 0.05))
    MATS['claw'] = make_claw('M_Claw_Chitin')
    MATS['teeth'] = make_mottled(
        'M_Claw_Teeth', col(150, 32, 104), col(232, 86, 166),
        vein_col=col(250, 150, 208), vein_strength=0.12, vein_scale=9.0, vein_width=0.03,
        noise_scale=4.0, detail=6.0, distortion=0.8, rough_a=0.22, rough_b=0.36,
        bump_strength=0.12, bump_dist=0.045, bump_scale=30.0, coat=0.34, coat_rough=0.10,
        seed_offset=(0.27, 0.63, 0.19))
    MATS['eye'] = make_eye('M_Eye_Cyan')
    MATS['eye_black'] = make_simple('M_Eye_Pupil', col(2, 3, 7), 0.10, metallic=0.0, coat=0.65, coat_rough=0.04)
    MATS['glow_pink'] = make_simple('M_Glow_Pink', col(255, 58, 158), 0.25, 0.0,
                                    emission_col=col(255, 40, 150), emission_strength=2.4, coat=0.2)
    MATS['glow_cyan'] = make_simple('M_Glow_Cyan', col(72, 210, 255), 0.2, 0.0,
                                    emission_col=col(34, 184, 255), emission_strength=2.2)
    return MATS
