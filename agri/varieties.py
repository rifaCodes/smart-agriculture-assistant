"""Data access layer for Paddy Varieties (ধানের জাত).

Loads verified variety records, season cultivation guidance, and shared
cultivation-stage gallery keys from ``data/paddy_varieties.json`` with
mtime-based caching so edits to the JSON file take effect without restarting.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Optional

ROOT = Path(__file__).resolve().parent.parent
VARIETIES_PATH = ROOT / "data" / "paddy_varieties.json"

_cache: dict[str, Any] = {"mtime": None, "data": {}}


def _load() -> dict[str, Any]:
    try:
        mtime = VARIETIES_PATH.stat().st_mtime
    except OSError:
        return {}
    if _cache["mtime"] != mtime:
        try:
            data = json.loads(VARIETIES_PATH.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            data = {}
        _cache.update(mtime=mtime, data=data)
    return _cache["data"]


def list_varieties() -> list[dict[str, Any]]:
    """Return every paddy variety record in display order."""
    return list(_load().get("varieties") or [])


def get_variety(variety_id: Optional[str]) -> Optional[dict[str, Any]]:
    """Look up a single paddy variety by its unique ID."""
    if not variety_id:
        return None
    target = str(variety_id).strip().lower()
    for item in _load().get("varieties") or []:
        if str(item.get("id", "")).lower() == target:
            return item
    return None


def localized(value: Any, lang: str = "bn", fallback: str = "") -> str:
    """Extract the localized string from a ``{"bn": ..., "en": ...}`` mapping."""
    if value is None:
        return fallback
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        text = value.get(lang) or value.get("en") or value.get("bn")
        return str(text) if text else fallback
    return str(value)


def season_labels(seasons: list[str], lang: str = "bn") -> list[str]:
    """Return localized season names (Aus / Aman / Boro)."""
    table = (_load().get("labels") or {}).get("seasons") or {}
    return [localized(table.get(s, s), lang, s) for s in seasons]


def season_guidance(seasons: list[str], field: str, lang: str = "bn") -> Optional[str]:
    """Return general BRRI season guidance for a field when variety-specific data is null."""
    guidance = _load().get("season_guidance") or {}
    for season in seasons:
        entry = guidance.get(season)
        if entry and entry.get(field):
            text = localized(entry[field], lang)
            if text:
                return text
    return None


def variety_gallery_keys(variety: dict[str, Any]) -> list[dict[str, Any]]:
    """Build ordered gallery items (primary, variety-specific extras, cultivation stages).

    Each item is ``{"key": str, "kind": "variety" | "representative" | "cultivation"}``.
    """
    img = variety.get("image") or {}
    primary = img.get("primary") or "paddy"
    is_specific = bool(img.get("variety_specific", False))
    items: list[dict[str, Any]] = []
    seen: set[str] = set()

    def _add(key: str, kind: str) -> None:
        if key and key not in seen:
            seen.add(key)
            items.append({"key": key, "kind": kind})

    _add(primary, "variety" if is_specific else "representative")
    for extra in img.get("gallery") or []:
        _add(extra, "variety" if is_specific else "representative")
    for cult_key in _load().get("shared_gallery") or []:
        _add(cult_key, "cultivation")

    return items
