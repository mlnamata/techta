"""Generování obrázků přes Gemini API z dávkového souboru s prompty.

Formát souboru:

    === nazev_obrazku
    @pomer 16:9                # volitelné, výchozí 16:9
    @ref brand/logo/x.png      # volitelné, referenční obrázek (lze opakovat)
    popis obrázku ...

Použití:
    python tools/prompty.py brand/prompty.txt --model gemini-3-pro-image-preview [--jen nazev1,nazev2]

Klíč: proměnná GEMINI_API_KEY nebo soubor .env vedle skriptu či v kořeni repozitáře.
Výstup: brand/generovane/<datum_cas>/NN_nazev.png, u chyby NN_nazev_chyba.txt.
"""
import argparse
import base64
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def load_key() -> str:
    if os.environ.get("GEMINI_API_KEY"):
        return os.environ["GEMINI_API_KEY"]
    for env in (Path(__file__).with_name(".env"), ROOT / ".env"):
        if env.exists():
            for line in env.read_text().splitlines():
                if line.startswith("GEMINI_API_KEY="):
                    return line.split("=", 1)[1].strip().strip('"')
    # Bez klíče: v prostředí s proxy, která klíč doplní sama, stačí zástupná hodnota.
    return "doplni-proxy"


def parse(path: Path) -> list[dict]:
    blocks, cur = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("==="):
            cur = {"name": line[3:].strip(), "ratio": "16:9", "refs": [], "text": []}
            blocks.append(cur)
        elif cur is None:
            continue
        elif line.startswith("@pomer"):
            cur["ratio"] = line.split(None, 1)[1].strip()
        elif line.startswith("@ref"):
            cur["refs"].append(line.split(None, 1)[1].strip())
        else:
            cur["text"].append(line)
    for b in blocks:
        b["text"] = "\n".join(b["text"]).strip()
    return blocks


def generate(block: dict, model: str, key: str) -> bytes:
    parts = []
    for ref in block["refs"]:
        p = ROOT / ref
        mime = mimetypes.guess_type(p.name)[0] or "image/png"
        parts.append({"inline_data": {"mime_type": mime, "data": base64.b64encode(p.read_bytes()).decode()}})
    parts.append({"text": block["text"]})
    body = {
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {
            "responseModalities": ["TEXT", "IMAGE"],
            "imageConfig": {"aspectRatio": block["ratio"]},
        },
    }
    req = urllib.request.Request(
        API.format(model=model),
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        data = json.load(r)
    for cand in data.get("candidates", []):
        for part in cand.get("content", {}).get("parts", []):
            inline = part.get("inlineData") or part.get("inline_data")
            if inline:
                return base64.b64decode(inline["data"])
    raise RuntimeError("Model nevrátil obrázek: " + json.dumps(data, ensure_ascii=False)[:2000])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("soubor")
    ap.add_argument("--model", default="gemini-3-pro-image-preview")
    ap.add_argument("--jen", help="čárkou oddělené názvy bloků k vygenerování")
    ap.add_argument("--vystup", default=str(ROOT / "brand/generovane"))
    args = ap.parse_args()

    blocks = parse(Path(args.soubor))
    if args.jen:
        wanted = set(args.jen.split(","))
        blocks = [b for b in blocks if b["name"] in wanted]
    out = Path(args.vystup) / datetime.now().strftime("%Y-%m-%d_%H%M%S")
    out.mkdir(parents=True, exist_ok=True)
    key, failed = load_key(), 0
    for i, b in enumerate(blocks, 1):
        stem = f"{i:02d}_{b['name']}"
        try:
            (out / f"{stem}.png").write_bytes(generate(b, args.model, key))
            print("OK   ", stem)
        except (urllib.error.HTTPError, urllib.error.URLError, RuntimeError, TimeoutError) as e:
            detail = e.read().decode(errors="replace") if isinstance(e, urllib.error.HTTPError) else ""
            (out / f"{stem}_chyba.txt").write_text(f"{e}\n{detail}", encoding="utf-8")
            print("CHYBA", stem, e, detail[:300], file=sys.stderr)
            failed += 1
    print("Výstup:", out)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
