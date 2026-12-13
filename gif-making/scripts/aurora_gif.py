#!/usr/bin/env python3
"""Aurora GIF — animate the background of an emblem image like aurora energy
waves while the foreground (letters, logo, ring) stays pixel-for-pixel static.

Method (see ../SKILL.md, Method B):
  1. A soft mask is 0 over the emblem and 1 over the background.
  2. Each frame's aurora field is layered sine ribbons (green dominant, blue
     secondary, red ~0) with integer cycle counts so the loop is seamless.
  3. The aurora is screen-blended over the original only where the mask is 1.

Usage:
  python3 aurora_gif.py INPUT.png OUTPUT.gif
      [--width 900] [--frames 48] [--fps-ms 83]
      [--mask-ellipse X0 Y0 X1 Y1]   fractions of frame, default 0.10 0.03 0.90 0.72
      [--mask-rect X0 Y0 X1 Y1]      fractions of frame, default 0.05 0.30 0.97 0.68

The default mask fits a centered emblem with a ring above a two-line wordmark
(the XRPL Highlight logo). Adjust the fractions to your artwork: the mask must
fully cover every pixel that has to stay frozen.

Requires: Pillow, NumPy.
"""
import argparse
import numpy as np
from PIL import Image, ImageFilter, ImageDraw


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument("--width", type=int, default=900)
    ap.add_argument("--frames", type=int, default=48)
    ap.add_argument("--fps-ms", type=int, default=83)
    ap.add_argument("--mask-ellipse", type=float, nargs=4,
                    default=[0.10, 0.03, 0.90, 0.72])
    ap.add_argument("--mask-rect", type=float, nargs=4,
                    default=[0.05, 0.30, 0.97, 0.68])
    a = ap.parse_args()

    W = a.width
    orig = Image.open(a.input).convert("RGB").resize((W, W), Image.LANCZOS)
    O = np.asarray(orig).astype(np.float32) / 255.0

    yy, xx = np.mgrid[0:W, 0:W].astype(np.float32)
    xn, yn = xx / W, yy / W

    def ribbon(center, width):
        return np.exp(-((yn - center) ** 2) / width)

    def aurora(t):
        g = np.zeros((W, W), np.float32)
        g += 0.95 * ribbon(0.16 + 0.05*np.sin(2*np.pi*(1.5*xn - 2*t) + 0.8), 0.0016) \
             * (0.65 + 0.35*np.sin(2*np.pi*(2.5*xn - 3*t)))
        g += 0.80 * ribbon(0.34 + 0.07*np.sin(2*np.pi*(1.2*xn - 2*t) + 2.4), 0.0026) \
             * (0.65 + 0.35*np.cos(2*np.pi*(2.0*xn - 2*t) + 1.0))
        g += 0.70 * ribbon(0.60 + 0.06*np.sin(2*np.pi*(1.5*xn + 2*t) + 4.2), 0.0036) \
             * (0.6 + 0.4*np.sin(2*np.pi*(3.0*xn + 2*t)))
        g += 0.55 * np.exp(-(xn**2) / 0.010) * (0.6 + 0.4*np.sin(2*np.pi*(2.0*yn + 2*t)))
        b = np.zeros((W, W), np.float32)
        b += 0.90 * ribbon(0.22 + 0.06*np.sin(2*np.pi*(1.5*(1-xn) + 2*t) + 3.4), 0.0020) \
             * (0.65 + 0.35*np.sin(2*np.pi*(2.5*(1-xn) + 3*t)))
        b += 0.65 * ribbon(0.48 + 0.07*np.sin(2*np.pi*(1.3*(1-xn) + 2*t) + 0.5), 0.0030) \
             * (0.6 + 0.4*np.cos(2*np.pi*(2.0*(1-xn) + 2*t)))
        b += 0.55 * np.exp(-(((1-xn)**2)) / 0.010) * (0.6 + 0.4*np.sin(2*np.pi*(2.0*yn - 2*t) + 2.0))
        f = np.zeros((W, W, 3), np.float32)
        f[..., 1] = np.clip(g, 0, 1)
        f[..., 2] = np.clip(b, 0, 1)
        f[..., 0] = np.clip(0.06*b + 0.04*g, 0, 1)  # keep red ~0: no purple
        img = Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8))
        return np.asarray(img.filter(ImageFilter.GaussianBlur(7))).astype(np.float32) / 255.0

    mask = Image.new("L", (W, W), 255)
    d = ImageDraw.Draw(mask)
    e = a.mask_ellipse
    d.ellipse([e[0]*W, e[1]*W, e[2]*W, e[3]*W], fill=0)
    r = a.mask_rect
    d.rectangle([r[0]*W, r[1]*W, r[2]*W, r[3]*W], fill=0)
    mask = mask.filter(ImageFilter.GaussianBlur(26))
    M = np.asarray(mask).astype(np.float32) / 255.0
    floor = np.clip((yn - 0.78) / 0.22, 0, 1) * 0.20
    M = np.maximum(M, floor)
    M3 = M[..., None]

    frames = []
    for i in range(a.frames):
        A = aurora(i / a.frames)
        screened = 1.0 - (1.0 - O) * (1.0 - A)
        out = O * (1 - M3) + screened * M3
        frames.append(Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)))

    frames[0].save(a.output, save_all=True, append_images=frames[1:],
                   duration=a.fps_ms, loop=0, optimize=True)
    print("saved", a.output)


if __name__ == "__main__":
    main()
