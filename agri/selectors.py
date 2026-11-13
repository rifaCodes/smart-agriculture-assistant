"""Sidebar selectors: compact language picker + live-search district picker.

The language picker is a small native Streamlit dropdown (two options, no
search needed). The district picker is a custom component so that typing in the
search box filters the list *immediately* — Streamlit 1.50's ``st.text_input``
only submits on Enter/blur, which made the old picker feel broken.

Both pickers only read/write the existing ``lang`` and ``district`` session-state
keys, so localization, weather telemetry and the rest of the app stay untouched.
"""

from __future__ import annotations

import re
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from .data import DISTRICT_OPTIONS
from .i18n import t
from .theme import compact_html, picker_label

# ---------------------------------------------------------------------------
# Presentation metadata (does not change any business data)
# ---------------------------------------------------------------------------
LANGUAGES = (
    ("bn", "🇧🇩", "বাংলা", "Bangla"),
    ("en", "🇬🇧", "English", "English"),
)

# Administrative grouping used only to organise the dropdown. Districts that are
# added to ``DISTRICT_OPTIONS`` without an entry here still show up, under
# "Other districts", so the list always follows the data source.
DISTRICT_DIVISIONS = {
    "rajshahi": "rajshahi",
    "bogura": "rajshahi",
    "rangpur": "rangpur",
    "dinajpur": "rangpur",
    "jessore": "khulna",
    "dhaka": "dhaka",
}

DIVISION_ORDER = ("rajshahi", "rangpur", "khulna", "dhaka")
FALLBACK_DIVISION = "other"

_COMPONENT_DIR = Path(__file__).resolve().parent / "components" / "district_picker"
_district_picker_component = components.declare_component(
    "agri_district_picker", path=str(_COMPONENT_DIR)
)

_PARENTHETICAL = re.compile(r"\s*\([^)]*\)\s*$")


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------
def _html(markup: str) -> None:
    st.markdown(compact_html(markup), unsafe_allow_html=True)


def _language_label(code: str) -> str:
    for lang_code, _flag, native, english in LANGUAGES:
        if lang_code == code:
            return native if native == english else f"{native} ({english})"
    return code


def _district_names(meta: dict) -> tuple[str, str]:
    """Bangla/English display names without the duplicated parenthetical."""
    bangla = _PARENTHETICAL.sub("", meta["name_bn"]).strip() or meta["name_bn"]
    return bangla, meta["name_en"].strip()


def _division_of(key: str) -> str:
    return DISTRICT_DIVISIONS.get(key, FALLBACK_DIVISION)


def _division_label(division: str, lang: str) -> str:
    return t(f"picker_region_{division}", lang)


# ---------------------------------------------------------------------------
# Payload for the district component
# ---------------------------------------------------------------------------
def _build_payload(lang: str) -> dict:
    """Serialize the district catalogue + labels for the browser component."""
    sections: list[dict] = []
    for division in (*DIVISION_ORDER, FALLBACK_DIVISION):
        keys = [key for key in DISTRICT_OPTIONS if _division_of(key) == division]
        if not keys:
            continue

        items = []
        for key in keys:
            bangla, english = _district_names(DISTRICT_OPTIONS[key])
            primary, secondary = (bangla, english) if lang == "bn" else (english, bangla)
            haystack = " ".join(
                (
                    key,
                    bangla,
                    english,
                    _division_label(division, "bn"),
                    _division_label(division, "en"),
                )
            ).lower()
            items.append(
                {
                    "value": key,
                    "label": primary,
                    "secondary": secondary,
                    "search": haystack,
                }
            )

        sections.append({"label": _division_label(division, lang), "items": items})

    selected = st.session_state.get("district")
    if selected not in DISTRICT_OPTIONS:
        selected = next(iter(DISTRICT_OPTIONS))

    bangla, english = _district_names(DISTRICT_OPTIONS[selected])
    trigger_name = bangla if lang == "bn" else english

    return {
        "lang": lang,
        "selected": selected,
        "trigger": {
            "label": trigger_name,
            "aria": f"{t('district_label', lang)}: {trigger_name}",
        },
        "labels": {
            "search": t("picker_search_label", lang),
            "placeholder": t("picker_search_placeholder", lang),
            "clear": t("picker_clear", lang),
            "emptyTitle": t("picker_no_results", lang),
            "emptyBody": t("picker_no_results_sub", lang),
            "results": t("picker_results", lang),
        },
        "sections": sections,
    }


def _apply_picker_result(result) -> None:
    """Persist a district chosen in the component and rerun the app."""
    if not isinstance(result, dict):
        return

    value = result.get("value")
    if (
        isinstance(value, str)
        and value in DISTRICT_OPTIONS
        and value != st.session_state.get("district")
    ):
        st.session_state.district = value
        st.rerun()


# ---------------------------------------------------------------------------
# Language picker
# ---------------------------------------------------------------------------
def _toggle_language() -> None:
    st.session_state.lang_open = not st.session_state.get("lang_open", False)


def _select_language(code: str) -> None:
    st.session_state.lang = code
    st.session_state.lang_open = False


def render_language_picker(lang: str) -> None:
    """Compact dropdown that switches the whole app language immediately.

    The panel is *always* rendered and only hidden with CSS while closed. That
    keeps the sidebar's element list stable: Streamlit reorders the DOM when
    elements appear or disappear, and moving an iframe reloads it. A reload
    would detach the district component's message listener (Streamlit 1.50 does
    not re-register it), which made selections silently stop working after a
    language switch.
    """
    flag = "🇧🇩" if lang == "bn" else "🇬🇧"
    is_open = bool(st.session_state.get("lang_open", False))

    _html(picker_label("languages", t("language_label", lang)))

    st.button(
        _language_label(lang),
        key="lang_trigger",
        icon=flag,
        on_click=_toggle_language,
        width="stretch",
    )

    with st.container(key="lang_panel"):
        st.markdown(
            '<span class="ag-lang-panel-state '
            + ("ag-lang-panel-open" if is_open else "ag-lang-panel-closed")
            + '"></span>',
            unsafe_allow_html=True,
        )
        for code, option_flag, native, english in LANGUAGES:
            selected = code == st.session_state.lang
            name = native if native == english else f"{native} ({english})"
            st.button(
                f"✓  {name}" if selected else name,
                key=f"lang_opt_{code}",
                icon=option_flag,
                type="primary" if selected else "secondary",
                on_click=_select_language,
                args=(code,),
                width="stretch",
            )


# ---------------------------------------------------------------------------
# Region / district picker
# ---------------------------------------------------------------------------
def render_district_picker(lang: str) -> None:
    """Live-search, division-grouped district dropdown wired to the weather data."""
    _html(picker_label("map-pin", t("district_label", lang)))

    result = _district_picker_component(
        payload=_build_payload(lang),
        key="district_picker",
        default=None,
        height=46,
    )
    _apply_picker_result(result)
