#!/usr/bin/env python3
"""
shot_framer.py — ShotFramer (SudarshanTechLabs)

Frames raw simulator screenshots to the exact App Store canvas sizes:
  6.9"  1290 x 2796
  6.5"  1242 x 2688
Each input image is scaled onto a solid background canvas at the required size, so
App Store Connect accepts the upload. Requires Pillow.

Usage:
  python3 shot_framer.py <input_dir> [--out DIR] [--bg "#ffffff"] [--fill]
  python3 shot_framer.py --about

Modes: fit (default, letterbox on bg) · --fill (scale to cover, center-crop)
"""
import sys
import argparse
from collections import Counter
from pathlib import Path

SIZES = {"6.9": (1290, 2796), "6.5": (1242, 2688)}
ABOUT = ("\n  ShotFramer v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def hex_rgb(s: str):
    s = s.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6 or any(c not in "0123456789abcdefABCDEF" for c in s):
        raise ValueError(f"bad colour {s!r}, use #rgb or #rrggbb")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def frame_one(img, canvas_w, canvas_h, bg, fill):
    from PIL import Image
    iw, ih = img.size
    if fill:
        scale = max(canvas_w / iw, canvas_h / ih)
    else:
        scale = min(canvas_w / iw, canvas_h / ih)
    nw, nh = max(1, round(iw * scale)), max(1, round(ih * scale))
    resized = img.resize((nw, nh), Image.LANCZOS)
    canvas = Image.new("RGB", (canvas_w, canvas_h), bg)
    ox, oy = (canvas_w - nw) // 2, (canvas_h - nh) // 2
    canvas.paste(resized, (ox, oy))
    if fill:
        canvas = canvas.crop((0, 0, canvas_w, canvas_h))
    return canvas


def main():
    if sys.argv[1:2] == ["--about"]:
        print(ABOUT)
        return
    ap = argparse.ArgumentParser(description="ShotFramer — raw shots → App Store sizes")
    ap.add_argument("input_dir")
    ap.add_argument("--out", default=None)
    ap.add_argument("--bg", default="#ffffff")
    ap.add_argument("--fill", action="store_true")
    a = ap.parse_args()

    try:
        from PIL import Image  # noqa
    except ImportError:
        print("Pillow required:  python3 -m pip install --user Pillow")
        sys.exit(1)

    src = Path(a.input_dir)
    if not src.is_dir():
        print(f"not a directory: {src}")
        sys.exit(1)
    out = Path(a.out) if a.out else src / "framed"
    try:
        bg = hex_rgb(a.bg)
    except ValueError as e:
        ap.error(f"--bg: {e}")
    imgs = [p for p in sorted(src.iterdir())
            if p.is_file() and p.suffix.lower() in (".png", ".jpg", ".jpeg")]
    if not imgs:
        print(f"no images in {src}")
        sys.exit(1)
    stems = Counter(p.stem for p in imgs)

    n = 0
    for label, (cw, ch) in SIZES.items():
        d = out / label
        d.mkdir(parents=True, exist_ok=True)
        for p in imgs:
            # a.png and a.jpg would both become a.png; keep the extension then
            name = p.stem if stems[p.stem] == 1 else f"{p.stem}_{p.suffix[1:].lower()}"
            try:
                with Image.open(p) as im:
                    framed = frame_one(im.convert("RGB"), cw, ch, bg, a.fill)
            except OSError as e:
                print(f"  skipped {p.name}: {e}")
                continue
            framed.save(d / f"{name}.png")
            n += 1
    print(f"  ✓ {n} images written to {out}/ (6.9 + 6.5)")
    for label, (cw, ch) in SIZES.items():
        print(f"    {label}\": {cw}x{ch}  →  {out}/{label}/")


if __name__ == "__main__":
    main()
