"""Build the responsive product-image library from openly licensed sources.

The dashboard never talks to Wikimedia at runtime. This script downloads the
original photographs once, crops them to a consistent 4:3 frame, and writes
optimised AVIF / WebP / JPEG variants plus ``static/images/manifest.json``.

Run from the project root::

    .venv/bin/python scripts/build_product_images.py            # build missing
    .venv/bin/python scripts/build_product_images.py --force    # rebuild all

Originals are cached in ``~/.cache/agri-images`` (override with
``AGRI_IMAGE_CACHE``) so re-runs are fast and the repository stays small.

Administrators can replace any image later without touching Python code:
drop new files named ``static/images/products/<key>-<width>.<ext>`` and update
the matching entry in ``static/images/manifest.json`` (or re-run this script
after editing ``ASSETS`` below).
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUTPUT_ROOT = ROOT / "static" / "images"
PRODUCTS_DIR = OUTPUT_ROOT / "products"
MANIFEST_PATH = OUTPUT_ROOT / "manifest.json"
CACHE_DIR = Path(
    os.environ.get("AGRI_IMAGE_CACHE", Path.home() / ".cache" / "agri-images")
)

WIDTHS = (480, 768, 1152)
ASPECT = (4, 3)
# Streamlit's built-in static handler only whitelists webp/jpg. AVIF files are
# still generated for CDN/object-store deployments; flip this list to
# ("avif", "webp", "jpg") once a CDN is serving the assets.
SERVED_FORMATS = ("webp", "jpg")
USER_AGENT = (
    "SmartAgricultureAssistant/1.0 "
    "(local development; image attribution kept in manifest.json)"
)

# ---------------------------------------------------------------------------
# Curated catalogue
# ---------------------------------------------------------------------------
# ``title`` is the exact Commons file title. Every file below is CC0, public
# domain, CC BY or CC BY-SA; the licence + author are copied into the manifest
# automatically and rendered in the dashboard's image-credit panel.
ASSETS = {
    "paddy": {
        "title": "File:Basmati Rice India, raw.jpg",
        "alt_bn": "ধান (পাসি) চালের দানা",
        "alt_en": "Raw paddy rice grains",
        "category": "grain",
    },
    "potato": {
        "title": "File:Patates.jpg",
        "alt_bn": "গোল আলুর তাজা কন্দ",
        "alt_en": "Fresh potatoes",
        "category": "vegetable",
    },
    "onion": {
        "title": "File:Red onions 11.jpg",
        "alt_bn": "দেশি লাল পেঁয়াজ",
        "alt_en": "Red onions",
        "category": "vegetable",
    },
    "maize": {
        "title": "File:Corn on the cob (sweet corn).jpg",
        "alt_bn": "ভুট্টার হলুদ কাণ্ড",
        "alt_en": "Yellow maize cob",
        "category": "grain",
    },
    "wheat": {
        "title": "File:Grains of wheat 01.jpg",
        "alt_bn": "গমের দানা",
        "alt_en": "Wheat grains",
        "category": "grain",
    },
    "seeds": {
        "title": "File:Разнообразие семян.jpg",
        "alt_bn": "বিভিন্ন ফসলের বীজের নমুনা",
        "alt_en": "Assorted crop seeds",
        "category": "seed",
    },
    "fertilizer": {
        "title": "File:DAP (Diammonium Phosphate) Granules (3).jpg",
        "alt_bn": "সারদানা (ডিএপি)",
        "alt_en": "Fertilizer granules",
        "category": "fertilizer",
    },
    "equipment": {
        "title": "File:Garden tools.jpg",
        "alt_bn": "কৃষি কাজে ব্যবহৃত হাতিয়ার",
        "alt_en": "Farming hand tools",
        "category": "equipment",
    },
    "sprayer": {
        "title": "File:Sulfateuse.jpg",
        "alt_bn": "পিঠে বহনযোগ্য স্প্রে মেশিন",
        "alt_en": "Knapsack sprayer",
        "category": "equipment",
    },
    "tomato": {
        "title": "File:Tomato je.jpg",
        "alt_bn": "পাকা টমেটো",
        "alt_en": "Ripe tomatoes",
        "category": "vegetable",
    },
    "mango": {
        "title": "File:Mangos - single and halved.jpg",
        "alt_bn": "পাকা আম",
        "alt_en": "Ripe mangoes",
        "category": "fruit",
    },
    "cauliflower": {
        "title": "File:Chou-fleur 02.jpg",
        "alt_bn": "তাজা ফুলকপি",
        "alt_en": "Fresh cauliflower",
        "category": "vegetable",
    },
    "chili": {
        "title": "File:Madame Jeanette and other chillies.jpg",
        "alt_bn": "লাল ও সবুজ মরিচ",
        "alt_en": "Red and green chillies",
        "category": "spice",
    },
    "lentil": {
        "title": "File:3 types of lentil.png",
        "alt_bn": "বিভিন্ন ধরনের ডাল",
        "alt_en": "Three types of lentils",
        "category": "pulse",
    },
    "guava": {
        "title": "File:Guava pink fruit.jpg",
        "alt_bn": "পেয়ারা (গোলাপি শাঁস)",
        "alt_en": "Guava with pink flesh",
        "category": "fruit",
    },
    "eggplant": {
        "title": "File:Solanum melongena 24 08 2012 (1).JPG",
        "alt_bn": "বেগুন",
        "alt_en": "Eggplant",
        "category": "vegetable",
    },
}

CATEGORIES = {
    "grain": "paddy",
    "vegetable": "tomato",
    "fruit": "mango",
    "seed": "seeds",
    "fertilizer": "fertilizer",
    "equipment": "equipment",
    "pulse": "lentil",
    "spice": "chili",
}

ALIASES = {
    "rice": "paddy",
    "paddy-rice": "paddy",
    "aloo": "potato",
    "peyaj": "onion",
    "bhutta": "maize",
    "corn": "maize",
    "seed": "seeds",
    "fertiliser": "fertilizer",
    "tools": "equipment",
    "tool": "equipment",
    "knapsack-sprayer": "sprayer",
    "chilli": "chili",
    "chillies": "chili",
    "lentils": "lentil",
    "brinjal": "eggplant",
    "aubergine": "eggplant",
}


# ---------------------------------------------------------------------------
# Commons helpers
# ---------------------------------------------------------------------------
def _api(titles: list[str]) -> dict:
    params = {
        "action": "query",
        "format": "json",
        "prop": "imageinfo",
        "iiprop": "url|size|mime|extmetadata",
        "titles": "|".join(titles),
    }
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def _plain(value: str) -> str:
    """Strip the small HTML snippets Commons returns for author fields."""
    value = re.sub(r"<[^>]+>", "", value or "")
    return html.unescape(value).strip()


def _metadata(titles: list[str]) -> dict[str, dict]:
    found: dict[str, dict] = {}
    for start in range(0, len(titles), 25):
        payload = _api(titles[start : start + 25])
        pages = (payload.get("query") or {}).get("pages") or {}
        for page in pages.values():
            info = (page.get("imageinfo") or [{}])[0]
            if not info or "url" not in info:
                continue
            meta = info.get("extmetadata") or {}
            found[page["title"]] = {
                "url": info["url"],
                "width": info.get("width"),
                "height": info.get("height"),
                "mime": info.get("mime"),
                "artist": _plain((meta.get("Artist") or {}).get("value", "")),
                "credit": _plain((meta.get("Credit") or {}).get("value", "")),
                "license": _plain(
                    (meta.get("LicenseShortName") or {}).get("value", "Unknown")
                ),
                "license_url": _plain(
                    (meta.get("LicenseUrl") or {}).get("value", "")
                ),
                "description": _plain(
                    (meta.get("ImageDescription") or {}).get("value", "")
                ),
                "page": "https://commons.wikimedia.org/wiki/"
                + urllib.parse.quote(page["title"].replace(" ", "_")),
            }
        time.sleep(0.2)
    return found


def _download(url: str, destination: Path) -> Path:
    if destination.exists() and destination.stat().st_size > 0:
        return destination
    destination.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(5):
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                data = response.read()
            destination.write_bytes(data)
            time.sleep(1.5)  # stay well inside Wikimedia's rate limits
            return destination
        except urllib.error.HTTPError as error:
            if error.code not in (429, 503) or attempt == 4:
                raise
            wait = min(60, int(error.headers.get("Retry-After") or (2 ** (attempt + 1))))
            print(f"  … rate limited, retrying in {wait}s")
            time.sleep(wait)
    return destination


# ---------------------------------------------------------------------------
# Image processing
# ---------------------------------------------------------------------------
def _average_color(image: Image.Image) -> str:
    tiny = image.convert("RGB").resize((1, 1), Image.Resampling.BOX)
    red, green, blue = tiny.getpixel((0, 0))
    return f"#{red:02x}{green:02x}{blue:02x}"


def _save_variants(source: Path, key: str) -> dict:
    with Image.open(source) as raw:
        raw = ImageOps.exif_transpose(raw)
        if raw.mode in ("RGBA", "LA", "P"):
            background = Image.new("RGB", raw.size, (255, 255, 255))
            converted = raw.convert("RGBA")
            background.paste(converted, mask=converted.split()[-1])
            image = background
        else:
            image = raw.convert("RGB")

        ratio = ASPECT[0] / ASPECT[1]
        width, height = image.size
        if width / height > ratio:
            new_width = int(height * ratio)
            image = image.crop(
                (
                    (width - new_width) // 2,
                    0,
                    (width - new_width) // 2 + new_width,
                    height,
                )
            )
        else:
            new_height = int(width / ratio)
            top = int((height - new_height) * 0.45)
            image = image.crop((0, top, width, top + new_height))

        color = _average_color(image)
        PRODUCTS_DIR.mkdir(parents=True, exist_ok=True)

        for variant_width in WIDTHS:
            variant_height = round(variant_width * ASPECT[1] / ASPECT[0])
            resized = image.resize(
                (variant_width, variant_height), Image.Resampling.LANCZOS
            )
            base = PRODUCTS_DIR / f"{key}-{variant_width}"

            resized.save(
                base.with_suffix(".jpg"),
                format="JPEG",
                quality=82,
                optimize=True,
                progressive=True,
                subsampling=1,
            )
            resized.save(
                base.with_suffix(".webp"),
                format="WEBP",
                quality=80,
                method=6,
            )
            try:
                resized.save(
                    base.with_suffix(".avif"),
                    format="AVIF",
                    quality=52,
                    speed=6,
                )
            except Exception as error:  # pragma: no cover - encoder fallback
                print(f"  ! AVIF unavailable for {key}-{variant_width}: {error}")

    return {
        "color": color,
        "width": WIDTHS[-1],
        "height": round(WIDTHS[-1] * ASPECT[1] / ASPECT[0]),
    }


# ---------------------------------------------------------------------------
# Manifest
# ---------------------------------------------------------------------------
def build(force: bool = False) -> None:
    titles = [asset["title"] for asset in ASSETS.values()]
    print(f"Looking up {len(titles)} files on Wikimedia Commons…")
    metadata = _metadata(titles)
    missing = [title for title in titles if title not in metadata]
    if missing:
        print("Could not resolve:")
        for title in missing:
            print("  -", title)

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    manifest_assets: dict[str, dict] = {}

    for key, asset in ASSETS.items():
        info = metadata.get(asset["title"])
        if not info:
            continue
        print(f"• {key}: {asset['title']}")
        suffix = Path(urllib.parse.urlparse(info["url"]).path).suffix.lower()
        suffix = ".png" if suffix == ".png" else ".jpg"
        original = CACHE_DIR / f"{key}{suffix}"
        try:
            _download(info["url"], original)
        except Exception as error:
            print(f"  ! download failed: {error}")
            continue

        first_variant = PRODUCTS_DIR / f"{key}-{WIDTHS[0]}.webp"
        if force or not first_variant.exists():
            try:
                geometry = _save_variants(original, key)
            except Exception as error:
                print(f"  ! processing failed: {error}")
                continue
        else:
            with Image.open(first_variant) as probe:
                geometry = {
                    "color": _average_color(probe),
                    "width": WIDTHS[-1],
                    "height": round(WIDTHS[-1] * ASPECT[1] / ASPECT[0]),
                }

        manifest_assets[key] = {
            "file": f"products/{key}",
            "alt": {"bn": asset["alt_bn"], "en": asset["alt_en"]},
            "category": asset["category"],
            "credit": info["artist"] or info["credit"] or "Wikimedia Commons",
            "license": info["license"],
            "license_url": info["license_url"],
            "source": info["page"],
            **geometry,
        }

    manifest = {
        "schema": 1,
        "updated": date.today().isoformat(),
        "defaults": {
            "widths": list(WIDTHS),
            "formats": list(SERVED_FORMATS),
            "aspect": list(ASPECT),
        },
        "categories": CATEGORIES,
        "aliases": ALIASES,
        "gallery": {
            "paddy": ["paddy", "wheat"],
            "potato": ["potato", "eggplant"],
            "onion": ["onion", "chili"],
            "maize": ["maize", "wheat"],
            "seeds": ["seeds", "lentil"],
            "fertilizer": ["fertilizer"],
            "equipment": ["equipment", "sprayer"],
            "tomato": ["tomato", "chili"],
            "mango": ["mango", "guava"],
        },
        "assets": manifest_assets,
    }
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST_PATH.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"\nWrote {MANIFEST_PATH} ({len(manifest_assets)} assets).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--force", action="store_true", help="re-encode every variant from source"
    )
    arguments = parser.parse_args()
    try:
        build(force=arguments.force)
    except urllib.error.URLError as error:  # pragma: no cover
        print("Network error:", error, file=sys.stderr)
        raise SystemExit(1)
