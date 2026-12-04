"""UI builders for Dynamic ML features (Recommender cards, Top-3 bars, Registry)."""

from __future__ import annotations

import html
import urllib.parse
from typing import Any

from .i18n import t, to_bangla_digits
from .icons import icon
from .media import picture


def _fmt_num(val: Any, lang: str) -> str:
    text = str(val)
    return to_bangla_digits(text) if lang == "bn" else text


def ml_recommendation_cards(
    recommendations: list[dict[str, Any]],
    *,
    lang: str = "bn",
    district: str = "rajshahi",
) -> str:
    """Render Top-3 ML-recommended paddy varieties with clickable detail links."""
    cards = []
    for rank, rec in enumerate(recommendations, start=1):
        vid = str(rec["variety_id"])
        query = urllib.parse.urlencode(
            {"variety": vid, "lang": lang, "district": district}
        )
        img = picture(
            rec.get("image_key", "paddy"),
            category="grain",
            lang=lang,
            sizes="(max-width: 720px) 92vw, 340px",
        )
        rank_badge = (
            f"#{_fmt_num(rank, lang)} "
            + (t("ml_best_match", lang) if rank == 1 else t("ml_match_alt", lang))
        )
        match_disp = f"{_fmt_num(rec['match_pct'], lang)}%"
        yield_disp = (
            f"{_fmt_num(rec['predicted_yield_tha'], lang)} "
            + ("টন/হেক্টর" if lang == "bn" else "t/ha")
        )
        price_disp = rec.get("price_kg") or ""
        price_row = (
            f'<div class="ag-ml-rec-price">{html.escape(price_disp)}</div>'
            if price_disp
            else ""
        )
        top_cls = " ag-ml-rec-top" if rank == 1 else ""

        cards.append(
            f"""
            <a class="ag-ml-rec-card{top_cls}" href="?{query}" target="_self">
              <div class="ag-ml-rec-media">
                {img}
                <span class="ag-ml-rank-pill">{html.escape(rank_badge)}</span>
                <span class="ag-ml-score-pill">{icon("sparkles", 11)} {html.escape(match_disp)}</span>
              </div>
              <div class="ag-ml-rec-body">
                <h3 class="ag-variety-title">{html.escape(rec["name"])}</h3>
                <div class="ag-variety-alt">{html.escape(rec["name_alt"])}</div>
                <p class="ag-variety-sub">{html.escape(rec.get("subtitle", ""))}</p>
                <div class="ag-ml-rec-metrics">
                  <div>
                    <span>{html.escape(t("ml_pred_yield", lang))}</span>
                    <strong>{html.escape(yield_disp)}</strong>
                  </div>
                  <div>
                    <span>{html.escape(t("ml_match_score", lang))}</span>
                    <strong>{html.escape(match_disp)}</strong>
                  </div>
                </div>
                {price_row}
                <div class="ag-variety-foot">
                  <span class="ag-variety-stat-mini">{html.escape(rec.get("duration") or "")}</span>
                  <span class="ag-variety-cta">{html.escape(t("paddy_view_details", lang))} {icon("arrow-right", 14)}</span>
                </div>
              </div>
            </a>
            """
        )
    return f'<div class="ag-ml-rec-grid">{"".join(cards)}</div>'


def ml_feature_drivers_card(
    drivers: list[dict[str, Any]], lang: str = "bn"
) -> str:
    """Horizontal bar breakdown of top RandomForest feature importances."""
    if not drivers:
        return ""
    rows = []
    for d in drivers:
        pct = max(2.0, min(100.0, float(d["weight_pct"])))
        pct_disp = f"{_fmt_num(d['weight_pct'], lang)}%"
        rows.append(
            f"""
            <div class="ag-ml-bar-row">
              <div class="ag-ml-bar-head">
                <span>{html.escape(d["label"])}</span>
                <strong>{html.escape(pct_disp)}</strong>
              </div>
              <div class="ag-ml-bar-track">
                <div class="ag-ml-bar-fill" style="width:{pct:.1f}%;"></div>
              </div>
            </div>
            """
        )
    return f"""
    <div class="ag-ml-panel">
      <div class="ag-ml-panel-head">{icon("gauge", 16)}<span>{html.escape(t("ml_drivers_title", lang))}</span></div>
      <div class="ag-ml-bars">{"".join(rows)}</div>
    </div>
    """


def disease_top_predictions_card(
    top_predictions: list[dict[str, Any]], lang: str = "bn"
) -> str:
    """Top-3 class probability bars for the Plant Disease Scanner."""
    if not top_predictions:
        return ""
    rows = []
    for i, item in enumerate(top_predictions):
        pct = max(2.0, min(100.0, float(item["confidence"])))
        pct_disp = f"{_fmt_num(item['confidence'], lang)}%"
        fill_cls = "ag-ml-bar-fill" if i == 0 else "ag-ml-bar-fill muted"
        rows.append(
            f"""
            <div class="ag-ml-bar-row">
              <div class="ag-ml-bar-head">
                <span>{html.escape(str(item["name"]))}</span>
                <strong>{html.escape(pct_disp)}</strong>
              </div>
              <div class="ag-ml-bar-track">
                <div class="{fill_cls}" style="width:{pct:.1f}%;"></div>
              </div>
            </div>
            """
        )
    return f"""
    <div class="ag-ml-panel" style="margin-top:.7rem;">
      <div class="ag-ml-panel-head">{icon("bar-chart-3", 15)}<span>{html.escape(t("scan_top3_title", lang))}</span></div>
      <div class="ag-ml-bars">{"".join(rows)}</div>
    </div>
    """


def model_registry_cards(models: list[dict[str, Any]], lang: str = "bn") -> str:
    """Dynamic status cards for every model registered in ``models/registry.json``."""
    items = []
    for m in models:
        active = bool(m.get("available"))
        badge_cls = "ag-pill ag-pill-emerald" if active else "ag-pill ag-pill-gold"
        badge_text = t("ml_status_active" if active else "ml_status_fallback", lang)

        metrics = m.get("metrics") or {}
        metric_pills = []
        if "accuracy" in metrics:
            metric_pills.append(f"Acc: {_fmt_num(round(metrics['accuracy'] * 100, 1), lang)}%")
        if "macro_f1" in metrics:
            metric_pills.append(f"F1: {_fmt_num(metrics['macro_f1'], lang)}")
        if "r2" in metrics:
            metric_pills.append(f"R²: {_fmt_num(metrics['r2'], lang)}")
        if "mae_tha" in metrics:
            metric_pills.append(f"MAE: ±{_fmt_num(metrics['mae_tha'], lang)} t/ha")
        if "topics" in metrics:
            metric_pills.append(f"Topics: {_fmt_num(metrics['topics'], lang)}")
        metrics_html = "".join(
            f'<span class="ag-pill ag-pill-muted">{html.escape(mp)}</span>'
            for mp in metric_pills
        )

        items.append(
            f"""
            <article class="ag-vd-card">
              <div class="ag-vd-card-head">
                <h3 class="ag-vd-card-title">
                  <span class="ag-vd-card-icon">{icon("activity", 15)}</span>
                  <span>{html.escape(str(m.get("name", m["id"])))}</span>
                </h3>
                <span class="{badge_cls}">{html.escape(badge_text)}</span>
              </div>
              <p class="ag-vd-card-body" style="font-size:.8rem;color:var(--ag-muted);">
                {html.escape(str(m.get("algorithm", "")))} · v{html.escape(str(m.get("version", "1.0")))}
              </p>
              <div class="ag-vd-badges">{metrics_html}</div>
            </article>
            """
        )
    return f'<div class="ag-vd-spec-grid">{"".join(items)}</div>'
