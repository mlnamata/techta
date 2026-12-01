# Značka Techta

## Barvy
| Barva | HEX | Použití |
| :--- | :--- | :--- |
| Signální červená | `#CC1A1D` | Logo, akcenty, tlačítka |
| Téměř černá | `#0A0A0A` | Pozadí, text na světlém |
| Bílá | `#FFFFFF` | Logo a text na tmavém |

## Logo (`logo/`)
- `techta-wordmark-{red,white,black}.svg|png`: nápis bez pozadí. SVG použít pro tisk, polepy a web.
- `techta-logo-*-on-*.png`: logo s pozadím a ochrannou zónou (sociální sítě, prezentace).
- `techta-logo-*.webp`: původní dodané soubory.

Ochranná zóna: kolem nápisu nechat volné místo alespoň na výšku písmen. Logo nedeformovat, neměnit sklon ani barvy mimo tabulku výše.

## Ikony (`icons/`)
Písmeno T v červené na černém: `favicon.ico`, PNG 16–512 px, `techta-icon.svg`.

Všechny varianty loga a ikon se generují z originálu skriptem `python tools/logo_assets.py`.

## Vizuály (`prompty.txt`)
Prompty pro produktové a značkové obrázky. Generování:

```bash
python tools/prompty.py brand/prompty.txt --model gemini-3-pro-image-preview
```

Jen vybrané obrázky: přidat `--jen nazev1,nazev2`. Výstup jde do `brand/generovane/<datum_cas>/`. Potřebuje klíč Gemini API (`GEMINI_API_KEY` v prostředí nebo v `.env`).

## Vygenerované vizuály (`generovane/`)
Originály z Gemini (gemini-3-pro-image), každý běh ve vlastní složce s datem. Upravené verze pro web jsou ve `web/assets/`.

Známé omezení: model píše nápis TECHTA na produktech rovným písmem místo kurzívy loga. Pro koncepty to stačí. Pro tiskové materiály logo na produkt dosadit ručně z `logo/`.

## Sociální sítě (`socialni-site/`)
- `linkedin-banner-1584x396.jpg`: úvodní obrázek firemní stránky LinkedIn.
- `x-banner-1500x500.jpg`: záhlaví profilu X/Twitter, použitelné i jinde.
