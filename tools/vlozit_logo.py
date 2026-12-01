"""Vloží skutečné logo Techta do vizuálů bez textu (perspektivní transformace).

Vstup: obrázky z brand/prompty-bez-textu.txt (nápis odstraněný modelem).
Každé umístění = rovina na povrchu výrobku (4 rohy v pořadí: levý horní, pravý horní,
pravý dolní, levý dolní, z pohledu čtení textu), její přibližné rozměry v pixelech a
poloha a šířka loga v rámci roviny (zlomky 0–1).

Použití: python tools/vlozit_logo.py <slozka_se_vstupy> <vystupni_slozka>
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
LOGO = ROOT / "brand/logo/techta-wordmark-white.png"

# soubor: [ (rohy roviny, (šířka, výška) roviny v px, střed loga (x, y), šířka loga, krytí) ]
PLACEMENTS = {
    "01_techta_track_power_cisty.png": [
        ([(250, 340), (705, 150), (960, 315), (500, 520)], (493, 308), (0.5, 0.48), 0.62, 0.93),
    ],
    "02_techta_track_tag_cisty.png": [
        ([(795, 392), (950, 382), (952, 512), (795, 516)], (155, 128), (0.42, 0.48), 0.66, 0.95),
    ],
    "03_omitacka_koncept_cisty.png": [
        ([(530, 160), (735, 160), (735, 235), (530, 235)], (205, 75), (0.5, 0.48), 0.98, 0.95),
        ([(905, 330), (965, 326), (965, 360), (905, 364)], (60, 34), (0.5, 0.5), 0.85, 0.85),
    ],
    "04_tiskarna_3d_koncept_cisty.png": [
        ([(470, 133), (600, 104), (602, 160), (472, 190)], (133, 57), (0.5, 0.5), 0.80, 0.95),
    ],
    "05_aku_vrtacka_koncept_cisty.png": [
        ([(665, 196), (805, 192), (805, 262), (665, 266)], (140, 70), (0.5, 0.47), 0.76, 0.95),
    ],
}


def homography(src: np.ndarray, dst: np.ndarray) -> np.ndarray:
    """Matice H, která zobrazí body src na dst (4 body)."""
    a = []
    for (x, y), (u, v) in zip(src, dst):
        a.append([x, y, 1, 0, 0, 0, -u * x, -u * y, -u])
        a.append([0, 0, 0, x, y, 1, -v * x, -v * y, -v])
    _, _, vt = np.linalg.svd(np.asarray(a, dtype=float))
    h = vt[-1].reshape(3, 3)
    return h / h[2, 2]


def apply(h: np.ndarray, pts: np.ndarray) -> np.ndarray:
    p = np.c_[pts, np.ones(len(pts))] @ h.T
    return p[:, :2] / p[:, 2:3]


def place(img: Image.Image, logo: Image.Image, plane, plane_px, center, width_frac, opacity) -> Image.Image:
    pw, ph = plane_px
    unit = np.array([(0, 0), (1, 0), (1, 1), (0, 1)], dtype=float)
    plane_to_img = homography(unit, np.asarray(plane, dtype=float))

    # obdélník loga v jednotkové rovině, se zachováním poměru stran loga
    lw = width_frac
    lh = (width_frac * pw / (logo.width / logo.height)) / ph
    cx, cy = center
    rect = np.array([(cx - lw / 2, cy - lh / 2), (cx + lw / 2, cy - lh / 2),
                     (cx + lw / 2, cy + lh / 2), (cx - lw / 2, cy + lh / 2)])
    quad = apply(plane_to_img, rect)

    # PIL PERSPECTIVE potřebuje zobrazení z výstupu (obrázek) do vstupu (logo)
    logo_corners = np.array([(0, 0), (logo.width, 0), (logo.width, logo.height), (0, logo.height)], dtype=float)
    h = homography(quad, logo_corners)
    coeffs = (h / h[2, 2]).flatten()[:8]
    warped = logo.transform(img.size, Image.PERSPECTIVE, tuple(coeffs), Image.BICUBIC)

    alpha = warped.getchannel("A").filter(ImageFilter.GaussianBlur(0.6))
    alpha = alpha.point(lambda v: int(v * opacity))
    # lehce přizpůsobit jas okolnímu světlu: světlejší místa podkladu = světlejší potisk
    base = img.convert("RGBA")
    tint = Image.new("RGBA", img.size, (236, 236, 236, 255))
    tint.putalpha(alpha)
    base.alpha_composite(tint)
    return base.convert("RGB")


def main() -> None:
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    logo = Image.open(LOGO).convert("RGBA")
    for name, items in PLACEMENTS.items():
        img = Image.open(src / name).convert("RGB")
        for plane, plane_px, center, width_frac, opacity in items:
            img = place(img, logo, plane, plane_px, center, width_frac, opacity)
        target = out / name.replace("_cisty", "_logo")
        img.save(target)
        print("OK", target.name)


if __name__ == "__main__":
    main()
