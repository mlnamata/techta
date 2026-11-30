"""Odvodí z rastrového loga varianty: průhledné PNG, SVG (vektorizace), ikony.

Použití: python tools/logo_assets.py
"""
from pathlib import Path

import numpy as np
import potrace
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "brand/logo/techta-logo-white-on-black.webp"
OUT = ROOT / "brand/logo"

RED = "#CC1A1D"
BLACK = "#0A0A0A"
WHITE = "#FFFFFF"


def mask_from_source() -> np.ndarray:
    gray = np.asarray(Image.open(SRC).convert("L"), dtype=np.float32) / 255.0
    return gray  # 1 = písmo, 0 = pozadí


def crop_box(mask: np.ndarray, pad: int) -> tuple[int, int, int, int]:
    ys, xs = np.where(mask > 0.5)
    return (max(xs.min() - pad, 0), max(ys.min() - pad, 0),
            min(xs.max() + pad + 1, mask.shape[1]), min(ys.max() + pad + 1, mask.shape[0]))


def hex_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def colored(mask: np.ndarray, color: str, bg: str | None = None) -> Image.Image:
    a = (np.clip(mask, 0, 1) * 255).astype(np.uint8)
    r, g, b = hex_rgb(color)
    fg = Image.new("RGBA", (mask.shape[1], mask.shape[0]), (r, g, b, 255))
    fg.putalpha(Image.fromarray(a))
    if bg is None:
        return fg
    base = Image.new("RGBA", fg.size, hex_rgb(bg) + (255,))
    base.alpha_composite(fg)
    return base


def to_svg(mask: np.ndarray, color: str, path: Path, bg: str | None = None) -> None:
    # potracer bere hodnotu False jako kreslenou plochu, proto invertujeme
    bitmap = potrace.Bitmap(~(np.pad(mask, 2) > 0.5))
    curves = bitmap.trace(turdsize=10, alphamax=0.8, opticurve=True, opttolerance=0.2)
    parts = []
    for curve in curves:
        sx, sy = curve.start_point.x, curve.start_point.y
        d = [f"M{sx:.2f},{sy:.2f}"]
        for seg in curve.segments:
            if seg.is_corner:
                d.append(f"L{seg.c.x:.2f},{seg.c.y:.2f}L{seg.end_point.x:.2f},{seg.end_point.y:.2f}")
            else:
                d.append(f"C{seg.c1.x:.2f},{seg.c1.y:.2f} {seg.c2.x:.2f},{seg.c2.y:.2f} "
                         f"{seg.end_point.x:.2f},{seg.end_point.y:.2f}")
        d.append("Z")
        parts.append("".join(d))
    h, w = mask.shape
    rect = f'<rect x="2" y="2" width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    path.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="2 2 {w} {h}" width="{w}" height="{h}">'
        f'<title>Techta</title>{rect}<path fill="{color}" fill-rule="evenodd" d="{" ".join(parts)}"/></svg>\n'
    )


def main() -> None:
    full = mask_from_source()
    x0, y0, x1, y1 = crop_box(full, pad=0)
    word = full[y0:y1, x0:x1]

    # Průhledné wordmarky (oříznuté bez okraje)
    for name, color in [("red", RED), ("white", WHITE), ("black", BLACK)]:
        colored(word, color).save(OUT / f"techta-wordmark-{name}.png")
        to_svg(word, color, OUT / f"techta-wordmark-{name}.svg")

    # Varianty s pozadím a okrajem (pro sociální sítě, prezentace)
    pad = int(word.shape[0] * 0.6)
    padded = np.pad(word, pad)
    colored(padded, RED, BLACK).save(OUT / "techta-logo-red-on-black.png")
    colored(padded, WHITE, BLACK).save(OUT / "techta-logo-white-on-black.png")
    colored(padded, BLACK, WHITE).save(OUT / "techta-logo-black-on-white.png")
    colored(padded, WHITE, RED).save(OUT / "techta-logo-white-on-red.png")

    # Ikona: písmeno T (první znak) na černém čtverci
    # první písmeno = souvislá oblast obsahující nejlevější pixel písma
    binary = Image.fromarray(((word > 0.5) * 255).astype(np.uint8)).copy()
    ys0, xs0 = np.where(np.asarray(binary) == 255)
    seed = (int(xs0.min()), int(ys0[xs0.argmin()]))
    ImageDraw.floodfill(binary, seed, 128)
    letter = np.asarray(binary) == 128
    xs = np.where(letter.any(axis=0))[0]
    t_mask = np.where(letter, word, 0)[:, xs.min():xs.max() + 1]
    ys = np.where((t_mask > 0.5).any(axis=1))[0]
    t_mask = t_mask[ys.min():ys.max() + 1]
    side = int(max(t_mask.shape) * 1.6)
    canvas = np.zeros((side, side), dtype=np.float32)
    oy, ox = (side - t_mask.shape[0]) // 2, (side - t_mask.shape[1]) // 2
    canvas[oy:oy + t_mask.shape[0], ox:ox + t_mask.shape[1]] = t_mask
    icon = colored(canvas, RED, BLACK)
    icons = OUT.parent / "icons"
    icons.mkdir(exist_ok=True)
    for s in (16, 32, 48, 180, 192, 512):
        icon.resize((s, s), Image.LANCZOS).save(icons / f"techta-icon-{s}.png")
    icon.resize((48, 48), Image.LANCZOS).save(icons / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    to_svg(canvas, RED, icons / "techta-icon.svg", bg=BLACK)
    print("Hotovo:", sorted(p.name for p in OUT.iterdir()), sorted(p.name for p in icons.iterdir()))


if __name__ == "__main__":
    main()
