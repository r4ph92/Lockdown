import numpy as np, bpy, os

OUT = r"C:\Users\rapha\OneDrive\Bureau\tpFinal\SourceAssets\Textures\Lab"
N = 2048
_fx = np.fft.fftfreq(N) * N  # integer cycles per texture -> periodic
FX, FY = np.meshgrid(_fx, _fx)
U = (np.arange(N) + 0.5) / N
X, Y = np.meshgrid(U, U)  # row index = Y (row 0 = bottom in Blender images)


def ss(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def fbm(seed, beta=1.0, fmin=1.0, fmax=None, ax=1.0, ay=1.0, angle=0.0):
    """Periodic spectral noise, zero mean, unit std. ax/ay stretch frequency axes (anisotropy)."""
    rng = np.random.default_rng(seed)
    w = rng.standard_normal((N, N))
    F = np.fft.fft2(w)
    c, s = np.cos(angle), np.sin(angle)
    fx = (FX * c + FY * s) * ax
    fy = (-FX * s + FY * c) * ay
    r = np.sqrt(fx * fx + fy * fy)
    rr = np.sqrt(FX * FX + FY * FY)
    amp = np.where(r > 0, 1.0 / np.maximum(r, 1e-6) ** beta, 0.0)
    amp *= (rr >= fmin)
    if fmax is not None:
        amp *= np.exp(-(rr / fmax) ** 2)
    o = np.real(np.fft.ifft2(F * amp))
    o -= o.mean()
    return o / (o.std() + 1e-9)


def blur(a, sigma_px):
    g = np.exp(-2 * (np.pi ** 2) * (sigma_px ** 2) * ((FX / N) ** 2 + (FY / N) ** 2))
    return np.real(np.fft.ifft2(np.fft.fft2(a) * g))


def grid(n, offset_rows=False, ny=None):
    ny = ny or n
    ty = Y * ny
    iy = np.floor(ty).astype(int)
    tx = X * n + (0.5 * (iy % 2) if offset_rows else 0.0)
    ix = np.floor(tx).astype(int) % n
    return ix, iy % ny, tx - np.floor(tx), ty - np.floor(ty)


def normal_from_height(H, size_cm, strength=1.0):
    t = size_cm / N
    dx = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) / (2 * t) * strength
    dy = (np.roll(H, -1, 0) - np.roll(H, 1, 0)) / (2 * t) * strength
    n = np.stack([-dx, -dy, np.ones_like(H)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return n * 0.5 + 0.5  # OpenGL (+Y up / green up)


def ao_from_height(H, size_cm, radius_cm, k):
    s = radius_cm / size_cm * N
    a = blur(H, s) - H
    return np.clip(1.0 - np.clip(a, 0, None) * k, 0.0, 1.0)


def save(name, rgb):
    rgb = np.clip(rgb, 0, 1).astype(np.float32)
    img = bpy.data.images.get(name)
    if img is not None:
        bpy.data.images.remove(img)
    img = bpy.data.images.new(name, N, N, alpha=False, float_buffer=False)
    img.colorspace_settings.name = 'Non-Color'
    px = np.ones((N, N, 4), np.float32)
    px[..., :3] = rgb
    img.pixels.foreach_set(px.ravel())
    path = os.path.join(OUT, name + ".png")
    img.filepath_raw = path
    img.file_format = 'PNG'
    img.save()
    img.colorspace_settings.name = 'sRGB' if name.endswith('_BC') else 'Non-Color'
    return path


def write_set(name, bc, H, size_cm, rough, ao_extra=None, metal=None, nstrength=1.0, ao_r=1.0, ao_k=1.0):
    nm = normal_from_height(H, size_cm, nstrength)
    ao = ao_from_height(H, size_cm, ao_r, ao_k)
    if ao_extra is not None:
        ao = ao * ao_extra
    if metal is None:
        metal = np.zeros_like(H)
    orm = np.stack([ao, rough, metal], -1)
    out = [save(name + "_BC", bc), save(name + "_N", nm), save(name + "_ORM", orm)]
    print(name, "BC range", float(bc.min()), float(bc.max()), "mean", bc.reshape(-1, 3).mean(0),
          "R", float(rough.min()), float(rough.max()), "AO", float(ao.min()))
    return out


def col(c):
    return np.array(c, np.float32)[None, None, :]


def mix(a, b, t):
    return a * (1 - t[..., None]) + b * t[..., None]


# ---------------------------------------------------------------- 1. wall tile
def wall_tile():
    S = 150.0; n = 10; tcm = S / n
    ix, iy, fx, fy = grid(n)
    d = np.minimum(np.minimum(fx, 1 - fx), np.minimum(fy, 1 - fy)) * tcm  # cm to tile edge
    rng = np.random.default_rng(11)
    rv = rng.random((n, n, 4))
    pv = rv[iy, ix]
    grout = 1 - ss(0.12, 0.2, d)
    # height (cm): tile face 0.25 above grout, rounded edge
    face = ss(0.15, 0.7, d) * 0.25
    tilt = ((fx - 0.5) * (pv[..., 0] - 0.5) + (fy - 0.5) * (pv[..., 1] - 0.5)) * 0.04
    wav = fbm(1, 2.2, fmin=4) * 0.004
    gtex = fbm(2, 0.5, fmin=200) * 0.01
    H = face + (tilt + wav) * (1 - grout) + gtex * grout
    # colour
    g1 = fbm(3, 1.2, fmin=2)
    g2 = fbm(4, 0.8, fmin=30)
    tilec = col((0.70, 0.705, 0.68)) * (1 + 0.035 * (pv[..., 2:3] - 0.5))
    yel = (pv[..., 3] > 0.85).astype(float) * 0.5
    tilec = mix(tilec, col((0.68, 0.66, 0.58)), yel * 0.6)
    smud = ss(0.6, 2.2, g1) * 0.25
    tilec = mix(tilec, col((0.55, 0.54, 0.50)), smud)
    groutc = mix(col((0.42, 0.41, 0.38)), col((0.22, 0.21, 0.19)), ss(-0.8, 1.5, g2 + 0.6 * g1))
    edge_dirt = np.exp(-np.maximum(d - 0.15, 0) / 0.25) * (1 - grout) * 0.35 * ss(-1, 1, g2)
    tilec = mix(tilec, col((0.40, 0.39, 0.35)), edge_dirt)
    bc = mix(tilec, groutc, grout)
    rough = (0.10 + 0.08 * pv[..., 2] + 0.18 * smud + 0.08 * ss(-1, 2, fbm(5, 1.0, fmin=20)))
    rough = rough * (1 - grout) + 0.85 * grout
    rough = np.clip(rough + edge_dirt * 0.4, 0, 1)
    return write_set("T_LabWallTile", bc, H, S, rough, nstrength=1.0, ao_r=0.5, ao_k=4.0)


# ---------------------------------------------------------------- 2. painted block wall
def wall_paint():
    S = 200.0
    bw, bh = 40.0, 20.0
    ix, iy, fx, fy = grid(int(S / bw), offset_rows=True, ny=int(S / bh))
    dx = np.minimum(fx, 1 - fx) * bw
    dy = np.minimum(fy, 1 - fy) * bh
    d = np.minimum(dx, dy)
    joint = 1 - ss(0.35, 0.65, d)
    rng = np.random.default_rng(21)
    rv = rng.random((10, 5, 3))
    pv = rv[iy, ix]
    # height
    concave = -0.35 * (1 - ss(0.0, 0.6, d))
    bump = fbm(22, 1.6, fmin=3) * 0.03
    pits_n = fbm(23, 0.2, fmin=150)
    pits = -ss(2.2, 3.2, pits_n) * 0.08
    fine = fbm(24, 0.6, fmin=120) * 0.006
    blockdome = ((fx - 0.5) * (pv[..., 0] - 0.5) * 0.08)
    H = concave + bump + pits + fine + blockdome * (1 - joint)
    # colour
    base = col((0.57, 0.61, 0.56))
    lf = fbm(25, 1.6, fmin=1)
    bc = base * (1 + 0.035 * lf[..., None] + 0.02 * (pv[..., 1:2] - 0.5))
    # water streaks: vertically stretched noise (low freq in y)
    st = fbm(26, 1.0, fmin=2, ax=1.0, ay=8.0)
    stmask = ss(0.4, 2.0, st) * ss(-0.8, 0.8, fbm(27, 1.4, fmin=1))
    bc = mix(bc, col((0.47, 0.47, 0.39)), stmask * 0.7)
    # stains
    stain = ss(1.2, 2.4, fbm(28, 1.8, fmin=2))
    bc = mix(bc, col((0.50, 0.47, 0.38)), stain * 0.4)
    # scuffs (horizontal-ish streak marks)
    sc = ss(2.6, 3.6, fbm(29, 0.9, fmin=10, ax=4.0, ay=1.0)) * ss(0.3, 1.5, fbm(30, 1.5, fmin=2))
    bc = mix(bc, col((0.30, 0.30, 0.29)), sc * 0.6)
    # joints and pits slightly darker (dirt)
    bc = mix(bc, col((0.43, 0.46, 0.42)), joint * 0.35 + ss(2.4, 3.2, pits_n) * 0.4)
    rough = 0.62 + 0.06 * lf - 0.12 * stmask + 0.1 * stain + 0.05 * joint - 0.15 * sc
    return write_set("T_LabWallPaint", bc, H, S, np.clip(rough, 0, 1), nstrength=1.0, ao_r=1.0, ao_k=2.0)


# ---------------------------------------------------------------- 3. floor
def floor():
    S = 240.0; n = 4; tcm = S / n
    ix, iy, fx, fy = grid(n)
    d = np.minimum(np.minimum(fx, 1 - fx), np.minimum(fy, 1 - fy)) * tcm
    seam = 1 - ss(0.06, 0.16, d)
    rng = np.random.default_rng(31)
    pv = rng.random((n, n, 4))[iy, ix]
    # vinyl mottle (directional, alternating per tile like VCT)
    ang = np.where((ix + iy) % 2 == 0, 0.0, np.pi / 2)
    m0 = fbm(32, 0.9, fmin=20, ax=1.0, ay=3.0)
    m1 = fbm(33, 0.9, fmin=20, ax=3.0, ay=1.0)
    mott = np.where(ang == 0, m0, m1)
    speck = ss(2.4, 2.9, fbm(34, 0.1, fmin=300))
    base = col((0.40, 0.44, 0.40)) * (1 + 0.05 * (pv[..., 0:1] - 0.5))
    bc = base * (1 + 0.05 * mott[..., None])
    bc = mix(bc, col((0.55, 0.58, 0.54)), speck * 0.5)
    lf = fbm(35, 1.5, fmin=1)
    # dirt toward seams + low freq grime
    dn = fbm(36, 1.0, fmin=8)
    dirt = np.clip(np.exp(-d / 2.5) * (0.6 + 0.4 * ss(-1, 1, dn)) + 0.35 * ss(0.5, 2.5, lf), 0, 1)
    bc = mix(bc, col((0.24, 0.24, 0.21)), dirt * 0.55)
    # scuffs: thin elongated marks in a few directions
    sc = np.zeros((N, N))
    for k, a in enumerate((0.3, 1.2, 2.2, 2.8)):
        s = ss(3.4, 4.2, fbm(40 + k, 0.7, fmin=12, ax=1.0, ay=10.0, angle=a))
        sc = np.maximum(sc, s)
    sc *= ss(-0.2, 1.2, fbm(45, 1.4, fmin=2))
    bc = mix(bc, col((0.22, 0.22, 0.21)), sc * 0.3)
    # wear (lighter, smoother path)
    wear = ss(0.5, 2.0, fbm(46, 1.8, fmin=1))
    bc = mix(bc, col((0.48, 0.50, 0.47)), wear * 0.25)
    bc = mix(bc, col((0.12, 0.12, 0.11)), seam)
    # height
    H = -0.12 * seam + fbm(47, 2.0, fmin=3) * 0.02 + fbm(48, 0.5, fmin=200) * 0.002 \
        - sc * 0.01 + (np.minimum(d, 1.0) / 1.0) * 0.02
    rough = 0.42 + 0.06 * mott + 0.25 * dirt - 0.12 * wear + 0.12 * sc + 0.05 * (pv[..., 1] - 0.5)
    rough = np.clip(rough * (1 - seam) + 0.9 * seam, 0, 1)
    return write_set("T_LabFloor", bc, H, S, rough, nstrength=1.0, ao_r=0.4, ao_k=3.0)


# ---------------------------------------------------------------- 4. ceiling
def ceiling():
    S = 240.0; n = 4; tcm = S / n
    ix, iy, fx, fy = grid(n)
    d = np.minimum(np.minimum(fx, 1 - fx), np.minimum(fy, 1 - fy)) * tcm
    bar = 1 - ss(1.15, 1.3, d)  # 2.4cm T-bar flange
    rng = np.random.default_rng(51)
    pv = rng.random((n, n, 4))[iy, ix]
    # fissured acoustic surface
    fis = fbm(52, 0.4, fmin=60, ax=1.0, ay=2.5, angle=0.6)
    fis2 = fbm(53, 0.4, fmin=60, ax=2.5, ay=1.0, angle=0.3)
    fiss = np.maximum(ss(1.8, 2.6, fis), ss(1.9, 2.7, fis2))
    pin = ss(2.9, 3.3, fbm(54, 0.0, fmin=400))
    tile_h = -0.6 - fiss * 0.08 - pin * 0.08 + fbm(55, 0.6, fmin=150) * 0.006 + fbm(56, 2.0, fmin=2) * 0.02
    bar_h = 0.0 - (1 - ss(0.0, 0.25, d)) * 0.05  # flange edge
    H = bar * bar_h + (1 - bar) * tile_h
    tilec = col((0.66, 0.655, 0.62)) * (1 + 0.03 * (pv[..., 0:1] - 0.5))
    tilec = tilec * (1 - 0.25 * fiss[..., None] - 0.3 * pin[..., None])
    # stained tiles: two of 16
    stained = ((ix == 1) & (iy == 2)) | ((ix == 3) & (iy == 0))
    blob = fbm(57, 1.8, fmin=1) + fbm(58, 0.8, fmin=12) * 0.25
    cx, cy = (fx - 0.5), (fy - 0.5)
    rad = np.sqrt(cx * cx + cy * cy) * 2 + 0.25 * blob
    inner = 1 - ss(0.55, 0.75, rad)
    ring = np.exp(-((rad - 0.72) / 0.03) ** 2)
    stain = (inner * 0.35 + ring * 0.9) * stained
    tilec = mix(tilec, col((0.60, 0.53, 0.38)), np.clip(stain, 0, 1) * 0.6)
    tilec = mix(tilec, col((0.50, 0.49, 0.45)), ss(0.8, 2.5, fbm(59, 1.6, fmin=2)) * 0.3)
    # one slightly yellowed (aged) tile
    aged = ((ix == 0) & (iy == 1)).astype(float)
    tilec = mix(tilec, col((0.64, 0.60, 0.50)), aged * 0.3)
    barc = col((0.60, 0.605, 0.60)) * (1 + 0.03 * fbm(60, 1.0, fmin=10)[..., None])
    bc = mix(tilec, barc, bar)
    rough = np.clip((0.92 - 0.04 * stain) * (1 - bar) + 0.38 * bar, 0, 1)
    edge_ao = 1 - 0.35 * np.exp(-np.maximum(d - 1.25, 0) / 1.2) * (1 - bar)
    return write_set("T_LabCeiling", bc, H, S, rough, ao_extra=edge_ao, nstrength=1.0, ao_r=0.6, ao_k=1.5)


def make_material(name):
    mat = bpy.data.materials.get("M_" + name[2:]) or bpy.data.materials.new("M_" + name[2:])
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial'); out.location = (600, 0)
    bs = nt.nodes.new('ShaderNodeBsdfPrincipled'); bs.location = (300, 0)
    nt.links.new(bs.outputs[0], out.inputs[0])
    def tex(suffix, y, cs):
        p = os.path.join(OUT, name + suffix + ".png")
        img = bpy.data.images.get(name + suffix)
        if img is None:
            img = bpy.data.images.load(p, check_existing=True)
        img.reload()
        img.colorspace_settings.name = cs
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = img; t.location = (-500, y)
        return t
    bc = tex("_BC", 300, 'sRGB'); nm = tex("_N", -300, 'Non-Color'); orm = tex("_ORM", 0, 'Non-Color')
    nt.links.new(bc.outputs[0], bs.inputs['Base Color'])
    sep = nt.nodes.new('ShaderNodeSeparateColor'); sep.location = (-150, 0)
    nt.links.new(orm.outputs[0], sep.inputs[0])
    nt.links.new(sep.outputs[1], bs.inputs['Roughness'])
    nt.links.new(sep.outputs[2], bs.inputs['Metallic'])
    nmap = nt.nodes.new('ShaderNodeNormalMap'); nmap.location = (-150, -300)
    nt.links.new(nm.outputs[0], nmap.inputs['Color'])
    nt.links.new(nmap.outputs[0], bs.inputs['Normal'])
    return mat


def preview(name):
    sc = bpy.data.scenes["LabSurfaces"]
    ob = bpy.data.objects["LabPreviewPlane"]
    mat = make_material(name)
    ob.data.materials.clear(); ob.data.materials.append(mat)
    sc.render.filepath = os.path.join(OUT, name + "_preview.png")
    sc.render.image_settings.file_format = 'PNG'
    bpy.ops.render.render(write_still=True, scene=sc.name)
    return sc.render.filepath
