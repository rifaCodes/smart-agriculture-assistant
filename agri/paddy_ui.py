"""UI builders for the Paddy Varieties catalog cards and dynamic details view.

All markup reuses the Concept 1 (Modern Bio-Agri) CSS classes from ``agri/theme.py``
and resolves every photograph through ``agri/media.py`` (``static/images/manifest.json``).
"""

from __future__ import annotations

import html
import urllib.parse
from typing import Any

from .i18n import t
from .icons import icon
from .media import picture, resolve
from .varieties import (
    localized,
    season_guidance,
    season_labels,
    variety_gallery_keys,
)


def paddy_variety_card(
    variety: dict[str, Any],
    *,
    lang: str = "bn",
    district: str = "rajshahi",
) -> str:
    """Interactive clickable card for a single paddy variety."""
    vid = str(variety["id"])
    img_meta = variety.get("image") or {}
    primary_key = img_meta.get("primary") or "paddy"

    name_bn = localized(variety.get("name"), "bn", vid)
    name_en = localized(variety.get("name"), "en", vid)
    primary_name, secondary_name = (
        (name_bn, name_en) if lang == "bn" else (name_en, name_bn)
    )
    subtitle = localized(variety.get("subtitle"), lang)

    seasons = season_labels(variety.get("seasons") or [], lang)
    pills = "".join(
        f'<span class="ag-pill ag-pill-season">{icon("sun", 11)}{html.escape(s)}</span>'
        for s in seasons
    )
    types = variety.get("types") or []
    if types:
        first_type = localized(types[0], lang)
        if first_type:
            pills += f'<span class="ag-pill ag-pill-amber">{html.escape(first_type)}</span>'

    stats = variety.get("stats") or {}
    price_kg = localized(stats.get("price_kg"), lang)
    price_maund = localized(stats.get("price_maund"), lang)
    price_block = ""
    if price_kg or price_maund:
        maund_html = (
            f'<span class="ag-variety-price-sub">{html.escape(price_maund)}</span>'
            if price_maund
            else ""
        )
        price_block = (
            f'<div class="ag-variety-price-row">'
            f'<span class="ag-variety-price">{html.escape(price_kg or price_maund)}</span>'
            f"{maund_html if price_kg else ''}"
            f"</div>"
        )

    mini_parts = []
    yield_stat = localized(stats.get("yield"), lang)
    dur_stat = localized(stats.get("duration"), lang)
    if yield_stat:
        mini_parts.append(yield_stat)
    elif dur_stat:
        mini_parts.append(dur_stat)
    mini_text = html.escape(" · ".join(mini_parts))

    query = urllib.parse.urlencode(
        {"variety": vid, "lang": lang, "district": district}
    )
    image = picture(
        primary_key,
        category="grain",
        lang=lang,
        sizes="(max-width: 560px) 92vw, (max-width: 960px) 46vw, 340px",
    )

    return f"""
    <a class="ag-variety-card" href="?{query}" target="_self" aria-label="{html.escape(primary_name, quote=True)}">
      <div class="ag-variety-media">
        {image}
        <div class="ag-variety-pills">{pills}</div>
      </div>
      <div class="ag-variety-body">
        <h3 class="ag-variety-title">{html.escape(primary_name)}</h3>
        <div class="ag-variety-alt">{html.escape(secondary_name)}</div>
        <p class="ag-variety-sub">{html.escape(subtitle)}</p>
        {price_block}
        <div class="ag-variety-foot">
          <span class="ag-variety-stat-mini">{mini_text}</span>
          <span class="ag-variety-cta">{html.escape(t("paddy_view_details", lang))} {icon("arrow-right", 14)}</span>
        </div>
      </div>
    </a>
    """


def paddy_variety_hero(variety: dict[str, Any], lang: str = "bn") -> str:
    """High-impact hero header for the selected paddy variety."""
    img_meta = variety.get("image") or {}
    primary_key = img_meta.get("primary") or "paddy"
    is_specific = bool(img_meta.get("variety_specific", False))

    name_bn = localized(variety.get("name"), "bn")
    name_en = localized(variety.get("name"), "en")
    primary_name, secondary_name = (
        (name_bn, name_en) if lang == "bn" else (name_en, name_bn)
    )
    aka = localized(variety.get("aka"), lang)
    if aka:
        secondary_name = f"{secondary_name} · {aka}"

    origin = localized(variety.get("origin"), lang)
    facts = variety.get("facts") or {}
    desc = localized(facts.get("description"), lang)

    type_pills = "".join(
        f'<span class="ag-pill ag-pill-emerald">{icon("wheat", 12)}{html.escape(localized(tp, lang))}</span>'
        for tp in (variety.get("types") or [])
    )
    seasons = season_labels(variety.get("seasons") or [], lang)
    season_pills = "".join(
        f'<span class="ag-pill ag-pill-gold">{icon("sun", 12)}{html.escape(s)}</span>'
        for s in seasons
    )

    stats = variety.get("stats") or {}
    unavailable_short = "তথ্য পাওয়া যায়নি" if lang == "bn" else "Data unavailable"
    price_kg = localized(stats.get("price_kg"), lang)
    price_maund = localized(stats.get("price_maund"), lang)
    price_val = price_kg or unavailable_short
    price_cls = "" if price_kg else " is-empty"
    price_sub_html = (
        f'<div class="ag-vd-kpi-sub">{html.escape(price_maund)}</div>'
        if price_maund
        else ""
    )
    dur_val = localized(stats.get("duration"), lang) or unavailable_short
    dur_cls = "" if localized(stats.get("duration"), lang) else " is-empty"
    yield_val = localized(stats.get("yield"), lang) or unavailable_short
    yield_cls = "" if localized(stats.get("yield"), lang) else " is-empty"
    season_val = ", ".join(seasons) if seasons else unavailable_short
    season_cls = "" if seasons else " is-empty"

    photo_badge_text = t(
        "paddy_badge_variety_photo" if is_specific else "paddy_badge_rep_photo", lang
    )
    photo_badge_icon = "badge-check" if is_specific else "file-image"
    rep_note = (
        ""
        if is_specific
        else f'<p class="ag-vd-photo-note">{icon("info", 14)}<span>{html.escape(t("paddy_photo_note_rep", lang))}</span></p>'
    )

    hero_img = picture(
        primary_key,
        category="grain",
        lang=lang,
        sizes="(max-width: 960px) 94vw, 540px",
        priority=True,
    )

    return f"""
    <section class="ag-vd-hero">
      <div>
        <div class="ag-vd-media-wrap">
          {hero_img}
          <span class="ag-vd-photo-tag">{icon(photo_badge_icon, 13)} {html.escape(photo_badge_text)}</span>
        </div>
        {rep_note}
      </div>
      <div class="ag-vd-info">
        <div class="ag-vd-badges">{type_pills}{season_pills}</div>
        <div>
          <h1 class="ag-vd-title">{html.escape(primary_name)}</h1>
          <div class="ag-vd-subtitle-name">{html.escape(secondary_name)}</div>
        </div>
        <div class="ag-vd-origin">{icon("sprout", 15)}<span>{html.escape(t("paddy_lbl_origin", lang))}: {html.escape(origin)}</span></div>
        <p class="ag-vd-lead">{html.escape(desc)}</p>
        <div class="ag-vd-kpis">
          <div class="ag-vd-kpi ag-vd-kpi-price">
            <div class="ag-vd-kpi-k">{icon("trending-up", 13)}<span>{html.escape(t("paddy_lbl_price", lang))}</span></div>
            <div class="ag-vd-kpi-v{price_cls}">{html.escape(price_val)}</div>
            {price_sub_html}
          </div>
          <div class="ag-vd-kpi">
            <div class="ag-vd-kpi-k">{icon("clock", 13)}<span>{html.escape(t("paddy_lbl_duration", lang))}</span></div>
            <div class="ag-vd-kpi-v{dur_cls}">{html.escape(dur_val)}</div>
          </div>
          <div class="ag-vd-kpi">
            <div class="ag-vd-kpi-k">{icon("wheat", 13)}<span>{html.escape(t("paddy_lbl_yield", lang))}</span></div>
            <div class="ag-vd-kpi-v{yield_cls}">{html.escape(yield_val)}</div>
          </div>
          <div class="ag-vd-kpi">
            <div class="ag-vd-kpi-k">{icon("sun", 13)}<span>{html.escape(t("paddy_lbl_season", lang))}</span></div>
            <div class="ag-vd-kpi-v{season_cls}">{html.escape(season_val)}</div>
          </div>
        </div>
      </div>
    </section>
    """


def _spec_card(
    icon_name: str,
    title: str,
    body: str | None,
    lang: str,
    *,
    gold: bool = False,
    badge: str = "",
) -> str:
    icon_cls = "ag-vd-card-icon gold" if gold else "ag-vd-card-icon"
    badge_html = (
        f'<span class="ag-pill ag-pill-muted">{html.escape(badge)}</span>'
        if badge
        else ""
    )
    if body:
        body_html = f'<p class="ag-vd-card-body">{html.escape(body)}</p>'
    else:
        body_html = f'<p class="ag-vd-card-body is-empty">{html.escape(t("paddy_data_unavailable", lang))}</p>'

    return f"""
    <article class="ag-vd-card">
      <div class="ag-vd-card-head">
        <h3 class="ag-vd-card-title">
          <span class="{icon_cls}">{icon(icon_name, 16)}</span>
          <span>{html.escape(title)}</span>
        </h3>
        {badge_html}
      </div>
      {body_html}
    </article>
    """


def paddy_overview_grid(variety: dict[str, Any], lang: str = "bn") -> str:
    """Grid of variety traits: price, grain, duration, yield, soil/climate, disease/pest, market."""
    facts = variety.get("facts") or {}
    stats = variety.get("stats") or {}
    market_parts = [
        p
        for p in (
            localized(stats.get("price_note"), lang),
            localized(facts.get("market"), lang),
        )
        if p
    ]
    market_text = " ".join(market_parts) or None
    cards = [
        _spec_card("wheat", t("paddy_lbl_grain", lang), localized(facts.get("grain"), lang) or None, lang),
        _spec_card("clock", t("paddy_lbl_duration", lang), localized(facts.get("duration"), lang) or None, lang, gold=True),
        _spec_card("trending-up", t("paddy_lbl_yield", lang), localized(facts.get("yield"), lang) or None, lang),
        _spec_card("cloud-sun", t("paddy_lbl_soil", lang), localized(facts.get("soil_climate"), lang) or None, lang, gold=True),
        _spec_card("shield-check", t("paddy_lbl_disease", lang), localized(facts.get("disease_pest"), lang) or None, lang),
        _spec_card("package", t("paddy_lbl_market", lang), market_text, lang, gold=True),
    ]
    return f'<div class="ag-vd-spec-grid">{"".join(cards)}</div>'


def paddy_cultivation_grid(variety: dict[str, Any], lang: str = "bn") -> str:
    """Grid of cultivation, fertilizer, irrigation, and harvesting guidance.

    Uses variety-specific facts when verified; otherwise falls back to clearly
    labelled general BRRI season guidance (or marks data unavailable if no
    single season applies).
    """
    facts = variety.get("facts") or {}
    seasons = variety.get("seasons") or []
    season_badge = t("paddy_season_guide_badge", lang)

    def _resolve_field(field: str) -> tuple[str | None, str]:
        direct = localized(facts.get(field), lang)
        if direct:
            return direct, ""
        general = season_guidance(seasons, field, lang)
        if general:
            return general, season_badge
        return None, ""

    cult_text, cult_badge = _resolve_field("cultivation")
    fert_text, fert_badge = _resolve_field("fertilizer")
    irr_text, irr_badge = _resolve_field("irrigation")
    harv_text, harv_badge = _resolve_field("harvest")

    cards = [
        _spec_card("sprout", t("paddy_lbl_cultivation", lang), cult_text, lang, badge=cult_badge),
        _spec_card("flask-conical", t("paddy_lbl_fertilizer", lang), fert_text, lang, gold=True, badge=fert_badge),
        _spec_card("droplets", t("paddy_lbl_irrigation", lang), irr_text, lang, badge=irr_badge),
        _spec_card("sun", t("paddy_lbl_harvest", lang), harv_text, lang, gold=True, badge=harv_badge),
    ]
    return f'<div class="ag-vd-spec-grid">{"".join(cards)}</div>'


def paddy_photo_gallery(variety: dict[str, Any], lang: str = "bn") -> str:
    """Responsive gallery of authentic paddy grain, field, and harvest photographs."""
    items = variety_gallery_keys(variety)
    kind_labels = {
        "variety": (t("paddy_gallery_variety", lang), ""),
        "representative": (t("paddy_gallery_rep", lang), ""),
        "cultivation": (t("paddy_gallery_cult", lang), " cult"),
    }

    tiles = []
    for entry in items:
        key = entry["key"]
        kind = entry["kind"]
        asset = resolve(key, "grain")
        caption = asset.alt(lang)
        tag_text, tag_cls = kind_labels.get(kind, (t("paddy_gallery_cult", lang), " cult"))
        img = picture(
            key,
            category="grain",
            lang=lang,
            sizes="(max-width: 560px) 92vw, (max-width: 960px) 46vw, 280px",
        )
        tiles.append(
            f"""
            <figure class="ag-vd-gal-item" style="margin:0;">
              <div class="ag-vd-gal-media">{img}</div>
              <figcaption class="ag-vd-gal-cap">
                <span class="ag-vd-gal-kind{tag_cls}">{html.escape(tag_text)}</span>
                <p class="ag-vd-gal-text">{html.escape(caption)}</p>
              </figcaption>
            </figure>
            """
        )
    return f'<div class="ag-vd-gallery">{"".join(tiles)}</div>'


def paddy_sources_bar(variety: dict[str, Any], lang: str = "bn") -> str:
    """Reference sources bar for transparency and agricultural verification."""
    sources = variety.get("sources") or []
    if not sources:
        return ""
    links = "".join(
        f'<a href="{html.escape(str(src["url"]), quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(str(src["label"]))}</a>'
        for src in sources
        if src.get("url") and src.get("label")
    )
    if not links:
        return ""
    return (
        f'<div class="ag-vd-sources">'
        f'{icon("list-checks", 15)}<strong>{html.escape(t("paddy_lbl_sources", lang))}:</strong>'
        f"{links}</div>"
    )
