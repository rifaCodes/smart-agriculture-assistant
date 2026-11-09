"""Static content: advisory knowledge base, disease catalogue, dealers, sample data.

Keeping content here (instead of inline in the UI) makes it easy to update or
move to JSON/a database later without touching the Streamlit views.
"""

# ==========================================
# ADVISORY KNOWLEDGE BASE
# ==========================================
# Each topic has a set of matching keywords and a curated answer. The matching
# engine lives in agri.advisor and tolerates plurals and small typos.
ADVISORY_TOPICS = {
    "fertilizer": {
        "keywords": {
            "fertilizer", "fertiliser", "npk", "urea", "dap", "potash",
            "compost", "manure", "nutrient", "nutrition", "micronutrient",
        },
        "answer": (
            "For balanced soil nutrition, combine nitrogen (N), phosphorus (P) and "
            "potassium (K) based on a soil test. Organic compost improves soil structure "
            "and microbial health. Split nitrogen applications and avoid over-application, "
            "which increases lodging and pest pressure."
        ),
    },
    "irrigation": {
        "keywords": {
            "irrigation", "water", "watering", "drip", "sprinkler", "moisture",
            "flood", "irrigate",
        },
        "answer": (
            "Drip irrigation can save up to 40% more water than flood irrigation. Water "
            "early in the morning to reduce evaporation, and irrigate at critical stages "
            "(germination, tillering, flowering, grain filling). Avoid waterlogging, which "
            "encourages root disease."
        ),
    },
    "pest": {
        "keywords": {
            "pest", "insect", "aphid", "whitefly", "mite", "borer", "worm",
            "pesticide", "insecticide", "neem", "scouting", "trap",
        },
        "answer": (
            "For organic pest control, neem oil spray (5 ml per litre of water) is effective "
            "against aphids, whiteflies and mites. Scout fields regularly, use pheromone "
            "traps, and rotate active ingredients to prevent resistance. Always follow label "
            "doses and pre-harvest intervals."
        ),
    },
    "rice": {
        "keywords": {"rice", "paddy", "paddy rice", "boro", "aman", "tillering"},
        "answer": (
            "Maintain 2-3 inches of standing water during the vegetative tillering stage of "
            "paddy, then drain the field completely 10-14 days before harvest. Avoid excess "
            "nitrogen, which makes plants more susceptible to bacterial leaf streak."
        ),
    },
    "potato": {
        "keywords": {"potato", "potatoes", "blight", "tuber"},
        "answer": (
            "To prevent late blight in potatoes, apply preventative copper-based fungicides "
            "when humidity exceeds 85% and temperatures range between 15-22 C. Remove and "
            "destroy infected foliage, and ensure good drainage and spacing."
        ),
    },
    "wheat": {
        "keywords": {"wheat", "cri", "crown root", "sowing"},
        "answer": (
            "Ensure the first irrigation at Crown Root Initiation (CRI) stage, approximately "
            "20-25 days after sowing. Subsequent irrigations are usually needed at tillering, "
            "booting and grain filling."
        ),
    },
    "weed": {
        "keywords": {"weed", "weeds", "weeding", "herbicide", "mulch", "mulching"},
        "answer": (
            "Practice mechanical weeding or mulching. Apply pre-emergence herbicides within "
            "48 hours of sowing if weed infestation is heavy, and rotate herbicide modes of "
            "action to avoid resistant weeds."
        ),
    },
    "soil": {
        "keywords": {"soil", "ph", "salinity", "organic", "testing", "texture"},
        "answer": (
            "Test soil pH and organic matter before each season. Most field crops prefer pH "
            "6.0-7.0. Add organic matter every year, correct pH gradually with lime or gypsum, "
            "and avoid working the field when it is waterlogged."
        ),
    },
    "seed": {
        "keywords": {"seed", "seeds", "seedling", "nursery", "germination", "variety"},
        "answer": (
            "Use certified, disease-free seed of a variety suited to your region and season. "
            "Treat seed before sowing, maintain proper nursery spacing, and transplant only "
            "healthy seedlings."
        ),
    },
    "harvest": {
        "keywords": {"harvest", "harvesting", "storage", "drying", "post-harvest", "threshing"},
        "answer": (
            "Harvest at physiological maturity and dry grain to a safe moisture level "
            "(about 12-14%) before storage. Store in clean, dry, ventilated containers and "
            "keep produce off the floor to reduce pest and mould losses."
        ),
    },
}


# ==========================================
# PLANT DISEASE CATALOGUE
# ==========================================
DISEASE_CLASSES = [
    {
        "name": "Healthy Leaf",
        "crop": "Tomato / Potato / Corn",
        "status": "Healthy",
        "description": "No visible symptoms of fungal, bacterial, or viral infection detected.",
        "remedy": (
            "Continue regular nutrient management and balanced watering. Keep up "
            "preventative field hygiene."
        ),
    },
    {
        "name": "Early Blight (Alternaria solani)",
        "crop": "Tomato / Potato",
        "status": "Infected",
        "description": (
            "Characterized by dark brown concentric rings (target spots) primarily on "
            "older foliage."
        ),
        "remedy": (
            "Remove affected lower leaves immediately. Apply Mancozeb or Chlorothalonil "
            "fungicide at 2 g per litre of water."
        ),
    },
    {
        "name": "Late Blight (Phytophthora infestans)",
        "crop": "Potato / Tomato",
        "status": "Infected",
        "description": (
            "Irregular water-soaked spots with white mildew growth on leaf undersides "
            "under cool, moist conditions."
        ),
        "remedy": (
            "Spray Metalaxyl + Mancozeb (Ridomil Gold) at 2.5 g per litre. Ensure adequate "
            "drainage and spacing."
        ),
    },
    {
        "name": "Powdery Mildew",
        "crop": "Vegetables / Cereals",
        "status": "Infected",
        "description": (
            "White talcum-like powdery spots on leaf surfaces reducing photosynthesis."
        ),
        "remedy": (
            "Apply wettable sulfur (3 g/litre) or hexaconazole. Increase sunlight exposure "
            "and crop aeration."
        ),
    },
    {
        "name": "Bacterial Leaf Streak",
        "crop": "Paddy / Rice",
        "status": "Infected",
        "description": (
            "Narrow, brown, water-soaked interveinal lesions along the leaf blades."
        ),
        "remedy": (
            "Avoid excess nitrogen fertilizer. Spray Copper Oxychloride (2.5 g/L) alongside "
            "Streptocycline (1 g/10 L)."
        ),
    },
    {
        "name": "Rice Brown Spot (Bipolaris oryzae)",
        "crop": "Paddy / Rice",
        "status": "Infected",
        "description": (
            "Small oval to circular dark-brown spots with yellowish halo across leaves, "
            "often linked to nutrient-deficient or water-stressed soil."
        ),
        "remedy": (
            "Apply balanced potassium and nitrogen fertilizers. Treat with Mancozeb (2 g/L) "
            "or Tricyclazole (0.6 g/L). Maintain proper soil moisture."
        ),
    },
    {
        "name": "Rice Leaf Blast (Magnaporthe oryzae)",
        "crop": "Paddy / Rice",
        "status": "Infected",
        "description": (
            "Spindle-shaped or elliptical lesions with grayish-white centres and dark brown borders. "
            "Can cause severe defoliation and yield loss."
        ),
        "remedy": (
            "Avoid late or high doses of nitrogen. Spray Tricyclazole 75 WP (0.6 g/L) or "
            "Azoxystrobin + Difenoconazole at recommended dosages immediately upon symptom detection."
        ),
    },
    {
        "name": "Rice Hispa (Dicladispa armigera)",
        "crop": "Paddy / Rice",
        "status": "Infected",
        "description": (
            "Leaves show white streaks parallel to leaf veins where larvae mine the leaf tissue, "
            "and spiny adult beetles scrape green upper epidermal tissue."
        ),
        "remedy": (
            "Clip leaf tips containing eggs prior to transplanting. Spray Chlorpyrifos 20 EC (2 ml/L) "
            "or apply neem-based biopesticide during early infestation."
        ),
    },
    {
        "name": "Rice Leaf Scald (Microdochium oryzae)",
        "crop": "Paddy / Rice",
        "status": "Infected",
        "description": (
            "Zonate lesions starting from leaf tips or edges, forming characteristic chevron or "
            "scalloped banding patterns of light brown and dark brown."
        ),
        "remedy": (
            "Maintain balanced fertilization, especially avoid nitrogen overload. Apply "
            "Benomyl or Carbendazim 50 WP (1 g/L) at the boot-leaf stage."
        ),
    },
]


# ==========================================
# VERIFIED DEALER DIRECTORY
# ==========================================
VERIFIED_DEALERS = [
    {
        "name": "Green Valley Agro Supplies",
        "address": "Shop #14, Central Krishi Market, Road 3",
        "phone": "+880 1711-223344",
        "products": "Pesticides, Fungicides, Certified Hybrid Seeds",
    },
    {
        "name": "Kishan Seva Pesticide & Fertilizer Store",
        "address": "Holding 58, Station Road Bazaar",
        "phone": "+880 1822-556677",
        "products": "Urea, DAP, Potash, Micronutrients, Sprayers",
    },
    {
        "name": "Agrilink Bio-Crop Solutions",
        "address": "Plot 12, Upazila Agriculture Complex Gate",
        "phone": "+880 1933-889900",
        "products": "Organic Bio-Fertilizers, Neem Extracts, Pheromone Traps",
    },
]


# ==========================================
# SAMPLE DASHBOARD DATA (not a live feed)
# ==========================================
SAMPLE_WEATHER = [
    {
        "icon": "thermometer",
        "label": "Temperature",
        "value": "28 °C",
        "delta": "Sunny / normal",
        "delta_tone": "neutral",
        "tone": "amber",
    },
    {
        "icon": "droplets",
        "label": "Humidity",
        "value": "72%",
        "delta": "Optimal for crops",
        "delta_tone": "up",
        "tone": "blue",
    },
    {
        "icon": "cloud-rain",
        "label": "Rain chance",
        "value": "15%",
        "delta": "Low today",
        "delta_tone": "neutral",
        "tone": "violet",
    },
    {
        "icon": "wind",
        "label": "Wind speed",
        "value": "11 km/h",
        "delta": "Gentle breeze",
        "delta_tone": "neutral",
        "tone": "green",
    },
]

SAMPLE_MARKET = [
    {
        "icon": "wheat",
        "name": "Paddy rice",
        "price": "৳1,150",
        "unit": "quintal",
        "delta": "+৳20",
        "tone": "up",
        "trend": [1120, 1130, 1125, 1140, 1145, 1150, 1160],
    },
    {
        "icon": "sprout",
        "name": "Potato",
        "price": "৳1,400",
        "unit": "quintal",
        "delta": "-৳30",
        "tone": "down",
        "trend": [1440, 1430, 1425, 1410, 1405, 1400, 1395],
    },
    {
        "icon": "leaf",
        "name": "Red onion",
        "price": "৳2,900",
        "unit": "quintal",
        "delta": "+৳150",
        "tone": "up",
        "trend": [2700, 2750, 2800, 2820, 2860, 2880, 2900],
    },
    {
        "icon": "wheat",
        "name": "Yellow maize",
        "price": "৳1,250",
        "unit": "quintal",
        "delta": "+৳10",
        "tone": "up",
        "trend": [1230, 1235, 1240, 1242, 1245, 1248, 1250],
    },
]
