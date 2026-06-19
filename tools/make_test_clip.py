"""Render 6 seamless-looping neon test clips (one per vibe palette) + manifest.json
for the LUCID wall/floor video system.

Procedural stand-ins (not AI) but they meet the real spec: perfect seamless loop,
dark background, high-contrast neon, full-frame, vibe-colored. Use them to verify
the VideoTexture + crossfade pipeline before the real generated clips arrive.

    python tools/make_test_clip.py
-> media/vibe_*.mp4  +  media/manifest.json  +  media/test_preview.png

Seamless because every time term is sin/cos of theta = 2*pi*frame/N with INTEGER
multipliers, so frame N == frame 0.
"""
import json
import math
import os
import subprocess

import numpy as np
from PIL import Image

W = H = 640
N = 96           # 4 s at 24 fps
FPS = 24
os.makedirs("media", exist_ok=True)

# name, vibe index, base hue (matches VIBES in index.html)
VIBES = [
    ("lumen",  0, 0.55),   # cyan
    ("bloom",  1, 0.85),   # magenta
    ("plasma", 2, 0.08),   # amber
    ("fractl", 3, 0.45),   # green
    ("lattix", 4, 0.62),   # ice-blue
    ("nebula", 5, 0.72),   # violet
]


def hsv2rgb(h, s, v):
    h = (h % 1.0) * 6.0
    i = np.floor(h).astype(int)
    f = h - i
    s = np.broadcast_to(s, h.shape).astype(float)
    v = np.broadcast_to(v, h.shape).astype(float)
    p, q, t = v * (1 - s), v * (1 - f * s), v * (1 - (1 - f) * s)
    i = i % 6
    r = np.choose(i, [v, q, p, p, t, v])
    g = np.choose(i, [t, v, v, q, p, p])
    b = np.choose(i, [p, p, t, v, v, q])
    return np.stack([r, g, b], axis=-1)


u = np.linspace(-1, 1, W)
v = np.linspace(-1, 1, H)
U, V = np.meshgrid(u, v)
R = np.hypot(U, V)


def render(name, hue, freq):
    out = f"media/vibe_{name}.mp4"
    ff = subprocess.Popen([
        "ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "22",
        "-movflags", "+faststart", out,
    ], stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    mid = None
    for fn in range(N):
        th = 2 * math.pi * fn / N
        field = (np.sin(U * freq + th) + np.sin(V * freq - th)
                 + np.sin((U * 0.7 + V * 1.3) * (freq + 1) + 2 * th) + np.sin(R * 8 - th))
        n = (field + 4) / 8
        bright = np.clip((n - 0.45) / 0.55, 0, 1) ** 1.5
        h = hue + 0.05 * np.sin(field * 0.9 + th)
        rgb = hsv2rgb(h, 0.9 * np.ones_like(bright), bright)
        frame = (np.clip(rgb, 0, 1) * 255).astype(np.uint8)
        ff.stdin.write(frame.tobytes())
        if fn == N // 3:
            mid = frame
    ff.stdin.close(); ff.wait()
    return out, mid


by_vibe = {}
preview = None
for k, (name, vidx, hue) in enumerate(VIBES):
    out, mid = render(name, hue, 4 + k)        # vary freq per vibe for variety
    by_vibe[str(vidx)] = f"media/vibe_{name}.mp4"
    print("wrote", out)
    if name == "plasma":
        preview = mid

manifest = {"tile": 0.05, "byVibe": by_vibe}
with open("media/manifest.json", "w") as f:
    json.dump(manifest, f, indent=2)
print("wrote media/manifest.json")
if preview is not None:
    Image.fromarray(preview).save("media/test_preview.png")
