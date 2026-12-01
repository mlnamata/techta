# Web Techta

Statický web bez buildu na straně Vercelu. HTML stránky se generují lokálně.

**Nasazení:** Vercel, projekt `techta` (kořenová složka `web/`). Každý push na `main` se nasadí automaticky.
Produkční adresa: https://techta-kappa.vercel.app

## Úpravy obsahu
1. Upravte zdroj stránky v `tools/web_src/<stranka>.html` (první řádek = titulek, popis, aktivní položka menu).
2. Spusťte `python tools/web_build.py`. Vygeneruje `web/*.html`, `sitemap.xml` a `robots.txt`.
3. Commit a push na `main`.

Hlavička, patička, menu, e-mail (`EMAIL`) a adresa webu (`SITE`) jsou v `tools/web_build.py`.

## Stránky
| Stránka | Obsah |
| :--- | :--- |
| `index.html` | Úvod: dva pilíře (stavební mechanizace, CNC), produktové řady, proč Techta, nabídky, Techta Track, další směry |
| `cnc-stroje.html` | Katalog CNC: FR 600, VC 1000, SO 300, PR 2030, PL 1530 s cílovými parametry |
| `cnc-obrabeni.html` | CNC obrábění na zakázku s poptávkovým formulářem |
| `mechanizace.html` | Omítací roboti OR 3 a OR 6, systém omítačka + robot, katalog strojů OM 230, OM 400, ČS 400, MX 30, SP 40 s cílovými parametry |
| `nabidky.html` | Předobjednávka první série, nákup, pronájem, financování, půjčovny, partnerství, služby, FAQ |
| `techta-track.html` | Telemetrie, ukázka rozhraní, FAQ |
| `naradi.html`, `3d-tisk.html` | Připravované směry s formulářem zájmu |
| `o-nas.html`, `kontakt.html` | Firma, poptávkový formulář |
| `ochrana-osobnich-udaju.html`, `404.html` | Právní stránka, chybová stránka |

## Před ostrým spuštěním doplnit
- [ ] Skutečný e-mail (`EMAIL` v `tools/web_build.py`). Formuláře zatím otevírají e-mailového klienta návštěvníka.
- [ ] Telefon a sídlo na stránce Kontakt, údaje firmy v ochraně osobních údajů.
- [ ] Vlastní doména: přidat ve Vercelu a změnit `SITE` v `tools/web_build.py`.
- [ ] Parametry strojů po ověření na prototypech (teď jsou cílové).
- [ ] Podmínky nabídek (záruky, výhody první série) potvrdit, než se začnou nabízet zákazníkům.
