"""Text-to-speech helpers (gTTS) with caching.

Caching avoids a fresh network request every time Streamlit re-runs the script
for the same piece of text. Supports Bangla ('bn') and English ('en').
"""

import io

import streamlit as st
from gtts import gTTS


@st.cache_data(show_spinner=False, ttl=86_400)
def synthesize_speech(text: str, lang: str = "bn") -> bytes:
    """Convert text to MP3 bytes. Raises on failure (e.g. no internet)."""
    clean = " ".join(str(text).replace("*", "").replace("#", "").split())
    if not clean:
        raise ValueError("No text to synthesize.")

    buffer = io.BytesIO()
    # Default to Bangla (bn) for farmer accessibility
    gTTS(text=clean, lang=lang, slow=False).write_to_fp(buffer)
    return buffer.getvalue()


def render_speech(text: str, lang: str = "bn") -> None:
    """Render an audio player for the given text, with graceful failure."""
    try:
        audio_bytes = synthesize_speech(text, lang)
    except Exception as error:
        st.warning(f"ভয়েস জেনারেশন সমস্যা / Voice generation unavailable: {error}")
        return

    st.audio(audio_bytes, format="audio/mp3")
