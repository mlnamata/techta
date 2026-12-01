"""Sestaví statický web z tools/web_src/*.html do web/.

Každý zdrojový soubor začíná řádkem s metadaty:
    <!-- {"title": "...", "desc": "...", "nav": "stroje", "hero": "assets/x.jpg"} -->
Zbytek je obsah <main>. Hlavička, patička, menu a SEO značky jsou společné.

Zástupné značky v obsahu:
    {{EMAIL}}       kontaktní e-mail
    {{IMG:cesta}}   <img> pokud soubor ve web/ existuje, jinak zástupná plocha

Použití: python tools/web_build.py
"""
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tools/web_src"
OUT = ROOT / "web"
SITE = "https://techta-kappa.vercel.app"  # po připojení domény změnit na https://www.techta.cz
EMAIL = "info@techta.cz"  # zástupná adresa, nahradit skutečnou

NAV = [
    ("stroje", "mechanizace.html", "Stavební stroje"),
    ("cnc", "cnc-stroje.html", "CNC stroje"),
    ("obrabeni", "cnc-obrabeni.html", "CNC obrábění"),
    ("nabidky", "nabidky.html", "Nabídky"),
    ("track", "techta-track.html", "Techta Track"),
    ("onas", "o-nas.html", "O nás"),
]

LAYOUT = """<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="format-detection" content="telephone=no">
<meta name="apple-mobile-web-app-title" content="Techta">
<meta name="color-scheme" content="dark">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/assets/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/assets/techta-icon-180.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#0A0A0A">
<meta property="og:type" content="website">
<meta property="og:locale" content="cs_CZ">
<meta property="og:site_name" content="Techta">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}/{og}">
<link rel="stylesheet" href="/assets/styles.css">
</head>
<body>
<a class="skip" href="#obsah">Přejít na obsah</a>
<header class="site">
  <div class="wrap nav">
    <a class="logo" href="/" aria-label="Techta — úvod"><img src="/assets/techta-wordmark-white.svg" alt="Techta" width="120" height="22"></a>
    <nav id="menu" aria-label="Hlavní navigace">
      <ul>
{nav}
        <li class="m-only"><a href="/kontakt.html">Kontakt a poptávka</a></li>
      </ul>
    </nav>
    <a class="btn nav-cta" href="/kontakt.html">Poptávka</a>
    <button class="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span></button>
  </div>
</header>
<main id="obsah">
{body}
</main>
<footer class="site">
  <div class="wrap">
    <div class="foot">
      <div>
        <img src="/assets/techta-wordmark-red.svg" alt="Techta" width="98" height="18">
        <p>Stavební mechanizace a CNC stroje s vlastním řízením a telemetrií. CNC obrábění na zakázku. Vyvíjíme a vyrábíme v Česku.</p>
      </div>
      <div>
        <h4>Stavební stroje</h4>
        <ul>
          <li><a href="/mechanizace.html#or-3">Omítací robot OR 3</a></li>
          <li><a href="/mechanizace.html#or-6">Omítací robot OR 6</a></li>
          <li><a href="/mechanizace.html#om-230">Omítačka OM 230</a></li>
          <li><a href="/mechanizace.html#om-400">Omítačka OM 400</a></li>
          <li><a href="/mechanizace.html#cs-400">Čerpadlo směsí ČS 400</a></li>
          <li><a href="/mechanizace.html#mx-30">Průtoková míchačka MX 30</a></li>
          <li><a href="/mechanizace.html#sp-40">Stříkací stroj SP 40</a></li>
        </ul>
      </div>
      <div>
        <h4>CNC</h4>
        <ul>
          <li><a href="/cnc-stroje.html#fr-600">Frézka FR 600</a></li>
          <li><a href="/cnc-stroje.html#vc-1000">Obráběcí centrum VC 1000</a></li>
          <li><a href="/cnc-stroje.html#so-300">Soustruh SO 300</a></li>
          <li><a href="/cnc-stroje.html#pr-2030">Portálová frézka PR 2030</a></li>
          <li><a href="/cnc-stroje.html#pl-1530">Plazma PL 1530</a></li>
          <li><a href="/cnc-obrabeni.html">CNC obrábění na zakázku</a></li>
        </ul>
      </div>
      <div>
        <h4>Nabídky</h4>
        <ul>
          <li><a href="/nabidky.html#prvni-serie">Předobjednávka první série</a></li>
          <li><a href="/nabidky.html#nakup">Nákup a pronájem</a></li>
          <li><a href="/nabidky.html#cnc">Nabídky pro CNC</a></li>
          <li><a href="/nabidky.html#sluzby">Servis a díly</a></li>
          <li><a href="/techta-track.html">Techta Track</a></li>
        </ul>
      </div>
      <div>
        <h4>Firma</h4>
        <ul>
          <li><a href="/o-nas.html">O nás</a></li>
          <li><a href="/naradi.html">Nářadí</a></li>
          <li><a href="/3d-tisk.html">3D tisk</a></li>
          <li><a href="/kontakt.html">Kontakt</a></li>
          <li><a href="mailto:{email}">{email}</a></li>
        </ul>
      </div>
    </div>
    <div class="copy">
      <span>© {year} Techta</span>
      <span><a href="/ochrana-osobnich-udaju.html">Ochrana osobních údajů</a></span>
    </div>
  </div>
</footer>
<script src="/assets/main.js" defer></script>
</body>
</html>
"""


def render_img(match: re.Match) -> str:
    path, alt = match.group(1), match.group(2) or ""
    if (OUT / path).exists():
        return f'<img src="/{path}" alt="{alt}" loading="lazy">'
    label = alt.split(" ")[-1] if alt else "Foto"
    return f'<div class="ph" role="img" aria-label="{alt}" style="display:grid;place-items:center;height:100%;color:#555;font-weight:800;font-style:italic;letter-spacing:.08em">{label.upper()}</div>'


def build() -> None:
    pages = sorted(SRC.glob("*.html"))
    urls = []
    for src in pages:
        text = src.read_text(encoding="utf-8")
        first, body = text.split("\n", 1)
        meta = json.loads(re.match(r"<!--\s*(\{.*\})\s*-->", first).group(1))
        body = body.replace("{{EMAIL}}", EMAIL)
        body = re.sub(r'\{\{IMG:([^|}]+)\|?([^}]*)\}\}', render_img, body)
        nav = "\n".join(
            f'        <li><a href="/{href}"' + (' aria-current="page"' if key == meta.get("nav") else "") + f">{label}</a></li>"
            for key, href, label in NAV
        )
        name = src.name
        url = f"{SITE}/" if name == "index.html" else f"{SITE}/{name}"
        html = LAYOUT.format(
            title=meta["title"], desc=meta["desc"], url=url, site=SITE,
            og=meta.get("og", "assets/og.jpg"), nav=nav, body=body.strip("\n"),
            email=EMAIL, year=date.today().year,
        )
        (OUT / name).write_text(html, encoding="utf-8")
        if name != "404.html":
            urls.append(url)
        print("OK", name)

    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sitemap += [f"  <url><loc>{u}</loc><lastmod>{date.today().isoformat()}</lastmod></url>" for u in urls]
    sitemap.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    build()
