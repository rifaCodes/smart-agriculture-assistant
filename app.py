"""Smart Agriculture Assistant & Management System — Streamlit entry point.

Run with:  streamlit run app.py

Features:
- Dual language support (🇧🇩 বাংলা / 🇬🇧 English) for Bangladeshi farmers.
- Clean design system with typography tailored for Bengali and English.
- Voice Q&A and TTS playback in Bangla and English.
- Leaf disease diagnosis with localized symptoms, remedies and audio.
"""

import html
import io

import streamlit as st
from PIL import Image

from agri.advisor import get_crop_advice
from agri.charts import market_trend_chart
from agri.data import SAMPLE_MARKET, SAMPLE_WEATHER, VERIFIED_DEALERS
from agri.disease import predict_disease
from agri.i18n import QUICK_QUESTIONS_BILINGUAL, t
from agri.icons import icon
from agri.theme import (
    THEME_CSS,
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
    sidebar_footer,
    sidebar_tip,
    stat_card,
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
# Language state initialization: Default to 'bn' (Bangla)
if "lang" not in st.session_state:
    st.session_state.lang = "bn"

if "page" not in st.session_state:
    st.session_state.page = "dashboard"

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


def render_sidebar() -> None:
    lang = st.session_state.lang
    nav_items = [
        ("dashboard", t("nav_dashboard", lang), ":material/space_dashboard:"),
        ("advisory", t("nav_advisory", lang), ":material/smart_toy:"),
        ("scanner", t("nav_scanner", lang), ":material/biotech:"),
        ("dealers", t("nav_dealers", lang), ":material/storefront:"),
    ]

    with st.sidebar:
        render_html(brand(lang), unsafe_allow_html=True)

        # Language selection
        lang_options = {"bn": "🇧🇩 বাংলা (Bangla)", "en": "🇬🇧 English"}
        selected_lang = st.selectbox(
            t("language_label", lang),
            options=list(lang_options.keys()),
            format_func=lambda code: lang_options[code],
            index=0 if lang == "bn" else 1,
            key="lang_select",
        )
        if selected_lang != st.session_state.lang:
            st.session_state.lang = selected_lang
            st.rerun()

        st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)

        for key, label, nav_icon in nav_items:
            active = st.session_state.page == key
            if st.button(
                label,
                key=f"nav_{key}",
                icon=nav_icon,
                width="stretch",
                type="primary" if active else "secondary",
            ):
                st.session_state.page = key
                st.rerun()

        render_html(sidebar_tip(lang), unsafe_allow_html=True)
        render_html(sidebar_footer(lang), unsafe_allow_html=True)


# ==========================================
# SECTION 1: DASHBOARD (MARKET & WEATHER)
# ==========================================
def render_dashboard() -> None:
    lang = st.session_state.lang

    render_html(
        hero(
            "layout-dashboard",
            t("dash_hero_badge", lang),
            t("dash_hero_title", lang),
            t("dash_hero_sub", lang),
            [
                ("info", t("dash_chip_sample", lang)),
                ("refresh-cw", t("dash_chip_refresh", lang)),
            ],
        ),
        unsafe_allow_html=True,
    )

    weather_cards = "".join(
        stat_card(
            item["icon"],
            item.get("label_bn" if lang == "bn" else "label", item["label"]),
            item.get("value" if lang == "bn" else "value_en", item["value"]),
            item.get("delta_bn" if lang == "bn" else "delta", item["delta"]),
            item["delta_tone"],
            item["tone"],
        )
        for item in SAMPLE_WEATHER
    )
    render_html(
        f'<div class="ag-grid ag-grid-4">{weather_cards}</div>',
        unsafe_allow_html=True,
    )

    render_html(
        section(
            "trending-up",
            t("market_section_title", lang),
            t("market_section_sub", lang),
        ),
        unsafe_allow_html=True,
    )
    market_cards = "".join(
        market_card(
            item["icon"],
            item.get("name_bn" if lang == "bn" else "name", item["name"]),
            item.get("price" if lang == "bn" else "price_en", item["price"]),
            t("unit_quintal", lang),
            item.get("delta" if lang == "bn" else "delta_en", item["delta"]),
            item["tone"],
            item["trend"],
        )
        for item in SAMPLE_MARKET
    )
    render_html(
        f'<div class="ag-grid ag-grid-4">{market_cards}</div>',
        unsafe_allow_html=True,
    )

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
        st.altair_chart(market_trend_chart(lang), width="stretch", theme=None)
    with insight_col:
        render_html(
            insight_card(
                t("insight_title", lang),
                [
                    ("wheat", t("insight_1", lang)),
                    ("trending-up", t("insight_2", lang)),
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


# ==========================================
# SECTION 2: AI ADVISORY (TEXT / VOICE)
# ==========================================
def render_advisory() -> None:
    lang = st.session_state.lang

    render_html(
        hero(
            "bot",
            t("adv_hero_badge", lang),
            t("adv_hero_title", lang),
            t("adv_hero_sub", lang),
            [
                ("keyboard", t("adv_chip_text", lang)),
                ("mic", t("adv_chip_mic", lang)),
                ("volume-2", t("adv_chip_audio", lang)),
            ],
        ),
        unsafe_allow_html=True,
    )

    render_html(
        section(
            "bot",
            t("adv_section_title", lang),
            t("adv_section_sub", lang),
        ),
        unsafe_allow_html=True,
    )

    transcribed = ""
    col_type, col_voice = st.columns(2, gap="large")

    with col_type:
        with st.container(border=True):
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
        with st.container(border=True):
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
                    render_html(
                        alert("info", "", t("adv_transcribing", lang)),
                        unsafe_allow_html=True,
                    )
                    try:
                        recognizer = sr.Recognizer()
                        with sr.AudioFile(io.BytesIO(audio_record["bytes"])) as source:
                            audio_data = recognizer.record(source)
                        # Recognize in Bangla (bn-BD) or English (en-US)
                        rec_lang = "bn-BD" if lang == "bn" else "en-US"
                        transcribed = recognizer.recognize_google(
                            audio_data, language=rec_lang
                        )
                        render_html(
                            alert(
                                "success",
                                t("adv_rec_success", lang),
                                f"&ldquo;{html.escape(transcribed)}&rdquo;",
                            ),
                            unsafe_allow_html=True,
                        )
                    except sr.UnknownValueError:
                        render_html(
                            alert(
                                "warning",
                                t("adv_rec_fail_title", lang),
                                t("adv_rec_fail_msg", lang),
                            ),
                            unsafe_allow_html=True,
                        )
                    except Exception as error:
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

    typed_query = st.session_state.get("query_input", "")
    farmer_query = (transcribed or typed_query).strip()

    if st.button(
        t("adv_btn_submit", lang),
        type="primary",
        icon=":material/auto_awesome:",
    ):
        if not farmer_query:
            st.session_state.advice_error = True
            st.session_state.advice = None
        else:
            st.session_state.advice_error = False
            with st.spinner(t("adv_btn_spinner", lang)):
                st.session_state.advice = get_crop_advice(farmer_query, lang=lang)
                st.session_state.advice_query = farmer_query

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
        render_html(
            section(
                "sparkles",
                t("adv_result_title", lang),
                f'{t("adv_result_based", lang)} "{query_label}"',
            ),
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

    if uploaded_file is None:
        render_html(
            empty_state(
                "upload-cloud",
                t("scan_empty_title", lang),
                t("scan_empty_sub", lang),
            ),
            unsafe_allow_html=True,
        )
    else:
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
                if lang == "bn":
                    audio_summary = (
                        f"{t('scan_audio_prefix', lang)}{result['name']}"
                        f"{t('scan_audio_conf', lang)}{result['confidence']}"
                        f"{t('scan_audio_remedy', lang)}{result['remedy']}"
                    )
                else:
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
    filtered_dealers = []
    for d in VERIFIED_DEALERS:
        name_bn = d.get("name", "").lower()
        name_en = d.get("name_en", "").lower()
        prod_bn = d.get("products", "").lower()
        prod_en = d.get("products_en", "").lower()
        if (
            needle in name_bn
            or needle in name_en
            or needle in prod_bn
            or needle in prod_en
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
        render_html(
            f'<div class="ag-result-count">{icon("badge-check", 15)}'
            f"<span>{len(filtered_dealers)} {t('dealer_found_count', lang)}</span></div>",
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
    "advisory": render_advisory,
    "scanner": render_scanner,
    "dealers": render_dealers,
}

PAGES.get(st.session_state.page, render_dashboard)()
