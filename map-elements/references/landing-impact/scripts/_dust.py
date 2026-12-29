"""Default straight-alpha dust style, adapted from the approved v2 renderer."""

import math
from dataclasses import dataclass

import numpy as np
from PIL import Image, ImageColor
from scipy import ndimage

CANVAS_SIZE = 2048
ELEMENT_BOX_SIZE = 1024
REFERENCE_FPS = 60
FRAME_COUNT = 48
SEED = 61205
FOOTPRINT_ALPHA_THRESHOLD = 16
OUTLINE_SMOOTHING = 4.0
EMITTER_SPACING_JITTER = 0.42
EMITTER_TANGENT_SPAN = 9.0
EMITTER_INSET = (0.0, 60.0)
SOFT_PUFF_COUNT = 104
DENSE_PUFF_COUNT = 96
SOFT_RADIUS = (66.0, 90.0)
DENSE_RADIUS = (45.0, 69.0)
SOFT_ALPHA = (0.30, 0.50)
DENSE_ALPHA = (0.60, 0.85)
SOFT_TRAVEL = (0.42, 0.49), (0.14, 0.24)
DENSE_TRAVEL = (0.13, 0.28), (0.08, 0.20)
INSET_SPEED_LOSS = 0.35
LONG_SIDE_SPREAD = 1.12
PUFF_RADIUS_GROWTH = (2.5, 3.5)
PUFF_VERTICAL_COMPRESSION = 0.33
PUFF_GAUSSIAN = (2.5, 3.35)
PUFF_SUPPORT = (0.98, 1.34)
PUFF_CROSS_TRAVEL = (-20.0, 20.0)
PUFF_EASE_EXPONENT = 2.5
PUFF_TRAVEL_END = 30.0
PUFF_GROWTH_END = 43.0
PUFF_DELAY = (-0.65, 0.9)
MAX_CLOUD_ALPHA = 0.85
PUFF_CORE = "#E3D0AC"
PUFF_LIGHT = "#F1E4C8"
PUFF_SHADE = "#BFA275"
SHADE_STRENGTH = 0.98
SHADE_NOISE = 1.35
SHADE_DIRECTION = 0.79
FADE_IN_END = 3
FADE_OUT_START = 18
FADE_OUT_END = FRAME_COUNT - 1
OUTER_FADE_LEAD = 5.0
INNER_FADE_DELAY = 3.0
OUTER_FADE_DISTANCE = 175.0
FOOTPRINT_PROTECT_START = 3
FOOTPRINT_PROTECT_FULL = 6
FOOTPRINT_ALPHA_LIMIT = 0.25
FOOTPRINT_EDGE_FEATHER = 13.0

CLOUD_SCALE = 2
NOISE_SIZE = 65
NOISE_LATTICES = (7, 13, 25)
NOISE_WEIGHTS = (0.57, 0.29, 0.14)
NOISE_EXTENT = 2.0
NOISE_DRIFT = 0.31
WARP_STRENGTH = 0.68
EDGE_IRREGULARITY = 0.39
DENSITY_VARIATION = 0.34

DEBRIS_COUNT = 23
DEBRIS_END = 12
DEBRIS_SIZE = (2, 5)
DEBRIS_DELAY = (-0.1, 2.5)
DEBRIS_TRAVEL = (80.0, 245.0)
DEBRIS_COLOR = "#6B5232"
DEBRIS_CROSS_TRAVEL = (-45, 45)
DEBRIS_ALPHA = (0.74, 0.96)
DEBRIS_EASE_EXPONENT = 1.8
DEBRIS_FADE_START = 0.25

RING_END = 12
RING_EASE_EXPONENT = 2
RING_SUPPORT_SIGMAS = 4.0
RING_ALPHA = 0.35
RING_SCALE = (1.02, 1.66)
RING_SIGMA = (2.0, 4.6)
RING_COLOR = "#E9D8B8"


@dataclass(frozen=True)
class Puff:
    origin: np.ndarray
    travel: np.ndarray
    radius: float
    opacity: float
    delay: float
    growth: float
    gaussian: float
    drift: np.ndarray
    noise: np.ndarray


@dataclass(frozen=True)
class Speck:
    origin: np.ndarray
    travel: np.ndarray
    diameter: int
    delay: float
    opacity: float


def smoothstep(start, end, value):
    fraction = np.clip((value - start) / (end - start), 0.0, 1.0)
    return fraction * fraction * (3.0 - 2.0 * fraction)


def rgb(color):
    return np.array(ImageColor.getrgb(color), dtype=np.float32) / 255.0


def load_footprint(element_png):
    """Fit the entire texture in the central half of the dust canvas."""
    with Image.open(element_png, formats=["PNG"]) as source:
        alpha = source.convert("RGBA")
        scale = ELEMENT_BOX_SIZE / max(alpha.size)
        size = tuple(max(1, round(dimension * scale)) for dimension in alpha.size)
        alpha = alpha.resize(size, Image.Resampling.LANCZOS).getchannel("A")
    placed = Image.new("L", (CANVAS_SIZE, CANVAS_SIZE))
    offset = tuple((CANVAS_SIZE - dimension) // 2 for dimension in size)
    placed.paste(alpha, offset)
    footprint = np.asarray(placed) >= FOOTPRINT_ALPHA_THRESHOLD
    if not footprint.any():
        raise ValueError(f"No visible alpha footprint in {element_png}")
    return footprint


def footprint_outline(footprint):
    """Trace the outer profiles across the footprint, spanning gaps between parts."""
    yy, xx = np.nonzero(footprint)
    center = np.array([(xx.min() + xx.max()) / 2, (yy.min() + yy.max()) / 2])
    half_size = np.array([(xx.max() - xx.min() + 1) / 2, (yy.max() - yy.min() + 1) / 2])

    columns = np.arange(xx.min(), xx.max() + 1)
    occupied = footprint[:, columns]
    present = occupied.any(axis=0)
    top = np.interp(columns, columns[present], occupied[:, present].argmax(axis=0))
    bottom = np.interp(columns, columns[present],
                       CANVAS_SIZE - 1 - occupied[::-1, present].argmax(axis=0))
    profile = ndimage.gaussian_filter1d(np.stack([top, bottom]), OUTLINE_SMOOTHING, axis=1)
    if len(columns) == 1:
        # Give a one-column silhouette finite perimeter for the emitters.
        columns = np.array([columns[0] - 0.5, columns[0] + 0.5])
        profile = np.repeat(profile, 2, axis=1)
        outline = np.column_stack((columns[[0, 1, 1, 0, 0]],
                                   profile[[0, 0, 1, 1, 0], [0, 1, 1, 0, 0]]))
        return outline, footprint, center, half_size
    y_grid = np.arange(CANVAS_SIZE)[:, None]
    protected = footprint.copy()
    protected[:, columns] |= (y_grid >= top) & (y_grid <= bottom)
    outline = np.column_stack((np.concatenate((columns, columns[::-1], columns[:1])),
                               np.concatenate((profile[0], profile[1, ::-1], profile[0, :1]))))
    return outline, protected, center, half_size


def outline_positions(outline, count, rng):
    lengths = np.linalg.norm(np.diff(outline, axis=0), axis=1)
    arc = np.concatenate(([0.0], np.cumsum(lengths)))
    positions = np.arange(count) + 0.5 + rng.uniform(
        -EMITTER_SPACING_JITTER, EMITTER_SPACING_JITTER, count
    )
    distances = positions * arc[-1] / count
    anchors = np.column_stack([np.interp(distances, arc, axis) for axis in outline.T])
    # Average the tangent over both sides of the anchor to follow the local edge.
    before = (distances - EMITTER_TANGENT_SPAN) % arc[-1]
    after = (distances + EMITTER_TANGENT_SPAN) % arc[-1]
    tangents = np.column_stack([np.interp(after, arc, axis) - np.interp(before, arc, axis)
                                for axis in outline.T])
    lengths = np.linalg.norm(tangents, axis=1, keepdims=True)
    # A thin footprint can double back over the same pixel at both sample points.
    tangents = np.divide(tangents, lengths, out=np.tile([1.0, 0.0], (count, 1)),
                         where=lengths > 0)
    normals = tangents[:, [1, 0]] * (1, -1)
    return zip(anchors, normals, tangents)


def value_noise(rng):
    noise = np.zeros((NOISE_SIZE, NOISE_SIZE), dtype=np.float32)
    for cells, weight in zip(NOISE_LATTICES, NOISE_WEIGHTS):
        lattice = rng.uniform(-1, 1, (cells, cells)).astype(np.float32)
        coords = np.linspace(0, cells - 1, NOISE_SIZE, dtype=np.float32)
        lower = np.minimum(coords.astype(int), cells - 2)
        weight_1 = smoothstep(0, 1, coords - lower)
        along_x = lattice[:, lower] * (1 - weight_1) + lattice[:, lower + 1] * weight_1
        noise += weight * (along_x[lower] * (1 - weight_1[:, None])
                           + along_x[lower + 1] * weight_1[:, None])
    return noise


def build_puffs(outline, center):
    rng = np.random.default_rng(SEED)
    puffs = []
    layers = (
        (SOFT_PUFF_COUNT, SOFT_RADIUS, SOFT_ALPHA, SOFT_TRAVEL, PUFF_GAUSSIAN[0]),
        (DENSE_PUFF_COUNT, DENSE_RADIUS, DENSE_ALPHA, DENSE_TRAVEL, PUFF_GAUSSIAN[1]),
    )
    for count, radii, opacities, travel_ranges, gaussian in layers:
        for index, (anchor, normal, tangent) in enumerate(outline_positions(outline, count, rng)):
            inset = 0.0 if index % 2 == 0 else rng.uniform(*EMITTER_INSET)
            origin = anchor - normal * inset
            travel = (anchor - center) * [rng.uniform(*limits) for limits in travel_ranges]
            travel *= (1 - INSET_SPEED_LOSS * inset / EMITTER_INSET[1])
            travel *= 1 + (LONG_SIDE_SPREAD - 1) * abs(normal[1])
            travel += tangent * rng.uniform(*PUFF_CROSS_TRAVEL)

            grid_y, grid_x = np.indices((NOISE_SIZE, NOISE_SIZE), dtype=np.float32)
            warp = (NOISE_SIZE - 1) * WARP_STRENGTH / (2 * NOISE_EXTENT)
            grid_y += warp * value_noise(rng)
            grid_x += warp * value_noise(rng)
            noise = ndimage.map_coordinates(value_noise(rng), (grid_y, grid_x),
                                            order=1, mode="reflect")
            angle = rng.uniform(0, math.tau)
            drift = NOISE_DRIFT * np.array([math.cos(angle), math.sin(angle)])
            puffs.append(Puff(origin, travel, rng.uniform(*radii), rng.uniform(*opacities),
                              rng.uniform(*PUFF_DELAY), rng.uniform(*PUFF_RADIUS_GROWTH),
                              gaussian, drift, noise))
    return puffs


def build_debris(outline):
    rng = np.random.default_rng(SEED + 1)
    debris = []
    for anchor, normal, tangent in outline_positions(outline, DEBRIS_COUNT, rng):
        travel = normal * rng.uniform(*DEBRIS_TRAVEL) + tangent * rng.uniform(*DEBRIS_CROSS_TRAVEL)
        debris.append(Speck(anchor, travel, rng.integers(DEBRIS_SIZE[0], DEBRIS_SIZE[1] + 1),
                            rng.uniform(*DEBRIS_DELAY), rng.uniform(*DEBRIS_ALPHA)))
    return debris


def patch_grid(center, extent, size=CANVAS_SIZE):
    left, top = np.maximum(0, np.floor(center - extent)).astype(int)
    right, bottom = np.minimum(size, np.ceil(center + extent) + 1).astype(int)
    x = np.arange(left, right, dtype=np.float32)[None, :] - center[0]
    y = np.arange(top, bottom, dtype=np.float32)[:, None] - center[1]
    return np.s_[top:bottom, left:right], x, y


def composite(canvas, color, alpha):
    """Keep the working buffer premultiplied for source-over compositing."""
    canvas *= (1.0 - alpha[..., None])
    canvas[..., :3] += color * alpha[..., None]
    canvas[..., 3] += alpha


def draw_ring(canvas, frame, center, half_size, color):
    if frame >= RING_END:
        return
    progress = frame / RING_END
    expansion = 1.0 - (1.0 - progress)**RING_EASE_EXPONENT
    axes = half_size * np.interp(expansion, (0.0, 1.0), RING_SCALE)
    sigma = np.interp(progress, (0.0, 1.0), RING_SIGMA)
    patch, x, y = patch_grid(center, axes + RING_SUPPORT_SIGMAS * sigma)
    ellipse = np.sqrt((x / axes[0])**2 + (y / axes[1])**2)
    gradient = np.sqrt((x / axes[0]**2)**2 + (y / axes[1]**2)**2)
    distance = (ellipse - 1.0) * ellipse / np.maximum(gradient, 1e-6)
    distance = np.where(ellipse < 0.5, -axes[1], distance)
    alpha = RING_ALPHA * (1.0 - progress) * np.exp(-0.5 * (distance / sigma)**2)
    composite(canvas[patch], color, alpha)


def draw_puff(cloud, puff, frame, palette):
    visibility = smoothstep(puff.delay, FADE_IN_END, frame)
    if visibility <= 0.0:
        return
    age = np.clip((frame - puff.delay) / (PUFF_TRAVEL_END - puff.delay), 0.0, 1.0)
    expansion = 1.0 - (1.0 - age)**PUFF_EASE_EXPONENT
    growth = smoothstep(puff.delay, PUFF_GROWTH_END, frame)
    radius = puff.radius * (1.0 + (puff.growth - 1.0) * growth) / CLOUD_SCALE
    center = (puff.origin + puff.travel * expansion + 0.5) / CLOUD_SCALE - 0.5

    extent = radius * PUFF_SUPPORT[1] / (1.0 - EDGE_IRREGULARITY)
    vertical_scale = 1.0 - PUFF_VERTICAL_COMPRESSION * expansion
    patch, x, y = patch_grid(center, extent * np.array([1.0, vertical_scale]), cloud.shape[0])
    x, y = x / radius, y / (radius * vertical_scale)
    drift_x, drift_y = puff.drift * (frame / FADE_OUT_END)
    u, v = np.broadcast_arrays(x + drift_x, y + drift_y)
    coordinates = (np.stack((v, u)) / NOISE_EXTENT + 1.0) * (NOISE_SIZE - 1) / 2.0
    noise = ndimage.map_coordinates(puff.noise, coordinates, order=1, mode="reflect")
    radial = np.sqrt(x*x + y*y) * (1.0 + EDGE_IRREGULARITY * noise)
    alpha = puff.opacity * visibility * np.exp(-puff.gaussian * radial**2)
    alpha *= (1.0 - smoothstep(*PUFF_SUPPORT, radial)) * (1.0 + DENSITY_VARIATION * noise)
    light = np.clip((x + y) * SHADE_DIRECTION + SHADE_NOISE * noise, -1.0, 1.0) * SHADE_STRENGTH
    core, highlight, shade = palette
    color = (core + np.maximum(-light, 0)[..., None] * (highlight - core)
             + np.maximum(light, 0)[..., None] * (shade - core))
    composite(cloud[patch], color, np.minimum(alpha, puff.opacity))


def draw_debris(canvas, debris, frame):
    if frame >= DEBRIS_END:
        return
    color = rgb(DEBRIS_COLOR)
    for speck in debris:
        if frame < speck.delay:
            continue
        age = (frame - speck.delay) / (DEBRIS_END - speck.delay)
        center = speck.origin + speck.travel * (1.0 - (1.0 - age)**DEBRIS_EASE_EXPONENT)
        radius = speck.diameter / 2.0
        patch, x, y = patch_grid(center, radius + 1.0)
        coverage = np.clip(radius + 0.5 - np.sqrt(x*x + y*y), 0.0, 1.0)
        composite(canvas[patch], color, coverage * speck.opacity * (1.0 - smoothstep(DEBRIS_FADE_START, 1, age)))


def render_frame(frame, puffs, debris, center, half_size, protection, edge_distance):
    if frame == FADE_OUT_END:
        return Image.new("RGBA", (CANVAS_SIZE, CANVAS_SIZE))

    canvas = np.zeros((CANVAS_SIZE, CANVAS_SIZE, 4), dtype=np.float32)
    draw_ring(canvas, frame, center, half_size, rgb(RING_COLOR))
    cloud_size = CANVAS_SIZE // CLOUD_SCALE
    cloud = np.zeros((cloud_size, cloud_size, 4), dtype=np.float32)
    palette = tuple(rgb(color) for color in (PUFF_CORE, PUFF_LIGHT, PUFF_SHADE))
    for puff in puffs:
        draw_puff(cloud, puff, frame, palette)

    if frame > FADE_OUT_START:
        outer = smoothstep(0, OUTER_FADE_DISTANCE, edge_distance)
        fade_start = FADE_OUT_START + INNER_FADE_DELAY * (1.0 - outer)
        fade_end = FADE_OUT_END - OUTER_FADE_LEAD * outer
        fade = 1.0 - smoothstep(fade_start, fade_end, frame)
    else:
        fade = 1.0

    # Resize premultiplied channels before converting back to straight alpha.
    cloud_alpha = np.asarray(Image.fromarray(cloud[..., 3]).resize(
        (CANVAS_SIZE, CANVAS_SIZE), Image.Resampling.BILINEAR
    ))
    canvas *= (1.0 - fade * cloud_alpha)[..., None]
    canvas[..., 3] += fade * cloud_alpha
    for channel in range(3):
        band = Image.fromarray(cloud[..., channel]).resize(
            (CANVAS_SIZE, CANVAS_SIZE), Image.Resampling.BILINEAR
        )
        canvas[..., channel] += fade * np.asarray(band)
    draw_debris(canvas, debris, frame)

    alpha = canvas[..., 3]
    np.divide(canvas[..., :3], alpha[..., None], out=canvas[..., :3],
              where=alpha[..., None] > 0.0)
    max_stored_alpha = math.floor(MAX_CLOUD_ALPHA * 255.0) / 255.0
    np.minimum(alpha, max_stored_alpha, out=alpha)
    if frame >= FOOTPRINT_PROTECT_FULL:
        np.minimum(alpha, protection, out=alpha)
    elif frame > FOOTPRINT_PROTECT_START:
        reveal = smoothstep(FOOTPRINT_PROTECT_START, FOOTPRINT_PROTECT_FULL, frame)
        np.minimum(alpha, max_stored_alpha + reveal * (protection - max_stored_alpha), out=alpha)

    pixels = np.rint(np.clip(canvas, 0.0, 1.0) * 255.0).astype(np.uint8)
    pixels[pixels[..., 3] == 0] = 0
    return Image.fromarray(pixels)


def generate_frames(element_png, frames_dir, stem, frame_count, fps):
    footprint = load_footprint(element_png)
    outline, protected, center, half_size = footprint_outline(footprint)
    puffs = build_puffs(outline, center)
    debris = build_debris(outline)
    edge_distance = ndimage.distance_transform_edt(~protected).astype(np.float32)
    # Round down so the stored 8-bit alpha never exceeds the interior limit.
    inside_limit = math.floor(FOOTPRINT_ALPHA_LIMIT * 255.0) / 255.0
    protection = inside_limit + (MAX_CLOUD_ALPHA - inside_limit) * smoothstep(
        0.0, FOOTPRINT_EDGE_FEATHER, edge_distance
    )
    for index in range(frame_count):
        frame = FADE_OUT_END if index == frame_count - 1 else index * REFERENCE_FPS / fps
        dust = render_frame(frame, puffs, debris, center, half_size, protection, edge_distance)
        dust.save(frames_dir / f"{stem}{index:04d}.png", compress_level=4)
