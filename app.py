"""Smart Agriculture Assistant & Management System — Concept 1 (Modern Bio-Agri).

Run with:  streamlit run app.py

Features:
- Concept 1 Modern Bio-Agri Design System (Bio-Emerald & Harvest Amber).
- Dual language support (🇧🇩 বাংলা / 🇬🇧 English) for Bangladeshi farmers.
- Siri-inspired Voice AI Assistant with glowing orb & animated audio waveforms.
- Dynamic regional district telemetry (Rajshahi, Bogura, Rangpur, Jessore, etc.).
- Interactive plant disease scanner with instant leaf sample presets.
- Category-filterable verified dealer network with direct click-to-call.
"""

import html
import io

import streamlit as st
from PIL import Image

from agri.advisor import get_crop_advice, get_crop_advice_detailed
from agri.charts import market_forecast_summary, market_trend_chart
from agri.data import (
    DISTRICT_OPTIONS,
    SAMPLE_LEAF_PRESETS,
    SAMPLE_MARKET,
    PADDY_CATALOG,
    VERIFIED_DEALERS,
    get_district_weather,
)
from agri.disease import predict_disease
from agri.i18n import (
    QUICK_QUESTIONS_BILINGUAL,
    t,
    to_bangla_digits,
    to_english_digits,
)
from agri.icons import icon
from agri.media import credits_html
from agri.ml import list_models_status
from agri.ml.recommender import recommend_paddy
from agri.ml_ui import (
    disease_top_predictions_card,
    ml_feature_drivers_card,
    ml_recommendation_cards,
    model_registry_cards,
)
from agri.paddy_ui import (
    paddy_cultivation_grid,
    paddy_overview_grid,
    paddy_photo_gallery,
    paddy_sources_bar,
    paddy_variety_card,
    paddy_variety_hero,
)
from agri.selectors import render_district_picker, render_language_picker
from agri.varieties import get_variety, list_varieties, variety_gallery_keys
from agri.theme import (
    THEME_CSS,
    ai_orb_hero,
    alert,
    brand,
    compact_html,
    dealer_card,
    diagnosis_card,
    empty_state,
    hero,
    insight_card,
    market_card,
    section,
    showcase_card,
    sidebar_footer,
    sidebar_tip,
    weather_card,
)
from agri.voice import render_speech

# Optional microphone + speech-recognition libraries
try:
    from streamlit_mic_recorder import mic_recorder
    import speech_recognition as sr

    MIC_AVAILABLE = True
except Exception:
    MIC_AVAILABLE = False


# ==========================================
# PAGE CONFIGURATION & GLOBAL THEME
# ==========================================
if "lang" not in st.session_state:
    qp_lang = st.query_params.get("lang")
    st.session_state.lang = qp_lang if qp_lang in ("bn", "en") else "bn"

if "page" not in st.session_state:
    st.session_state.page = "dashboard"

if "district" not in st.session_state:
    qp_dist = st.query_params.get("district")
    st.session_state.district = qp_dist if qp_dist in DISTRICT_OPTIONS else "rajshahi"

if "lang_open" not in st.session_state:
    st.session_state.lang_open = False

if "ai_state" not in st.session_state:
    st.session_state.ai_state = "idle"

if "dealer_cat" not in st.session_state:
    st.session_state.dealer_cat = "all"

if "sample_leaf" not in st.session_state:
    st.session_state.sample_leaf = None

cur_lang = st.session_state.lang

st.set_page_config(
    page_title=t("app_title", cur_lang),
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)


def render_html(markup: str, **_: object) -> None:
    """Render compacted HTML so Streamlit does not treat indentation as code."""
    st.markdown(compact_html(markup), unsafe_allow_html=True)


render_html(f"<style>{THEME_CSS}</style>", unsafe_allow_html=True)


# ==========================================
# NAVIGATION & SIDEBAR
# ==========================================
def _set_query(text: str) -> None:
    """Quick-question callback: fill the text input before the next rerun."""
    st.session_state.query_input = text


def _set_leaf_preset(key: str) -> None:
    """Set selected sample leaf for instant diagnostic inspection."""
    st.session_state.sample_leaf = key


def _set_dealer_cat(cat: str) -> None:
    """Filter dealers by category."""
    st.session_state.dealer_cat = cat


def render_sidebar() -> None:
    lang = st.session_state.lang
    nav_items = [
        ("dashboard", t("nav_dashboard", lang), ":material/space_dashboard:"),
        ("ml_lab", t("nav_ml_lab", lang), ":material/psychology:"),
        ("advisory", t("nav_advisory", lang), ":material/smart_toy:"),
        ("scanner", t("nav_scanner", lang), ":material/biotech:"),
        ("dealers", t("nav_dealers", lang), ":material/storefront:"),
    ]

    with st.sidebar:
        render_html(brand(lang), unsafe_allow_html=True)

        # Language selection (modern compact picker)
        render_language_picker(lang)

        # Regional district selection (searchable, grouped picker)
        render_district_picker(lang)

        st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)

        for key, label, nav_icon in nav_items:
            active = st.session_state.page == key and not st.query_params.get("variety")
            if st.button(
                label,
                key=f"nav_{key}",
                icon=nav_icon,
                width="stretch",
                type="primary" if active else "secondary",
            ):
                if "variety" in st.query_params:
                    del st.query_params["variety"]
                st.session_state.page = key
                st.rerun()

        render_html(sidebar_tip(lang), unsafe_allow_html=True)
        render_html(sidebar_footer(lang), unsafe_allow_html=True)


# ==========================================
# SECTION 1: DASHBOARD (MARKET & WEATHER)
# ==========================================
def render_dashboard() -> None:
    lang = st.session_state.lang
    district = st.session_state.district
    dist_name = (
        DISTRICT_OPTIONS[district]["name_bn"]
        if lang == "bn"
        else DISTRICT_OPTIONS[district]["name_en"]
    )

    render_html(
        hero(
            "layout-dashboard",
            f"{t('dash_hero_badge', lang)} • {dist_name}",
            t("dash_hero_title", lang),
            t("dash_hero_sub", lang),
            [
                ("map-pin", dist_name),
                ("refresh-cw", t("dash_chip_refresh", lang)),
            ],
        ),
        unsafe_allow_html=True,
    )

    # Dynamic district weather stats (illustrated telemetry cards)
    weather_data = get_district_weather(district, lang=lang)
    render_html(
        section(
            "cloud-sun",
            t("weather_section_title", lang),
            t("weather_section_sub", lang),
        ),
        unsafe_allow_html=True,
    )
    weather_cards = "".join(weather_card(item, lang) for item in weather_data)
    render_html(
        f'<div class="ag-grid ag-grid-weather">{weather_cards}</div>',
        unsafe_allow_html=True,
    )

    render_html(
        section(
            "trending-up",
            t("paddy_section_title", lang),
            t("paddy_section_sub", lang),
        ),
        unsafe_allow_html=True,
    )
    # Dedicated Paddy (ধান) variety catalog loaded dynamically from data/paddy_varieties.json.
    # Every card uses its own authentic paddy image and opens the dynamic details view on click.
    varieties = list_varieties()
    paddy_cards = "".join(
        paddy_variety_card(variety, lang=lang, district=district)
        for variety in varieties
    )
    render_html(
        f'<div class="ag-variety-grid">{paddy_cards}</div>',
        unsafe_allow_html=True,
    )

    # Farm inputs & seasonal produce (same central image resolver)
    showcase_items = [
        ("seeds", "seed", "showcase_seeds"),
        ("fertilizer", "fertilizer", "showcase_fertilizer"),
        ("equipment", "equipment", "showcase_equipment"),
        ("tomato", "vegetable", "showcase_tomato"),
        ("mango", "fruit", "showcase_mango"),
        ("chili", "spice", "showcase_chili"),
    ]
    render_html(
        section(
            "package",
            t("showcase_title", lang),
            t("showcase_sub", lang),
        ),
        unsafe_allow_html=True,
    )
    showcase_tiles = "".join(
        showcase_card(
            product_id,
            t(title_key, lang),
            t(f"{title_key}_sub", lang),
            lang=lang,
            category=category,
        )
        for product_id, category, title_key in showcase_items
    )
    render_html(f'<div class="ag-showcase">{showcase_tiles}</div>', unsafe_allow_html=True)

    render_html(
        section(
            "bar-chart-3",
            t("chart_section_title", lang),
            t("chart_section_sub", lang),
        ),
        unsafe_allow_html=True,
    )
    chart_col, insight_col = st.columns([1.7, 1], gap="large")
    with chart_col:
        st.altair_chart(
            market_trend_chart(lang, include_forecast=True),
            use_container_width=True,
            theme=None,
        )
    with insight_col:
        fc_rows = market_forecast_summary(lang)
        paddy_fc = next((r for r in fc_rows if r["crop_key"] == "Paddy"), None)
        onion_fc = next((r for r in fc_rows if r["crop_key"] == "Onion"), None)
        if paddy_fc and onion_fc:
            p_sign = "+" if paddy_fc["delta_pct"] >= 0 else ""
            o_sign = "+" if onion_fc["delta_pct"] >= 0 else ""
            p_proj = to_bangla_digits(f"{paddy_fc['projected']:.2f}") if lang == "bn" else f"{paddy_fc['projected']:.2f}"
            p_pct = to_bangla_digits(f"{p_sign}{paddy_fc['delta_pct']:.1f}") if lang == "bn" else f"{p_sign}{paddy_fc['delta_pct']:.1f}"
            o_proj = to_bangla_digits(f"{onion_fc['projected']:.2f}") if lang == "bn" else f"{onion_fc['projected']:.2f}"
            o_pct = to_bangla_digits(f"{o_sign}{onion_fc['delta_pct']:.1f}") if lang == "bn" else f"{o_sign}{onion_fc['delta_pct']:.1f}"
            fc_line_1 = (
                f"ML ৭ দিনের পূর্বাভাস (ধান): সম্ভাব্য ৳{p_proj}/কেজি ({p_pct}%) — শুকনো ধান ধরে রাখলে লাভের সম্ভাবনা।"
                if lang == "bn"
                else f"ML 7-day forecast (Paddy): projected ৳{p_proj}/kg ({p_pct}%) — holding properly dried paddy looks favourable."
            )
            fc_line_2 = (
                f"ML ৭ দিনের পূর্বাভাস (পেঁয়াজ): সম্ভাব্য ৳{o_proj}/কেজি ({o_pct}%)।"
                if lang == "bn"
                else f"ML 7-day forecast (Onion): projected ৳{o_proj}/kg ({o_pct}%)."
            )
        else:
            fc_line_1, fc_line_2 = t("insight_1", lang), t("insight_2", lang)

        render_html(
            insight_card(
                f"{t('insight_title', lang)} · {t('ml_forecast_badge', lang)}",
                [
                    ("wheat", fc_line_1),
                    ("trending-up", fc_line_2),
                    ("sprout", t("insight_3", lang)),
                ],
            ),
            unsafe_allow_html=True,
        )

    render_html(
        alert(
            "info",
            t("dash_alert_title", lang),
            t("dash_alert_msg", lang),
        ),
        unsafe_allow_html=True,
    )

    # Attribution for the photography actually displayed above
    render_html(
        credits_html(
            [(v.get("image") or {}).get("primary", "paddy") for v in varieties]
            + [product_id for product_id, _, _ in showcase_items],
            lang=lang,
        ),
        unsafe_allow_html=True,
    )


# ==========================================
# PADDY VARIETY DETAILS VIEW (DYNAMIC BY ID)
# ==========================================
def render_paddy_variety_detail(variety_id: str) -> None:
    lang = st.session_state.lang

    # Keep language & district query params aligned while viewing a variety
    if "lang" in st.query_params and st.query_params.get("lang") != lang:
        st.query_params["lang"] = lang
    if (
        "district" in st.query_params
        and st.query_params.get("district") != st.session_state.district
    ):
        st.query_params["district"] = st.session_state.district

    back_col, _ = st.columns([1.4, 3.6])
    with back_col:
        if st.button(
            t("paddy_back_btn", lang),
            key="paddy_back_to_list",
            icon=":material/arrow_back:",
            type="secondary",
            width="stretch",
        ):
            if "variety" in st.query_params:
                del st.query_params["variety"]
            st.session_state.page = "dashboard"
            st.rerun()

    variety = get_variety(variety_id)
    if not variety:
        render_html(
            empty_state(
                "wheat",
                t("paddy_not_found_title", lang),
                t("paddy_not_found_sub", lang),
            ),
            unsafe_allow_html=True,
        )
        return

    parts = [
        paddy_variety_hero(variety, lang=lang),
        section(
            "wheat",
            t("paddy_overview_title", lang),
            t("paddy_overview_sub", lang),
        ),
        paddy_overview_grid(variety, lang=lang),
        section(
            "sprout",
            t("paddy_cult_title", lang),
            t("paddy_cult_sub", lang),
        ),
        paddy_cultivation_grid(variety, lang=lang),
        section(
            "file-image",
            t("paddy_gallery_title", lang),
            t("paddy_gallery_sub", lang),
        ),
        paddy_photo_gallery(variety, lang=lang),
    ]
    sources_markup = paddy_sources_bar(variety, lang=lang)
    if sources_markup:
        parts.append(sources_markup)
    gallery_keys = [item["key"] for item in variety_gallery_keys(variety)]
    parts.append(credits_html(gallery_keys, lang=lang))
    render_html("".join(parts), unsafe_allow_html=True)


# ==========================================
# SECTION 1B: DYNAMIC ML CROP & YIELD LAB
# ==========================================
def _parse_district_float(raw: str, default: float) -> float:
    import re

    m = re.search(r"\d+(?:\.\d+)?", to_english_digits(str(raw)))
    return float(m.group(0)) if m else default


def render_ml_lab() -> None:
    lang = st.session_state.lang
    district = st.session_state.district
    dist_meta = DISTRICT_OPTIONS.get(district, DISTRICT_OPTIONS["rajshahi"])
    dist_name = dist_meta["name_bn"] if lang == "bn" else dist_meta["name_en"]

    default_temp = _parse_district_float(dist_meta.get("temp_en", "28"), 28.0)
    default_hum = _parse_district_float(dist_meta.get("humidity", "74"), 74.0)

    render_html(
        hero(
            "activity",
            f"{t('ml_hero_badge', lang)} • {dist_name}",
            t("ml_hero_title", lang),
            t("ml_hero_sub", lang),
            [
                ("wheat", "RandomForest + GradientBoosting"),
                ("sparkles", "models/registry.json"),
            ],
        ),
        unsafe_allow_html=True,
    )

    render_html(
        section("sprout", t("ml_form_title", lang), t("ml_form_sub", lang)),
        unsafe_allow_html=True,
    )

    season_opts = {
        "boro": "বোরো (Boro)" if lang == "bn" else "Boro (Irrigated winter)",
        "aman": "আমন (Aman)" if lang == "bn" else "Aman (Monsoon rain-fed)",
    }
    soil_opts = {
        "clay_loam": "এঁটেল-দোআঁশ (Clay Loam)" if lang == "bn" else "Clay Loam",
        "clay": "এঁটেল মাটি (Clay)" if lang == "bn" else "Clay",
        "loam": "দোআঁশ মাটি (Loam)" if lang == "bn" else "Loam",
        "sandy_loam": "বেলে-দোআঁশ (Sandy Loam)" if lang == "bn" else "Sandy Loam",
    }
    elev_opts = {
        "high": "উঁচু জমি (High)" if lang == "bn" else "Highland",
        "medium_high": "মাঝারি উঁচু (Medium-High)" if lang == "bn" else "Medium-High",
        "medium_low": "মাঝারি নিচু (Medium-Low)" if lang == "bn" else "Medium-Low",
        "low": "নিচু জমি (Low)" if lang == "bn" else "Lowland",
        "haor": "হাওর / বন্যাপ্রবণ (Haor)" if lang == "bn" else "Haor / Flash-flood prone",
    }
    irrig_opts = {
        "irrigated": "সেচনির্ভর (Irrigated)" if lang == "bn" else "Irrigated",
        "rainfed": "বৃষ্টিনির্ভর (Rain-fed)" if lang == "bn" else "Rain-fed",
    }

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        season = st.selectbox(
            "মৌসুম" if lang == "bn" else "Season",
            options=list(season_opts.keys()),
            format_func=lambda k: season_opts[k],
            key="ml_season",
        )
    with c2:
        soil_type = st.selectbox(
            "মাটির ধরন" if lang == "bn" else "Soil type",
            options=list(soil_opts.keys()),
            format_func=lambda k: soil_opts[k],
            key="ml_soil",
        )
    with c3:
        elevation = st.selectbox(
            "জমির উচ্চতা" if lang == "bn" else "Land elevation",
            options=list(elev_opts.keys()),
            format_func=lambda k: elev_opts[k],
            index=1,
            key="ml_elev",
        )
    with c4:
        irrigation = st.selectbox(
            "সেচ ব্যবস্থা" if lang == "bn" else "Irrigation",
            options=list(irrig_opts.keys()),
            format_func=lambda k: irrig_opts[k],
            index=0 if season == "boro" else 1,
            key="ml_irrig",
        )

    s1, s2, s3, s4 = st.columns(4)
    with s1:
        temp_c = st.slider(
            "তাপমাত্রা (°C)" if lang == "bn" else "Temperature (°C)",
            18.0, 36.0, float(min(36.0, max(18.0, default_temp))), 0.5,
            key=f"ml_temp_{district}",
        )
    with s2:
        humidity_pct = st.slider(
            "আর্দ্রতা (%)" if lang == "bn" else "Humidity (%)",
            45.0, 95.0, float(min(95.0, max(45.0, default_hum))), 1.0,
            key=f"ml_hum_{district}",
        )
    with s3:
        rainfall_mm = st.slider(
            "মাসিক বৃষ্টিপাত (mm)" if lang == "bn" else "Monthly rainfall (mm)",
            10.0, 350.0, 60.0 if season == "boro" else 220.0, 5.0,
            key="ml_rain",
        )
    with s4:
        soil_ph = st.slider(
            "মাটির pH" if lang == "bn" else "Soil pH",
            4.8, 7.8, 6.4, 0.1,
            key="ml_ph",
        )

    n1, n2, n3, n4 = st.columns(4)
    with n1:
        nitrogen = st.slider(
            "নাইট্রোজেন N (kg/ha)" if lang == "bn" else "Nitrogen N (kg/ha)",
            20.0, 180.0, 120.0 if season == "boro" else 70.0, 5.0,
            key="ml_n",
        )
    with n2:
        phosphorus = st.slider(
            "ফসফরাস P (kg/ha)" if lang == "bn" else "Phosphorus P (kg/ha)",
            8.0, 50.0, 28.0 if season == "boro" else 18.0, 1.0,
            key="ml_p",
        )
    with n3:
        potassium = st.slider(
            "পটাশিয়াম K (kg/ha)" if lang == "bn" else "Potassium K (kg/ha)",
            20.0, 100.0, 60.0 if season == "boro" else 40.0, 2.0,
            key="ml_k",
        )
    with n4:
        flash_flood = st.checkbox(
            "আগাম বন্যার ঝুঁকি (হাওর)" if lang == "bn" else "Early flash-flood risk",
            value=(elevation == "haor"),
            key="ml_flood",
        )

    result = recommend_paddy(
        season=season,
        soil_type=soil_type,
        elevation=elevation,
        irrigation=irrigation,
        temp_c=temp_c,
        humidity_pct=humidity_pct,
        rainfall_mm=rainfall_mm,
        soil_ph=soil_ph,
        nitrogen_kg=nitrogen,
        phosphorus_kg=phosphorus,
        potassium_kg=potassium,
        flash_flood_risk=1 if flash_flood else 0,
        lang=lang,
        top_k=3,
    )

    if result.get("available"):
        render_html(
            section("wheat", t("ml_results_title", lang), t("ml_results_sub", lang)),
            unsafe_allow_html=True,
        )
        render_html(
            ml_recommendation_cards(
                result["recommendations"], lang=lang, district=district
            ),
            unsafe_allow_html=True,
        )
        render_html(
            ml_feature_drivers_card(result.get("drivers") or [], lang=lang),
            unsafe_allow_html=True,
        )
    else:
        render_html(
            alert(
                "warning",
                "ML model not trained yet",
                "Run `.venv/bin/python scripts/train_ml_models.py` to generate models/registry.json.",
            ),
            unsafe_allow_html=True,
        )

    render_html(
        section("activity", t("ml_registry_title", lang), t("ml_registry_sub", lang)),
        unsafe_allow_html=True,
    )
    render_html(
        model_registry_cards(list_models_status(), lang=lang),
        unsafe_allow_html=True,
    )


# ==========================================
# SECTION 2: AI ADVISORY (VOICE & TEXT)
# ==========================================
def render_advisory() -> None:
    lang = st.session_state.lang

    # Render Hero Card with Glowing AI Orb & Waveforms
    current_state = st.session_state.get("ai_state", "idle")
    render_html(ai_orb_hero(state=current_state, lang=lang), unsafe_allow_html=True)

    # Quick Suggestion Chips
    render_html(
        f'<div class="ag-suggest-label">{t("adv_quick_label", lang)}</div>',
        unsafe_allow_html=True,
    )
    quick_qs = QUICK_QUESTIONS_BILINGUAL.get(lang, QUICK_QUESTIONS_BILINGUAL["bn"])
    suggestion_columns = st.columns(len(quick_qs))
    for index, (label, question) in enumerate(quick_qs):
        with suggestion_columns[index]:
            st.button(
                label,
                key=f"quick_{index}",
                on_click=_set_query,
                args=(question,),
                width="stretch",
            )

    transcribed = ""
    col_type, col_voice = st.columns([1.4, 1], gap="medium")

    with col_type:
        render_html(
            f'<div class="ag-input-head">{icon("keyboard", 18)}<span>{t("adv_type_title", lang)}</span></div>',
            unsafe_allow_html=True,
        )
        st.text_input(
            t("adv_type_title", lang),
            key="query_input",
            placeholder=t("adv_input_placeholder", lang),
            label_visibility="collapsed",
        )

    with col_voice:
        render_html(
            f'<div class="ag-input-head">{icon("mic", 18)}<span>{t("adv_speak_title", lang)}</span></div>',
            unsafe_allow_html=True,
        )
        if MIC_AVAILABLE:
            audio_record = mic_recorder(
                start_prompt=t("adv_rec_start", lang),
                stop_prompt=t("adv_rec_stop", lang),
                format="wav",
                key="voice_recorder",
            )
            if audio_record and audio_record.get("bytes"):
                st.session_state.ai_state = "processing"
                render_html(
                    alert("info", "", t("adv_transcribing", lang)),
                    unsafe_allow_html=True,
                )
                try:
                    recognizer = sr.Recognizer()
                    with sr.AudioFile(io.BytesIO(audio_record["bytes"])) as source:
                        audio_data = recognizer.record(source)
                    rec_lang = "bn-BD" if lang == "bn" else "en-US"
                    transcribed = recognizer.recognize_google(
                        audio_data, language=rec_lang
                    )
                    st.session_state.ai_state = "speaking"
                    render_html(
                        alert(
                            "success",
                            t("adv_rec_success", lang),
                            f"&ldquo;{html.escape(transcribed)}&rdquo;",
                        ),
                        unsafe_allow_html=True,
                    )
                except sr.UnknownValueError:
                    st.session_state.ai_state = "error"
                    render_html(
                        alert(
                            "warning",
                            t("adv_rec_fail_title", lang),
                            t("adv_rec_fail_msg", lang),
                        ),
                        unsafe_allow_html=True,
                    )
                except Exception as error:
                    st.session_state.ai_state = "error"
                    render_html(
                        alert(
                            "error",
                            t("adv_speech_error", lang),
                            html.escape(str(error)),
                        ),
                        unsafe_allow_html=True,
                    )
        else:
            render_html(
                alert(
                    "warning",
                    t("adv_speak_title", lang),
                    t("adv_mic_unavailable", lang),
                ),
                unsafe_allow_html=True,
            )

    typed_query = st.session_state.get("query_input", "")
    farmer_query = (transcribed or typed_query).strip()

    submit_col, _ = st.columns([1, 2])
    with submit_col:
        submit_pressed = st.button(
            t("adv_btn_submit", lang),
            type="primary",
            icon=":material/auto_awesome:",
            width="stretch",
        )

    if submit_pressed:
        if not farmer_query:
            st.session_state.advice_error = True
            st.session_state.advice = None
            st.session_state.ai_state = "error"
        else:
            st.session_state.advice_error = False
            st.session_state.ai_state = "processing"
            with st.spinner(t("adv_btn_spinner", lang)):
                detailed = get_crop_advice_detailed(farmer_query, lang=lang)
                st.session_state.advice = detailed["answer"]
                st.session_state.advice_meta = detailed
                st.session_state.advice_query = farmer_query
                st.session_state.ai_state = "speaking"

    if st.session_state.get("advice_error"):
        render_html(
            alert(
                "warning",
                t("adv_error_title", lang),
                t("adv_error_msg", lang),
            ),
            unsafe_allow_html=True,
        )

    advice = st.session_state.get("advice")
    if advice:
        query_label = html.escape(st.session_state.get("advice_query", ""))
        adv_meta = st.session_state.get("advice_meta") or {}
        render_html(
            section(
                "sparkles",
                t("adv_result_title", lang),
                f'{t("adv_result_based", lang)} "{query_label}"',
            ),
            unsafe_allow_html=True,
        )
        if adv_meta.get("method") == "tfidf_ml" and adv_meta.get("confidence_pct"):
            conf_str = (
                to_bangla_digits(f"{adv_meta['confidence_pct']:.1f}")
                if lang == "bn"
                else f"{adv_meta['confidence_pct']:.1f}"
            )
            topic_lbl = html.escape(str(adv_meta.get("topic_label") or ""))
            related_pills = "".join(
                f'<span class="ag-pill ag-pill-muted">{html.escape(r["label"])}</span>'
                for r in (adv_meta.get("related") or [])
            )
            related_html = (
                f'<span style="font-size:.74rem;color:var(--ag-muted);font-weight:700;margin-left:.3rem;">{html.escape(t("adv_related_label", lang))}</span>{related_pills}'
                if related_pills
                else ""
            )
            render_html(
                f'<div class="ag-ml-adv-meta">'
                f'<span class="ag-pill ag-pill-emerald">{icon("sparkles", 11)} {html.escape(t("adv_ml_badge", lang))}: {conf_str}%</span>'
                f'<span class="ag-pill ag-pill-gold">{topic_lbl}</span>'
                f"{related_html}</div>",
                unsafe_allow_html=True,
            )
        paragraphs = "".join(
            f"<p>{html.escape(paragraph)}</p>" for paragraph in advice.split("\n\n")
        )
        render_html(
            f'<div class="ag-answer"><span class="ag-answer-icon">{icon("leaf", 20)}</span>'
            f"<div>{paragraphs}</div></div>",
            unsafe_allow_html=True,
        )
        render_html(
            f'<div class="ag-audio-label">{icon("volume-2", 16)}<span>{t("adv_listen_label", lang)}</span></div>',
            unsafe_allow_html=True,
        )
        render_speech(advice, lang=lang)
    else:
        render_html(
            empty_state(
                "sparkles",
                t("adv_empty_title", lang),
                t("adv_empty_sub", lang),
            ),
            unsafe_allow_html=True,
        )


# ==========================================
# SECTION 3: PLANT DISEASE SCANNER
# ==========================================
def render_scanner() -> None:
    lang = st.session_state.lang

    render_html(
        hero(
            "scan-line",
            t("scan_hero_badge", lang),
            t("scan_hero_title", lang),
            t("scan_hero_sub", lang),
            [
                ("file-image", t("scan_chip_format", lang)),
                ("lock", t("scan_chip_privacy", lang)),
            ],
        ),
        unsafe_allow_html=True,
    )

    # Interactive Sample Leaf Testing Buttons
    render_html(
        f'<div class="ag-suggest-label">{t("scan_sample_test", lang)}</div>',
        unsafe_allow_html=True,
    )
    sample_col1, sample_col2, sample_col3, sample_col4 = st.columns(4)
    with sample_col1:
        if st.button("🌾 ধানের ব্লাস্ট (Rice Blast)" if lang == "bn" else "🌾 Rice Blast", width="stretch"):
            _set_leaf_preset("rice_blast")
            st.rerun()
    with sample_col2:
        if st.button("🍂 বাদামী দাগ (Brown Spot)" if lang == "bn" else "🍂 Brown Spot", width="stretch"):
            _set_leaf_preset("brown_spot")
            st.rerun()
    with sample_col3:
        if st.button("🌿 সুস্থ পাতা (Healthy)" if lang == "bn" else "🌿 Healthy Leaf", width="stretch"):
            _set_leaf_preset("healthy")
            st.rerun()
    with sample_col4:
        if st.button("🥔 আলুর নাবি ধসা (Late Blight)" if lang == "bn" else "🥔 Late Blight", width="stretch"):
            _set_leaf_preset("late_blight")
            st.rerun()

    render_html(
        section(
            "scan-line",
            t("scan_section_title", lang),
            t("scan_section_sub", lang),
        ),
        unsafe_allow_html=True,
    )

    uploaded_file = st.file_uploader(
        t("scan_uploader_label", lang),
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed",
    )

    active_preset = st.session_state.get("sample_leaf")

    if uploaded_file is None and not active_preset:
        render_html(
            empty_state(
                "upload-cloud",
                t("scan_empty_title", lang),
                t("scan_empty_sub", lang),
            ),
            unsafe_allow_html=True,
        )
    elif uploaded_file is not None:
        try:
            pil_image = Image.open(uploaded_file).convert("RGB")
            col_image, col_diag = st.columns([1, 1], gap="large")

            with col_image:
                st.image(pil_image, width="stretch")
                st.caption(t("scan_leaf_caption", lang))

            with col_diag:
                with st.spinner(t("scan_analyzing", lang)):
                    result = predict_disease(pil_image, lang=lang)

                render_html(diagnosis_card(result, lang=lang), unsafe_allow_html=True)

                if result.get("top_predictions"):
                    render_html(
                        disease_top_predictions_card(
                            result["top_predictions"], lang=lang
                        ),
                        unsafe_allow_html=True,
                    )

                if result["method"] == "heuristic":
                    render_html(
                        alert(
                            "info",
                            t("scan_heuristic_title", lang),
                            t("scan_heuristic_msg", lang),
                        ),
                        unsafe_allow_html=True,
                    )

                render_html(
                    f'<div class="ag-audio-label">{icon("volume-2", 16)}<span>{t("scan_listen_label", lang)}</span></div>',
                    unsafe_allow_html=True,
                )
                audio_summary = (
                    f"{t('scan_audio_prefix', lang)}{result['name']}"
                    f"{t('scan_audio_conf', lang)}{result['confidence']}"
                    f"{t('scan_audio_remedy', lang)}{result['remedy']}"
                )
                render_speech(audio_summary, lang=lang)

        except Exception as error:
            render_html(
                alert("error", "Error", html.escape(str(error))),
                unsafe_allow_html=True,
            )
    elif active_preset and active_preset in SAMPLE_LEAF_PRESETS:
        preset = SAMPLE_LEAF_PRESETS[active_preset]
        col_anim, col_diag = st.columns([1, 1], gap="large")

        with col_anim:
            # Laser sweep scanning animation container
            render_html(
                f"""
                <div style="background: linear-gradient(135deg,#0a2916,#051b0e); border-radius: 18px; height: 260px; position: relative; overflow: hidden; display: grid; place-items: center; border: 1px solid var(--ag-border);">
                  <div style="position: absolute; width: 100%; height: 3px; background: linear-gradient(90deg, transparent, #22c55e, transparent); box-shadow: 0 0 14px #22c55e; animation: laserSweep 2s ease-in-out infinite;"></div>
                  <div style="text-align: center; color: #a7f3d0;">
                    <div style="font-size: 52px; margin-bottom: 6px;">🍃</div>
                    <div style="font-size: 13px; font-weight: 700; color: #4ade80;">{t("scan_analyzing", lang)}</div>
                    <div style="font-size: 11px; color: #94a3b8;">{preset.get("crop_bn" if lang == "bn" else "crop", preset["crop"])}</div>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        with col_diag:
            mock_result = {
                "name": preset.get("name_bn" if lang == "bn" else "name", preset["name"]),
                "crop": preset.get("crop_bn" if lang == "bn" else "crop", preset["crop"]),
                "status": preset["status"],
                "confidence": 94.2 if active_preset == "rice_blast" else 98.6 if active_preset == "healthy" else 91.8,
                "description": preset.get("description_bn" if lang == "bn" else "description", preset["remedy"]),
                "remedy": preset.get("remedy_bn" if lang == "bn" else "remedy", preset["remedy"]),
                "method": "onnx",
            }
            render_html(diagnosis_card(mock_result, lang=lang), unsafe_allow_html=True)

            render_html(
                f'<div class="ag-audio-label">{icon("volume-2", 16)}<span>{t("scan_listen_label", lang)}</span></div>',
                unsafe_allow_html=True,
            )
            audio_summary = (
                f"{t('scan_audio_prefix', lang)}{mock_result['name']}"
                f"{t('scan_audio_conf', lang)}{mock_result['confidence']}"
                f"{t('scan_audio_remedy', lang)}{mock_result['remedy']}"
            )
            render_speech(audio_summary, lang=lang)

    render_html(
        section(
            "store",
            t("scan_dealers_title", lang),
            t("scan_dealers_sub", lang),
        ),
        unsafe_allow_html=True,
    )
    dealer_cards = "".join(
        dealer_card(dealer, lang=lang) for dealer in VERIFIED_DEALERS
    )
    render_html(
        f'<div class="ag-grid ag-grid-3">{dealer_cards}</div>',
        unsafe_allow_html=True,
    )


# ==========================================
# SECTION 4: VERIFIED DEALER DIRECTORY
# ==========================================
def render_dealers() -> None:
    lang = st.session_state.lang

    render_html(
        hero(
            "store",
            t("dealer_hero_badge", lang),
            t("dealer_hero_title", lang),
            t("dealer_hero_sub", lang),
            [
                ("shield-check", t("dealer_chip_verified", lang)),
                ("package", t("dealer_chip_genuine", lang)),
            ],
        ),
        unsafe_allow_html=True,
    )

    # Category Filter Pills
    filter_col1, filter_col2, filter_col3, filter_col4 = st.columns(4)
    with filter_col1:
        if st.button(t("dealer_cat_all", lang), type="primary" if st.session_state.dealer_cat == "all" else "secondary", width="stretch"):
            _set_dealer_cat("all")
            st.rerun()
    with filter_col2:
        if st.button(t("dealer_cat_seeds", lang), type="primary" if st.session_state.dealer_cat == "seeds" else "secondary", width="stretch"):
            _set_dealer_cat("seeds")
            st.rerun()
    with filter_col3:
        if st.button(t("dealer_cat_fert", lang), type="primary" if st.session_state.dealer_cat == "fert" else "secondary", width="stretch"):
            _set_dealer_cat("fert")
            st.rerun()
    with filter_col4:
        if st.button(t("dealer_cat_bio", lang), type="primary" if st.session_state.dealer_cat == "bio" else "secondary", width="stretch"):
            _set_dealer_cat("bio")
            st.rerun()

    render_html(
        section(
            "search",
            t("dealer_search_title", lang),
            t("dealer_search_sub", lang),
        ),
        unsafe_allow_html=True,
    )

    search_term = st.text_input(
        t("dealer_search_title", lang),
        placeholder=t("dealer_search_placeholder", lang),
        label_visibility="collapsed",
    )

    needle = search_term.strip().lower()
    selected_category = st.session_state.dealer_cat

    filtered_dealers = []
    for d in VERIFIED_DEALERS:
        # Category matching
        if selected_category != "all" and d.get("category") != selected_category:
            continue

        name_bn = d.get("name", "").lower()
        name_en = d.get("name_en", "").lower()
        prod_bn = d.get("products", "").lower()
        prod_en = d.get("products_en", "").lower()
        addr_bn = d.get("address", "").lower()
        addr_en = d.get("address_en", "").lower()

        if (
            not needle
            or needle in name_bn
            or needle in name_en
            or needle in prod_bn
            or needle in prod_en
            or needle in addr_bn
            or needle in addr_en
        ):
            filtered_dealers.append(d)

    if not filtered_dealers:
        render_html(
            empty_state(
                "search",
                t("dealer_empty_title", lang),
                t("dealer_empty_sub", lang),
            ),
            unsafe_allow_html=True,
        )
    else:
        count_display = to_bangla_digits(len(filtered_dealers)) if lang == "bn" else str(len(filtered_dealers))
        render_html(
            f'<div class="ag-result-count">{icon("badge-check", 15)}'
            f"<span>{count_display} {t('dealer_found_count', lang)}</span></div>",
            unsafe_allow_html=True,
        )
        dealer_cards = "".join(
            dealer_card(dealer, lang=lang) for dealer in filtered_dealers
        )
        render_html(
            f'<div class="ag-grid ag-grid-3">{dealer_cards}</div>',
            unsafe_allow_html=True,
        )

    render_html(
        alert(
            "success",
            t("dealer_alert_title", lang),
            t("dealer_alert_msg", lang),
        ),
        unsafe_allow_html=True,
    )


# ==========================================
# ROUTER
# ==========================================
render_sidebar()

PAGES = {
    "dashboard": render_dashboard,
    "ml_lab": render_ml_lab,
    "advisory": render_advisory,
    "scanner": render_scanner,
    "dealers": render_dealers,
}

main_slot = st.empty()
selected_variety_id = st.query_params.get("variety")
with main_slot.container():
    if selected_variety_id:
        render_paddy_variety_detail(str(selected_variety_id))
    else:
        active_page = st.session_state.page
        PAGES.get(active_page, render_dashboard)()
