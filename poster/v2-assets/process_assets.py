"""
Clean alpha extraction & despill utility for poster v2 visual assets.
- Silhouettes (crimson red on pure white): extracts clean anti-aliased crimson silhouette with transparent background.
- Studio props (shuttlecock & racket on pure solid royal blue): removes royal blue background + despills blue fringes + keeps genuine transparent holes (like racket string gaps).
"""

import os
import sys
import numpy as np
from PIL import Image


def extract_red_silhouette(in_path: str, out_path: str, target_rgb=(207, 32, 48)):
    img = Image.open(in_path).convert("RGBA")
    arr = np.array(img, dtype=np.float32)
    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]

    # Measure how non-white each pixel is (crimson has low G and B relative to 255)
    # Using average of (255 - G) and (255 - B) gives smooth anti-aliased alpha for red-on-white
    non_white = (255.0 - 0.5 * (g + b)) / 220.0
    # Slight contrast stretch to clean off-white background noise while keeping smooth edges
    alpha = np.clip((non_white - 0.08) / (0.85 - 0.08), 0.0, 1.0)

    out = np.zeros_like(arr, dtype=np.uint8)
    out[:, :, 0] = target_rgb[0]
    out[:, :, 1] = target_rgb[1]
    out[:, :, 2] = target_rgb[2]
    out[:, :, 3] = np.round(alpha * 255.0).astype(np.uint8)

    # Crop tightly with small padding
    out_img = Image.fromarray(out, "RGBA")
    bbox = out_img.getbbox()
    if bbox:
        pad = 8
        x0 = max(0, bbox[0] - pad)
        y0 = max(0, bbox[1] - pad)
        x1 = min(out_img.width, bbox[2] + pad)
        y1 = min(out_img.height, bbox[3] + pad)
        out_img = out_img.crop((x0, y0, x1, y1))

    out_img.save(out_path)
    print(f"Saved silhouette: {out_path} ({out_img.size})")


def extract_from_blue_screen(in_path: str, out_path: str, is_racket: bool = False):
    img = Image.open(in_path).convert("RGBA")
    arr = np.array(img, dtype=np.float32)
    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]

    # Blue dominance metric: how much brighter Blue is than max(Red, Green)
    max_rg = np.maximum(r, g)
    blue_excess = b - max_rg

    # Also check pure saturation/distance to royal blue background
    # Sample corners to adapt to exact generated blue tone
    corners = np.concatenate([
        arr[:20, :20, :3].reshape(-1, 3),
        arr[:20, -20:, :3].reshape(-1, 3),
        arr[-20:, :20, :3].reshape(-1, 3),
        arr[-20:, -20:, :3].reshape(-1, 3),
    ], axis=0)
    bg_rgb = np.median(corners, axis=0)
    bg_excess = float(bg_rgb[2] - max(bg_rgb[0], bg_rgb[1]))
    print(f"[{os.path.basename(in_path)}] Estimated BG RGB={bg_rgb.round(1)}, bg_excess={bg_excess:.1f}")

    # Normalized blueness: 1.0 = pure background blue, 0.0 = neutral/warm foreground
    if is_racket:
        # Racket has thin white strings & black/red frame; preserve thin bright/dark strings cleanly
        low = 18.0
        high = max(65.0, bg_excess * 0.52)
    else:
        # White feather shuttlecock + dark cork band
        low = 15.0
        high = max(60.0, bg_excess * 0.48)

    bg_prob = np.clip((blue_excess - low) / (high - low), 0.0, 1.0)
    alpha = 1.0 - bg_prob

    # Despill: clamp blue channel on semi-transparent / fringe pixels so zero blue halo remains
    # For neutral/white/red/black objects, B should not exceed max(R, G) + small tolerance
    despilled_b = np.minimum(b, max_rg + 4.0)
    # Apply stronger despill wherever there's any blue excess
    despill_strength = np.clip(blue_excess / 40.0, 0.0, 1.0)
    new_b = b * (1.0 - despill_strength) + despilled_b * despill_strength

    # Also gently neutralize green tint if background had green component
    new_r = r.copy()
    new_g = g.copy()

    # Clean tiny alpha dust
    alpha[alpha < 0.04] = 0.0

    out = np.zeros_like(arr, dtype=np.uint8)
    out[:, :, 0] = np.clip(np.round(new_r), 0, 255).astype(np.uint8)
    out[:, :, 1] = np.clip(np.round(new_g), 0, 255).astype(np.uint8)
    out[:, :, 2] = np.clip(np.round(new_b), 0, 255).astype(np.uint8)
    out[:, :, 3] = np.clip(np.round(alpha * 255.0), 0, 255).astype(np.uint8)

    out_img = Image.fromarray(out, "RGBA")
    bbox = out_img.getbbox()
    if bbox:
        pad = 6
        x0 = max(0, bbox[0] - pad)
        y0 = max(0, bbox[1] - pad)
        x1 = min(out_img.width, bbox[2] + pad)
        y1 = min(out_img.height, bbox[3] + pad)
        out_img = out_img.crop((x0, y0, x1, y1))

    out_img.save(out_path)
    print(f"Saved cutout: {out_path} ({out_img.size})")


if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    tasks = [
        ("player-left.png", "player-left-cutout.png", "silhouette"),
        ("player-right.png", "player-right-cutout.png", "silhouette"),
        ("shuttlecock.png", "shuttlecock-cutout.png", "shuttle"),
        ("racket.png", "racket-cutout.png", "racket"),
    ]
    for src, dst, mode in tasks:
        src_p = os.path.join(base, src)
        dst_p = os.path.join(base, dst)
        if not os.path.exists(src_p):
            print(f"Missing {src_p}, skipping.")
            continue
        if mode == "silhouette":
            extract_red_silhouette(src_p, dst_p)
        elif mode == "shuttle":
            extract_from_blue_screen(src_p, dst_p, is_racket=False)
        elif mode == "racket":
            extract_from_blue_screen(src_p, dst_p, is_racket=True)
