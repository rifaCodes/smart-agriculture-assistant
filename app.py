"""Smart Agriculture Assistant & Management System — Streamlit entry point.

Run with:  streamlit run app.py

The UI was redesigned with a shared design system (see ``agri/theme.py``).
All existing features and business logic are preserved.
"""

import html
import io

import streamlit as st
from PIL import Image

from agri.advisor import get_crop_advice
from agri.charts import market_trend_chart
from agri.data import SAMPLE_MARKET, SAMPLE_WEATHER, VERIFIED_DEALERS
from agri.disease import predict_disease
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
st.set_page_config(
    page_title="Smart Agricultural Assistant",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)


def render_html(markup: str, **_: object) -> None:
    """Render compacted HTML so Streamlit does not treat indentation as code."""
    st.markdown(compact_html(markup), unsafe_allow_html=True)


render_html(f"<style>{THEME_CSS}</style>", unsafe_allow_html=True)


# ==========================================
# NAVIGATION
# ==========================================
NAV_ITEMS = [
    ("dashboard", "Dashboard", ":material/space_dashboard:"),
    ("advisory", "AI Advisory", ":material/smart_toy:"),
    ("scanner", "Disease Scanner", ":material/biotech:"),
    ("dealers", "Dealer Directory", ":material/storefront:"),
]

QUICK_QUESTIONS = [
    ("Potato blight", "How do I protect potatoes from late blight?"),
    ("Rice fertilizer", "Which fertilizer should I use for rice?"),
    ("Organic pest control", "How do I control aphids organically?"),
    ("Wheat irrigation", "When should I irrigate wheat?"),
]


def _set_query(text: str) -> None:
    """Quick-question callback: fill the text input before the next rerun."""
    st.session_state.query_input = text


def render_sidebar() -> None:
    with st.sidebar:
        render_html(brand(), unsafe_allow_html=True)

        for key, label, nav_icon in NAV_ITEMS:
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

        render_html(sidebar_tip(), unsafe_allow_html=True)
        render_html(sidebar_footer(), unsafe_allow_html=True)


# ==========================================
# SECTION 1: DASHBOARD (MARKET & WEATHER)
# ==========================================
def render_dashboard() -> None:
    render_html(
        hero(
            "layout-dashboard",
            "Farm overview",
            "Your farm at a glance",
            "Track weather, wholesale prices and daily guidance in one clean workspace.",
            [("info", "Illustrative sample data"), ("refresh-cw", "Updates on refresh")],
        ),
        unsafe_allow_html=True,
    )

    weather_cards = "".join(
        stat_card(
            item["icon"],
            item["label"],
            item["value"],
            item["delta"],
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
            "Wholesale market prices",
            "Indicative rates per quintal (100 kg). Sample data for demonstration.",
        ),
        unsafe_allow_html=True,
    )
    market_cards = "".join(
        market_card(
            item["icon"],
            item["name"],
            item["price"],
            item["unit"],
            item["delta"],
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
            "Seven-day price trend",
            "Paddy, potato, onion and maize in BDT per quintal.",
        ),
        unsafe_allow_html=True,
    )
    chart_col, insight_col = st.columns([1.7, 1], gap="large")
    with chart_col:
        st.altair_chart(market_trend_chart(), width="stretch", theme=None)
    with insight_col:
        render_html(
            insight_card(
                "What to watch",
                [
                    ("wheat", "Paddy is firm — storing properly dried grain may pay off."),
                    ("trending-up", "Onion demand is high; sell in small lots to capture the peak."),
                    ("sprout", "Potato is stable; watch cold-store releases before selling."),
                ],
            ),
            unsafe_allow_html=True,
        )

    render_html(
        alert(
            "info",
            "Daily market guidance",
            "Wholesale grain demand is generally stable this week. Farmers may store "
            "properly dried paddy if storage is available, as procurement prices often "
            "rise over the coming fortnight.",
        ),
        unsafe_allow_html=True,
    )


# ==========================================
# SECTION 2: AI ADVISORY (TEXT / VOICE)
# ==========================================
def render_advisory() -> None:
    render_html(
        hero(
            "bot",
            "AI advisory",
            "Ask anything about your crops",
            "Type a question or record your voice to get practical, crop-specific guidance "
            "with audio playback.",
            [("keyboard", "Text input"), ("mic", "Voice input"), ("volume-2", "Audio answers")],
        ),
        unsafe_allow_html=True,
    )

    render_html(
        section(
            "bot",
            "Ask your question",
            "Answers come from a curated agricultural knowledge base (no external LLM).",
        ),
        unsafe_allow_html=True,
    )

    transcribed = ""
    col_type, col_voice = st.columns(2, gap="large")

    with col_type:
        with st.container(border=True):
            render_html(
                f'<div class="ag-input-head">{icon("keyboard", 18)}<span>Type your question</span></div>',
                unsafe_allow_html=True,
            )
            st.text_input(
                "Your question",
                key="query_input",
                placeholder="e.g., How do I protect potatoes from late blight?",
                label_visibility="collapsed",
            )

    with col_voice:
        with st.container(border=True):
            render_html(
                f'<div class="ag-input-head">{icon("mic", 18)}<span>Speak your question</span></div>',
                unsafe_allow_html=True,
            )
            if MIC_AVAILABLE:
                audio_record = mic_recorder(
                    start_prompt="🔴 Click to Record Query",
                    stop_prompt="⏹️ Stop Recording",
                    format="wav",  # WAV is required for SpeechRecognition
                    key="voice_recorder",
                )
                if audio_record and audio_record.get("bytes"):
                    render_html(
                        alert("info", "", "Transcribing audio..."),
                        unsafe_allow_html=True,
                    )
                    try:
                        recognizer = sr.Recognizer()
                        with sr.AudioFile(io.BytesIO(audio_record["bytes"])) as source:
                            audio_data = recognizer.record(source)
                        transcribed = recognizer.recognize_google(audio_data)
                        render_html(
                            alert(
                                "success",
                                "Recognized speech",
                                f"&ldquo;{html.escape(transcribed)}&rdquo;",
                            ),
                            unsafe_allow_html=True,
                        )
                    except sr.UnknownValueError:
                        render_html(
                            alert(
                                "warning",
                                "Could not understand the audio",
                                "Please try again, speaking closer to the microphone.",
                            ),
                            unsafe_allow_html=True,
                        )
                    except sr.RequestError as error:
                        render_html(
                            alert(
                                "error",
                                "Speech service unavailable",
                                html.escape(str(error)),
                            ),
                            unsafe_allow_html=True,
                        )
                    except Exception as error:
                        render_html(
                            alert(
                                "error",
                                "Speech processing error",
                                html.escape(str(error)),
                            ),
                            unsafe_allow_html=True,
                        )
            else:
                render_html(
                    alert(
                        "warning",
                        "Microphone unavailable",
                        "The recorder library is not loaded, but you can still type your question.",
                    ),
                    unsafe_allow_html=True,
                )

    render_html(
        '<div class="ag-suggest-label">Try a quick question</div>',
        unsafe_allow_html=True,
    )
    suggestion_columns = st.columns(len(QUICK_QUESTIONS))
    for index, (label, question) in enumerate(QUICK_QUESTIONS):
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
        "Get agricultural advice",
        type="primary",
        icon=":material/auto_awesome:",
    ):
        if not farmer_query:
            st.session_state.advice_error = True
            st.session_state.advice = None
        else:
            st.session_state.advice_error = False
            with st.spinner("Analyzing the advisory knowledge base..."):
                st.session_state.advice = get_crop_advice(farmer_query)
                st.session_state.advice_query = farmer_query

    if st.session_state.get("advice_error"):
        render_html(
            alert(
                "warning",
                "Question needed",
                "Please type a question or record your voice first.",
            ),
            unsafe_allow_html=True,
        )

    advice = st.session_state.get("advice")
    if advice:
        query_label = html.escape(st.session_state.get("advice_query", ""))
        render_html(
            section(
                "sparkles",
                "Expert recommendation",
                f'Based on: "{query_label}"',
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
            f'<div class="ag-audio-label">{icon("volume-2", 16)}<span>Listen to this advice</span></div>',
            unsafe_allow_html=True,
        )
        render_speech(advice)
    else:
        render_html(
            empty_state(
                "sparkles",
                "Your recommendation will appear here",
                "Ask a question above to get practical, crop-specific guidance.",
            ),
            unsafe_allow_html=True,
        )


# ==========================================
# SECTION 3: PLANT DISEASE SCANNER
# ==========================================
def render_scanner() -> None:
    render_html(
        hero(
            "scan-line",
            "Leaf diagnostics",
            "Scan a leaf in seconds",
            "Upload a clear leaf photo to receive a diagnosis, a confidence score and a "
            "treatment plan.",
            [("file-image", "JPG or PNG"), ("lock", "Processed in-session")],
        ),
        unsafe_allow_html=True,
    )

    render_html(
        section(
            "scan-line",
            "Upload a leaf photo",
            "Use a well-lit, close-up image of a single leaf for the best result.",
        ),
        unsafe_allow_html=True,
    )

    uploaded_file = st.file_uploader(
        "Upload leaf photo (JPG, JPEG, PNG):",
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed",
    )

    if uploaded_file is None:
        render_html(
            empty_state(
                "upload-cloud",
                "No image uploaded yet",
                "Drag and drop a JPG or PNG leaf photo above, or click Browse files.",
            ),
            unsafe_allow_html=True,
        )
    else:
        try:
            pil_image = Image.open(uploaded_file).convert("RGB")
            col_image, col_diag = st.columns([1, 1], gap="large")

            with col_image:
                st.image(pil_image, width="stretch")
                st.caption("Uploaded leaf image")

            with col_diag:
                with st.spinner("Analyzing leaf image..."):
                    result = predict_disease(pil_image)

                render_html(diagnosis_card(result), unsafe_allow_html=True)

                if result["method"] == "heuristic":
                    render_html(
                        alert(
                            "info",
                            "How this works",
                            "This is a deterministic image heuristic, not a validated model. "
                            "For a reliable diagnosis, consult an agricultural extension officer.",
                        ),
                        unsafe_allow_html=True,
                    )

                render_html(
                    f'<div class="ag-audio-label">{icon("volume-2", 16)}<span>Listen to the remedy</span></div>',
                    unsafe_allow_html=True,
                )
                audio_summary = (
                    f"Diagnosis complete. Detected {result['name']} with "
                    f"{result['confidence']} percent confidence. Recommended remedy: "
                    f"{result['remedy']}"
                )
                render_speech(audio_summary)

        except Exception as error:
            render_html(
                alert("error", "Could not process the image", html.escape(str(error))),
                unsafe_allow_html=True,
            )

    render_html(
        section(
            "store",
            "Nearby verified dealers",
            "Authorized shops for certified agrochemicals, seeds and equipment.",
        ),
        unsafe_allow_html=True,
    )
    dealer_cards = "".join(dealer_card(dealer) for dealer in VERIFIED_DEALERS)
    render_html(
        f'<div class="ag-grid ag-grid-3">{dealer_cards}</div>',
        unsafe_allow_html=True,
    )


# ==========================================
# SECTION 4: VERIFIED DEALER DIRECTORY
# ==========================================
def render_dealers() -> None:
    render_html(
        hero(
            "store",
            "Verified network",
            "Find trusted dealers near you",
            "Search certified suppliers for seeds, fertilizer and crop protection products.",
            [("shield-check", "Extension verified"), ("package", "Genuine products")],
        ),
        unsafe_allow_html=True,
    )

    render_html(
        section(
            "search",
            "Search the directory",
            "Find a dealer by name or by the products they stock.",
        ),
        unsafe_allow_html=True,
    )

    search_term = st.text_input(
        "Search dealer or product",
        placeholder="e.g., Fertilizer, Seeds, Green Valley",
        label_visibility="collapsed",
    )

    needle = search_term.strip().lower()
    filtered_dealers = [
        dealer
        for dealer in VERIFIED_DEALERS
        if needle in dealer["name"].lower() or needle in dealer["products"].lower()
    ]

    if not filtered_dealers:
        render_html(
            empty_state(
                "search",
                "No dealers found",
                "Try a different keyword such as Fertilizer, Seeds, or a dealer name.",
            ),
            unsafe_allow_html=True,
        )
    else:
        noun = "dealer" if len(filtered_dealers) == 1 else "dealers"
        render_html(
            f'<div class="ag-result-count">{icon("badge-check", 15)}'
            f"<span>{len(filtered_dealers)} verified {noun} found</span></div>",
            unsafe_allow_html=True,
        )
        dealer_cards = "".join(dealer_card(dealer) for dealer in filtered_dealers)
        render_html(
            f'<div class="ag-grid ag-grid-3">{dealer_cards}</div>',
            unsafe_allow_html=True,
        )

    render_html(
        alert(
            "success",
            "Verified network",
            "All listed dealers are verified by regional agricultural extension officers.",
        ),
        unsafe_allow_html=True,
    )


# ==========================================
# ROUTER
# ==========================================
if "page" not in st.session_state:
    st.session_state.page = "dashboard"

render_sidebar()

PAGES = {
    "dashboard": render_dashboard,
    "advisory": render_advisory,
    "scanner": render_scanner,
    "dealers": render_dealers,
}

PAGES.get(st.session_state.page, render_dashboard)()
