# Smart Agriculture Assistant & Management System

A Streamlit application that helps farmers with:

- 🌾 **Dashboard** — regional district weather telemetry (Rajshahi, Bogura, Rangpur, Jessore, etc.) and wholesale market rates
- 🤖 **Voice AI Farmer Advisory** — Siri-inspired voice-reactive AI assistant with 3D glowing orb, dynamic waveforms, bilingual text/voice interaction, and text-to-speech audio playback
- 🔬 **Plant Disease Scanner** — leaf-image diagnosis, remedy guidance, laser scan animations, and instant sample leaf testing
- 🏪 **Verified Dealer Directory** — category-filterable directory of certified dealers with click-to-call support
- 🎨 **Visual Concepts Preview** — standalone interactive prototype in `preview/visual_concepts_preview.html`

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
  selectors.py         # sidebar language + live-search district pickers
  media.py             # manifest-driven image resolver + responsive <picture>
  illustrations.py     # inline SVG weather / analytics / AI artwork
  components/
    district_picker/   # custom HTML/JS district dropdown (instant search)
models/                # optional trained ONNX disease classifier
scripts/
  build_product_images.py  # fetch, crop, encode and index product photography
static/
  images/
    manifest.json      # admin-editable image registry (ids, aliases, licences)
    products/          # generated responsive variants (webp + jpg, 3 widths)
.streamlit/config.toml # theme + static file serving
```

## Product imagery

Commodity and farm-input cards never hard-code image URLs. They ask for a
**product id** (for example `paddy`) or a **category** (for example `grain`) and
`agri/media.py` resolves the photograph through
`static/images/manifest.json`. Weather, analytics and AI visuals are inline SVG
from `agri/illustrations.py`, so they stay crisp, themeable and lightweight.

Resolution order: explicit product id → alias (`rice` → `paddy`) → category
default (`grain` → `paddy`) → inline SVG placeholder. A missing or deleted file
therefore degrades gracefully instead of showing a broken image.

### Replacing or adding a photo

1. Drop the source image into your own editor and export it at **4:3**.
2. Save the variants as `static/images/products/<key>-<width>.<ext>` for widths
   `480`, `768` and `1152`, in both `webp` and `jpg`.
3. Add or edit the matching entry under `assets` in `manifest.json`
   (`file`, `alt.bn`, `alt.en`, `category`, `credit`, `license`, `source`).
4. Reload the app — the manifest is re-read automatically when its mtime
   changes and URLs carry a cache-busting `?v=<mtime>` key.

To regenerate the curated library from openly licensed Wikimedia Commons
photographs (cached originals, centre crop, AVIF/WebP/JPEG variants and a fresh
manifest):

```bash
.venv/bin/python scripts/build_product_images.py          # build what is missing
.venv/bin/python scripts/build_product_images.py --force  # re-encode everything
```

Streamlit's built-in static handler only whitelists WebP/JPEG, so the manifest
advertises those two formats; AVIF variants are still written for CDN
deployments. Photographer, licence and source links are rendered in the
dashboard's collapsible **Image credits** panel.

### Moving assets to a CDN

Set either environment variable before launching Streamlit — no component code
changes:

```bash
AGRI_IMAGE_BASE_URL="https://cdn.example.com/agri/images"
# or keep the /app/static prefix configurable:
AGRI_STATIC_BASE_URL="/app/static"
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
- Product photographs are illustrative, openly licensed images — not photos of a
  specific market lot.
- The advisory engine is a curated knowledge base, not a general-purpose LLM.
- The heuristic scanner is **not a validated diagnostic**; consult an
  agricultural extension officer for critical decisions.
- Voice transcription uses Google Speech Recognition and requires internet.
- Text-to-speech (gTTS) also requires internet.
