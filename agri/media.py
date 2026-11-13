"""Centralised, configuration-driven image asset system.

Business data never contains image URLs. Components ask for a *product id* or a
*category id* and this module resolves the right asset from
``static/images/manifest.json``. That means an administrator can swap a photo
by editing the manifest (or dropping new files in ``static/images/products/``)
without touching any card or page code.

Resolution order
----------------
1. explicit product id (``"paddy"``)
2. alias (``"rice"`` -> ``"paddy"``)
3. category default (``"grain"`` -> ``"paddy"``)
4. inline SVG fallback (never a broken image, never a layout shift)

The manifest also records licence and author metadata, which feeds the
attribution panel rendered at the bottom of the dashboard.
"""

from __future__ import annotations

import html
import json
import os
import urllib.parse
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Optional, Sequence

ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = ROOT / "static" / "images"
MANIFEST_PATH = IMAGES_DIR / "manifest.json"

DEFAULT_WIDTHS = (480, 768, 1152)
DEFAULT_FORMATS = ("avif", "webp", "jpg")
DEFAULT_ASPECT = (4, 3)
FALLBACK_COLOR = "#e9f3e7"

_MIME = {"avif": "image/avif", "webp": "image/webp", "jpg": "image/jpeg"}

_manifest_cache: dict = {"mtime": None, "data": {}}


# ---------------------------------------------------------------------------
# Manifest + URLs
# ---------------------------------------------------------------------------
def image_base_url() -> str:
    """Public base URL for image files.

    Defaults to Streamlit's static mount (``/app/static/images``). Point
    ``AGRI_IMAGE_BASE_URL`` at a CDN or object-store prefix to move assets off
    the app server without changing a single component.
    """
    explicit = os.environ.get("AGRI_IMAGE_BASE_URL", "").strip()
    if explicit:
        return explicit.rstrip("/")
    static_base = os.environ.get("AGRI_STATIC_BASE_URL", "/app/static").strip()
    return static_base.rstrip("/") + "/images"


def _manifest() -> dict:
    """Load the manifest, refreshing automatically when the file changes."""
    try:
        mtime = MANIFEST_PATH.stat().st_mtime
    except OSError:
        return {}
    if _manifest_cache["mtime"] != mtime:
        try:
            data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            data = {}
        _manifest_cache.update(mtime=mtime, data=data)
    return _manifest_cache["data"]


def _widths(manifest: dict) -> tuple[int, ...]:
    values = (manifest.get("defaults") or {}).get("widths") or DEFAULT_WIDTHS
    return tuple(int(value) for value in values)


def _formats(manifest: dict) -> tuple[str, ...]:
    values = (manifest.get("defaults") or {}).get("formats") or DEFAULT_FORMATS
    return tuple(str(value) for value in values)


# ---------------------------------------------------------------------------
# Asset model
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class ImageAsset:
    key: str
    base: str
    alt_bn: str
    alt_en: str
    category: str
    credit: str
    license: str
    license_url: str
    source: str
    color: str
    width: int
    height: int
    widths: tuple[int, ...]
    formats: tuple[str, ...]
    available: bool

    def alt(self, lang: str = "bn") -> str:
        return self.alt_bn if lang == "bn" else self.alt_en


def _asset_from_entry(
    key: str, entry: dict, manifest: dict, *, available: Optional[bool] = None
) -> ImageAsset:
    widths = _widths(manifest)
    formats = _formats(manifest)
    base = str(entry.get("file") or f"products/{key}")
    if available is None:
        available = any(
            (IMAGES_DIR / f"{base}-{width}.{fmt}").is_file()
            for width in widths
            for fmt in formats
        )
    alt = entry.get("alt") or {}
    return ImageAsset(
        key=key,
        base=base,
        alt_bn=str(alt.get("bn") or entry.get("alt_bn") or key),
        alt_en=str(alt.get("en") or entry.get("alt_en") or key),
        category=str(entry.get("category") or ""),
        credit=str(entry.get("credit") or "Wikimedia Commons"),
        license=str(entry.get("license") or ""),
        license_url=str(entry.get("license_url") or ""),
        source=str(entry.get("source") or ""),
        color=str(entry.get("color") or FALLBACK_COLOR),
        width=int(entry.get("width") or widths[-1]),
        height=int(entry.get("height") or round(widths[-1] * DEFAULT_ASPECT[1] / DEFAULT_ASPECT[0])),
        widths=widths,
        formats=formats,
        available=available,
    )


def _fallback_asset(key: str = "fallback", category: str = "") -> ImageAsset:
    widths = _widths(_manifest()) or DEFAULT_WIDTHS
    return ImageAsset(
        key=key,
        base="",
        alt_bn="কৃষিপণ্যের ছবি",
        alt_en="Agricultural product image",
        category=category,
        credit="",
        license="",
        license_url="",
        source="",
        color=FALLBACK_COLOR,
        width=widths[-1],
        height=round(widths[-1] * DEFAULT_ASPECT[1] / DEFAULT_ASPECT[0]),
        widths=widths,
        formats=_formats(_manifest()) or DEFAULT_FORMATS,
        available=False,
    )


# ---------------------------------------------------------------------------
# Resolver
# ---------------------------------------------------------------------------
def resolve(
    key: Optional[str] = None, category: Optional[str] = None
) -> ImageAsset:
    """Resolve a product id / category id to a usable image asset."""
    manifest = _manifest()
    assets: dict = manifest.get("assets") or {}
    aliases: dict = manifest.get("aliases") or {}
    categories: dict = manifest.get("categories") or {}

    candidates: list[str] = []
    if key:
        candidates.append(str(key))
        alias = aliases.get(str(key))
        if alias:
            candidates.append(str(alias))
        if str(key) in categories:  # a category id was passed as the key
            candidates.append(str(categories[str(key)]))
        entry = assets.get(str(key))
        if entry and entry.get("category"):
            mapped = categories.get(str(entry["category"]))
            if mapped:
                candidates.append(str(mapped))
    if category:
        mapped = categories.get(str(category))
        if mapped:
            candidates.append(str(mapped))
        if str(category) in categories:  # category passed in the key slot
            candidates.append(str(categories[str(category)]))

    seen: set[str] = set()
    for candidate in candidates:
        if candidate in seen:
            continue
        seen.add(candidate)
        entry = assets.get(candidate)
        if not entry:
            continue
        asset = _asset_from_entry(candidate, entry, manifest)
        if asset.available:
            return asset

    fallback_key = candidates[-1] if candidates else "fallback"
    return _fallback_asset(fallback_key, str(category or ""))


def gallery(key: Optional[str] = None, category: Optional[str] = None) -> list[ImageAsset]:
    """Every available image for a product (primary first)."""
    manifest = _manifest()
    primary = resolve(key, category)
    keys = [primary.key]
    keys.extend((manifest.get("gallery") or {}).get(primary.key, []))
    images: list[ImageAsset] = []
    for image_key in keys:
        asset = resolve(image_key)
        if asset.available and asset.key not in {item.key for item in images}:
            images.append(asset)
    return images


# ---------------------------------------------------------------------------
# Rendering helpers
# ---------------------------------------------------------------------------
def _variant_path(asset: ImageAsset, width: int, fmt: str) -> Path:
    return IMAGES_DIR / f"{asset.base}-{width}.{fmt}"


def _variant_url(asset: ImageAsset, width: int, fmt: str) -> str:
    """URL with a file-mtime cache key so replacements invalidate instantly."""
    url = f"{image_base_url()}/{asset.base}-{width}.{fmt}"
    try:
        version = int(_variant_path(asset, width, fmt).stat().st_mtime)
    except OSError:
        version = 0
    return f"{url}?v={version}" if version else url


def _fallback_data_uri(category: str = "") -> str:
    """Small inline SVG so a missing photo never becomes a broken icon."""
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300">'
        '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#f2faf0"/><stop offset="1" stop-color="#d7efd3"/>'
        "</linearGradient></defs>"
        '<rect width="400" height="300" fill="url(#g)"/>'
        '<circle cx="200" cy="150" r="66" fill="#ffffff" opacity=".65"/>'
        '<g transform="translate(164 114) scale(3)" fill="none" stroke="#15803d" '
        'stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M11 20a10 10 0 0010-10 25.9 25.9 0 00-1.04-7.281 1 1 0 00-1.755-.325C15.833 5.5 13 5.5 9.8 6.1A7 7 0 0011 20"/>'
        '<path d="M2 21a5 5 0 012.911-4.544C7.613 15.212 8.351 15.24 11 13"/>'
        "</g></svg>"
    )
    return "data:image/svg+xml," + urllib.parse.quote(svg, safe="")


def _srcset(asset: ImageAsset, fmt: str) -> str:
    pairs = []
    for width in asset.widths:
        if _variant_path(asset, width, fmt).is_file():
            pairs.append(f"{_variant_url(asset, width, fmt)} {width}w")
    return ", ".join(pairs)


def picture(
    key: Optional[str] = None,
    *,
    category: Optional[str] = None,
    lang: str = "bn",
    alt: Optional[str] = None,
    sizes: str = "(max-width: 640px) 92vw, (max-width: 1024px) 45vw, 300px",
    css_class: str = "ag-picture",
    img_class: str = "ag-picture-img",
    priority: bool = False,
    extra_attrs: str = "",
) -> str:
    """Render a responsive ``<picture>`` with AVIF/WebP/JPEG sources.

    Images are lazy-loaded, declare intrinsic dimensions (no layout shift), and
    fall back to an inline SVG when the manifest entry or files are missing.
    """
    asset = resolve(key, category)
    alt_text = html.escape(alt or asset.alt(lang), quote=True)
    loading = "eager" if priority else "lazy"
    fetch = ' fetchpriority="high"' if priority else ""

    if not asset.available:
        data = _fallback_data_uri(category or asset.category)
        return (
            f'<picture class="{css_class} ag-picture-fallback">'
            f'<img class="{img_class}" src="{data}" alt="{alt_text}" '
            f'width="{asset.width}" height="{asset.height}" loading="{loading}" '
            f'decoding="async"{fetch} style="background-color:{asset.color}"{extra_attrs}>'
            "</picture>"
        )

    sources = []
    for fmt in asset.formats:
        if fmt == "jpg":
            continue
        srcset = _srcset(asset, fmt)
        if srcset:
            sources.append(
                f'<source type="{_MIME.get(fmt, "image/" + fmt)}" '
                f'srcset="{srcset}" sizes="{html.escape(sizes, quote=True)}">'
            )

    jpg_srcset = _srcset(asset, "jpg")
    fallback_width = next(
        (width for width in asset.widths if _variant_path(asset, width, "jpg").is_file()),
        asset.widths[0],
    )
    fallback_src = _variant_url(asset, fallback_width, "jpg")
    srcset_attr = f' srcset="{jpg_srcset}"' if jpg_srcset else ""

    return (
        f'<picture class="{css_class}">'
        + "".join(sources)
        + f'<img class="{img_class}" src="{fallback_src}"{srcset_attr} '
        f'sizes="{html.escape(sizes, quote=True)}" width="{asset.width}" '
        f'height="{asset.height}" alt="{alt_text}" loading="{loading}" '
        f'decoding="async"{fetch} style="background-color:{asset.color}"{extra_attrs}>'
        "</picture>"
    )


def image_url(
    key: Optional[str] = None,
    *,
    category: Optional[str] = None,
    width: Optional[int] = None,
    fmt: str = "jpg",
) -> str:
    """Direct URL for contexts that need one (``st.image``, CSS, e-mails)."""
    asset = resolve(key, category)
    if not asset.available:
        return _fallback_data_uri(category or asset.category)
    target = width or asset.widths[-1]
    if not _variant_path(asset, target, fmt).is_file():
        target = next(
            (
                candidate
                for candidate in reversed(asset.widths)
                if _variant_path(asset, candidate, fmt).is_file()
            ),
            asset.widths[0],
        )
    return _variant_url(asset, target, fmt)


def credits_html(keys: Iterable[Optional[str]], lang: str = "bn") -> str:
    """Attribution panel for every photo actually shown on the page."""
    title = "ছবির স্বীকৃতি" if lang == "bn" else "Image credits"
    note = (
        "ছবিগুলো Wikimedia Commons থেকে সংগৃহীত এবং সংশ্লিষ্ট লাইসেন্সের অধীন।"
        if lang == "bn"
        else "Photographs sourced from Wikimedia Commons under the licences shown."
    )
    seen: dict[str, ImageAsset] = {}
    for key in keys:
        asset = resolve(key)
        if asset.available and asset.key not in seen:
            seen[asset.key] = asset
    if not seen:
        return ""

    rows = []
    for asset in seen.values():
        label = html.escape(asset.alt(lang))
        credit = html.escape(asset.credit)
        licence = html.escape(asset.license)
        source = html.escape(asset.source, quote=True)
        licence_url = html.escape(asset.license_url, quote=True)
        licence_html = (
            f'<a href="{licence_url}" target="_blank" rel="noopener noreferrer">{licence}</a>'
            if licence_url
            else licence
        )
        source_html = (
            f'<a href="{source}" target="_blank" rel="noopener noreferrer">{label}</a>'
            if source
            else label
        )
        rows.append(
            f'<li><span class="ag-credit-name">{source_html}</span>'
            f'<span class="ag-credit-meta">{credit} · {licence_html}</span></li>'
        )

    return (
        '<details class="ag-credits">'
        f"<summary>{title}</summary>"
        f'<ul>{"".join(rows)}</ul><p>{note}</p>'
        "</details>"
    )
