# Smart Agriculture Assistant & Management System

A Streamlit application that helps farmers with:

- 🌾 **Dashboard** — indicative weather and wholesale market rates (sample data)
- 🤖 **AI Farmer Advisory** — text or voice questions answered from a curated
  agricultural knowledge base, with text-to-speech playback
- 🔬 **Plant Disease Scanner** — leaf-image diagnosis and remedy guidance
- 🏪 **Verified Dealer Directory** — searchable list of certified dealers

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
streamlit run app.py
```

## Project structure

```
app.py                 # Streamlit entry point (UI + routing)
agri/
  data.py              # knowledge base, disease catalogue, dealers, sample data
  advisor.py           # token + fuzzy matching advisory engine
  disease.py           # ONNX model hook + deterministic heuristic fallback
  voice.py             # cached gTTS text-to-speech
models/                # optional trained ONNX disease classifier
.streamlit/config.toml # theme
```

## Plant disease model (optional)

The scanner runs a **deterministic image heuristic** by default. To use a real
trained classifier:

1. Export your model to ONNX and place it at
   `models/plant_disease_model.onnx`.
2. Install the optional runtime: `pip install onnxruntime`.
3. Set `MODEL_CLASS_NAMES` in `agri/disease.py` to the exact class order used
   during training (names must match entries in `DISEASE_CLASSES`).
4. The model is expected to take a `(1, 3, 224, 224)` float32 input normalized
   to `[0, 1]` and output class logits.

If the model is missing or fails, the app automatically falls back to the
heuristic and labels the result as an estimate.

## Limitations

- Dashboard figures are **sample data**, not a live feed.
- The advisory engine is a curated knowledge base, not a general-purpose LLM.
- The heuristic scanner is **not a validated diagnostic**; consult an
  agricultural extension officer for critical decisions.
- Voice transcription uses Google Speech Recognition and requires internet.
- Text-to-speech (gTTS) also requires internet.
