"""Static content: advisory knowledge base, disease catalogue, dealers, sample data.

Keeping content here makes it easy to update or localize for Bangladeshi farmers.
"""

from .i18n import to_english_digits

# ==========================================
# ADVISORY KNOWLEDGE BASE (BILINGUAL)
# ==========================================
# Each topic has English and Bangla keywords and answers.
ADVISORY_TOPICS = {
    "fertilizer": {
        "keywords": {
            "fertilizer", "fertiliser", "npk", "urea", "dap", "potash",
            "compost", "manure", "nutrient", "nutrition", "micronutrient",
            "সার", "ইউরিয়া", "ইউরিয়া", "ডিএপি", "পটাশ", "কম্পোস্ট", "গোবর", "পুষ্টি", "জৈবসার",
        },
        "answer_en": (
            "For balanced soil nutrition, combine nitrogen (N), phosphorus (P) and "
            "potassium (K) based on a soil test. Organic compost improves soil structure "
            "and microbial health. Split nitrogen applications and avoid over-application, "
            "which increases lodging and pest pressure."
        ),
        "answer_bn": (
            "মাটির সুষম পুষ্টি বজায় রাখতে মাটি পরীক্ষার ওপর ভিত্তি করে ইউরিয়া (নাইট্রোজেন), "
            "টিএসপি/ডিএপি (ফসফরাস) এবং এমওপি (পটাশ) সার সুষম মাত্রায় প্রয়োগ করুন। "
            "জৈব সার বা পচা গোবর মাটির গঠন ও উর্বরতা বৃদ্ধি করে। ইউরিয়া সার সবসময় কিস্তিতে ভাগ করে "
            "প্রয়োগ করবেন, অতিরিক্ত প্রয়োগে ফসল নুয়ে পড়তে পারে এবং পোকামাকড়ের আক্রমণ বেড়ে যায়।"
        ),
    },
    "irrigation": {
        "keywords": {
            "irrigation", "water", "watering", "drip", "sprinkler", "moisture",
            "flood", "irrigate",
            "সেচ", "পানি", "জল", "ড্রিপ", "আর্দ্রতা", "পানি দেওয়া", "সেচ দেওয়া",
        },
        "answer_en": (
            "Drip irrigation can save up to 40% more water than flood irrigation. Water "
            "early in the morning to reduce evaporation, and irrigate at critical stages "
            "(germination, tillering, flowering, grain filling). Avoid waterlogging, which "
            "encourages root disease."
        ),
        "answer_bn": (
            "ড্রিপ বা বিন্দু সেচ সাধারণ প্লাবন সেচের তুলনায় প্রায় ৪০% পর্যন্ত পানির অপচয় কমায়। "
            "বাষ্পীভবন কমাতে সবসময় সকালের দিকে সেচ দিন এবং ফসলের গুরুত্বপূর্ণ পর্যায়ে (যেমন: চারা গজানো, "
            "কুশি আসা, ফুল ফোটা এবং দানায় দুধ আসা অবস্থায়) নিয়মিত আর্দ্রতা নিশ্চিত করুন। জমিতে অতিরিক্ত পানি "
            "জমিয়ে রাখবেন না, এতে শিকড় পচা রোগ হতে পারে।"
        ),
    },
    "pest": {
        "keywords": {
            "pest", "insect", "aphid", "whitefly", "mite", "borer", "worm",
            "pesticide", "insecticide", "neem", "scouting", "trap",
            "পোকা", "কীটপতঙ্গ", "মাজরা", "জাবপোকা", "সাদামাছি", "মাকড়", "কীটনাশক", "নিম", "ফাঁদ", "বালাইনাশক",
        },
        "answer_en": (
            "For organic pest control, neem oil spray (5 ml per litre of water) is effective "
            "against aphids, whiteflies and mites. Scout fields regularly, use pheromone "
            "traps, and rotate active ingredients to prevent resistance. Always follow label "
            "doses and pre-harvest intervals."
        ),
        "answer_bn": (
            "পরিবেশবান্ধব ও জৈব পোকা দমনে প্রতি লিটার পানিতে ৫ মিলি নিম তেল ও সামান্য সাবানের গুঁড়া মিশিয়ে স্প্রে "
            "করলে জাবপোকা, সাদামাছি ও লাল মাকড় নিয়ন্ত্রণে আসে। নিয়মিত জমি পর্যবেক্ষণ করুন, জমিতে আলোর ফাঁদ বা "
            "ফেরোমোন ফাঁদ ব্যবহার করুন। রাসায়নিক কীটনাশক ব্যবহারে অনুমোদিত মাত্রা ও সঠিক সময় মেনে চলুন।"
        ),
    },
    "rice": {
        "keywords": {
            "rice", "paddy", "paddy rice", "boro", "aman", "tillering",
            "ধান", "বোরো", "আমন", "আউশ", "কুশি", "ধান চাষ", "ধানের জমি",
        },
        "answer_en": (
            "Maintain 2-3 inches of standing water during the vegetative tillering stage of "
            "paddy, then drain the field completely 10-14 days before harvest. Avoid excess "
            "nitrogen, which makes plants more susceptible to bacterial leaf streak."
        ),
        "answer_bn": (
            "ধানের চারা থেকে কুশি বের হওয়ার সময় জমিতে ২-৩ ইঞ্চি পানি ধরে রাখুন। ধান কাটার ১০-১৪ দিন "
            "আগে জমির পানি সম্পূর্ণ বের করে শুকিয়ে দিন। অতিরিক্ত ইউরিয়া সার দেবেন না, এতে ধানে ব্লাস্ট ও "
            "পাতা পোড়া রোগের প্রকোপ মারাত্মকভাবে বৃদ্ধি পায়।"
        ),
    },
    "potato": {
        "keywords": {
            "potato", "potatoes", "blight", "tuber",
            "আলু", "আলুর", "ধসা", "নাবি ধসা", "আলু চাষ",
        },
        "answer_en": (
            "To prevent late blight in potatoes, apply preventative copper-based fungicides "
            "when humidity exceeds 85% and temperatures range between 15-22 C. Remove and "
            "destroy infected foliage, and ensure good drainage and spacing."
        ),
        "answer_bn": (
            "আলুর নাবি ধসা (লেট ব্লাইট) রোগ প্রতিরোধে কুয়াশাচ্ছন্ন ও ঠান্ডা আবহাওয়ায় আগাম প্রতিরোধমূলক কপার "
            "ছত্রাকনাশক অথবা রিডোমিল গোল্ড (প্রতি লিটার পানিতে ২.৫ গ্রাম) স্প্রে করুন। আক্রান্ত গাছ ও পাতা সংগ্রহ করে "
            "মাটিতে পুঁতে বা পুড়িয়ে ফেলুন। জমিতে পানি নিষ্কাশনের সুব্যবস্থা রাখুন।"
        ),
    },
    "wheat": {
        "keywords": {
            "wheat", "cri", "crown root", "sowing",
            "গম", "গমের", "গমের সেচ", "গম চাষ",
        },
        "answer_en": (
            "Ensure the first irrigation at Crown Root Initiation (CRI) stage, approximately "
            "20-25 days after sowing. Subsequent irrigations are usually needed at tillering, "
            "booting and grain filling."
        ),
        "answer_bn": (
            "গম বোনার ২০-২৫ দিন পর প্রথমবার শিষ মূল বা মুকুট শিকড় গজানোর সময় (CRI পর্যায়) অবশ্যই প্রথম সেচ দিন। "
            "পরবর্তী সেচগুলো কুশি আসার সময় এবং দানায় দুধ আসার সময় আবহাওয়া অনুযায়ী দিন। সেচের পর যাতে জমিতে পানি "
            "জমে না থাকে সেদিকে খেয়াল রাখুন।"
        ),
    },
    "weed": {
        "keywords": {
            "weed", "weeds", "weeding", "herbicide", "mulch", "mulching",
            "আগাছা", "নিড়ানি", "নিড়ানি", "মালচিং", "আগাছানাশক",
        },
        "answer_en": (
            "Practice mechanical weeding or mulching. Apply pre-emergence herbicides within "
            "48 hours of sowing if weed infestation is heavy, and rotate herbicide modes of "
            "action to avoid resistant weeds."
        ),
        "answer_bn": (
            "সময়মতো নিড়ানি দিয়ে বা মালচিং ব্যবহার করে আগাছা দমন করুন। ফসলের বৃদ্ধির প্রাথমিক ৩০-৪০ দিন জমি সম্পূর্ণ "
            "আগাছামুক্ত রাখা অত্যন্ত জরুরি। প্রয়োজনে কৃষি কর্মকর্তার পরামর্শ অনুযায়ী অনুমোদিত আগাছানাশক সঠিক মাত্রায় ব্যবহার করুন।"
        ),
    },
    "soil": {
        "keywords": {
            "soil", "ph", "salinity", "organic", "testing", "texture",
            "মাটি", "মাটির", "লবণাক্ততা", "অম্লতা", "মাটি পরীক্ষা",
        },
        "answer_en": (
            "Test soil pH and organic matter before each season. Most field crops prefer pH "
            "6.0-7.0. Add organic matter every year, correct pH gradually with lime or gypsum, "
            "and avoid working the field when it is waterlogged."
        ),
        "answer_bn": (
            "প্রতি মৌসুমের শুরুতে নিকটস্থ উপজেলা কৃষি অফিস থেকে মাটির পিএইচ ও জৈব পদার্থের মাত্রা পরীক্ষা করুন। "
            "বেশিরভাগ ফসলের জন্য ৬.০ থেকে ৭.০ পিএইচ আদর্শ। প্রতি বছর জমিতে পচা গোবর বা কম্পোস্ট সার প্রয়োগ করুন এবং "
            "জলাবদ্ধ অবস্থায় চাষাবাদ করা থেকে বিরত থাকুন।"
        ),
    },
    "seed": {
        "keywords": {
            "seed", "seeds", "seedling", "nursery", "germination", "variety",
            "বীজ", "চারা", "বীজতলা", "অঙ্কুরোদগম", "উন্নত জাত", "বিএডিসি",
        },
        "answer_en": (
            "Use certified, disease-free seed of a variety suited to your region and season. "
            "Treat seed before sowing, maintain proper nursery spacing, and transplant only "
            "healthy seedlings."
        ),
        "answer_bn": (
            "সবসময় বিএডিসি বা অনুমোদিত সরকারি প্রত্যয়িত রোগমুক্ত বীজ ব্যবহার করুন। বোনার আগে বীজ শোধন ছত্রাকনাশক দিয়ে "
            "বীজ শোধন করে নিন। বীজতলায় অতিরিক্ত ঘন করে চারা করবেন না এবং মাঠে সুস্থ-সবল চারা রোপণ করুন।"
        ),
    },
    "harvest": {
        "keywords": {
            "harvest", "harvesting", "storage", "drying", "post-harvest", "threshing",
            "ফসল কাটা", "মাড়াই", "শুকানো", "সংরক্ষণ", "গুদাম", "ধান শুকানো",
        },
        "answer_en": (
            "Harvest at physiological maturity and dry grain to a safe moisture level "
            "(about 12-14%) before storage. Store in clean, dry, ventilated containers and "
            "keep produce off the floor to reduce pest and mould losses."
        ),
        "answer_bn": (
            "ফসল সঠিক পরিপক্কতায় কেটে রোদে ভালোভাবে শুকিয়ে আর্দ্রতা ১২-১৪ শতাংশে নামিয়ে আনুন। পরিষ্কার, শুকনা ও বাতাস চলাচল "
            "করে এমন পাত্র বা প্লাস্টিক ড্রামে সংরক্ষণ করুন এবং পাত্রগুলোকে মাটির মেঝে থেকে কিছুটা উপরে মাচায় রাখুন।"
        ),
    },
}

# English legacy answer support
for topic in ADVISORY_TOPICS.values():
    topic["answer"] = topic["answer_en"]


# ==========================================
# PLANT DISEASE CATALOGUE (BILINGUAL)
# ==========================================
DISEASE_CLASSES = [
    {
        "name": "Healthy Leaf",
        "name_bn": "সুস্থ ও নিরোগ পাতা",
        "crop": "Tomato / Potato / Corn",
        "crop_bn": "টমেটো / আলু / ভুট্টা / ধান",
        "status": "Healthy",
        "description": "No visible symptoms of fungal, bacterial, or viral infection detected.",
        "description_bn": "পাতায় কোনো ছত্রাক, ব্যাকটেরিয়া বা ভাইরাসজনিত রোগের লক্ষণ দেখা যায়নি। পাতা সম্পূর্ণ সুস্থ ও সতেজ।",
        "remedy": (
            "Continue regular nutrient management and balanced watering. Keep up "
            "preventative field hygiene."
        ),
        "remedy_bn": (
            "নিয়মিত সুষম সার ও সেচ প্রদান বজায় রাখুন। জমির চারপাশ আগাছামুক্ত ও পরিষ্কার পরিচ্ছন্ন রাখুন।"
        ),
    },
    {
        "name": "Early Blight (Alternaria solani)",
        "name_bn": "আগাম ধসা রোগ (Early Blight)",
        "crop": "Tomato / Potato",
        "crop_bn": "টমেটো / আলু",
        "status": "Infected",
        "description": (
            "Characterized by dark brown concentric rings (target spots) primarily on "
            "older foliage."
        ),
        "description_bn": (
            "গাছের নিচের বয়স্ক পাতায় গাঢ় বাদামী রঙের বৃত্তাকার বা গোল গোল দাগ তৈরি হয় এবং পাতা ধীরে ধীরে শুকিয়ে ঝরে যায়।"
        ),
        "remedy": (
            "Remove affected lower leaves immediately. Apply Mancozeb or Chlorothalonil "
            "fungicide at 2 g per litre of water."
        ),
        "remedy_bn": (
            "আক্রান্ত নিচের পাতাগুলো দ্রুত কেটে অপসারণ করুন। ডায়থেন এম-৪৫ বা ম্যানকোজেব জাতীয় ছত্রাকনাশক প্রতি লিটার পানিতে ২ গ্রাম হারে স্প্রে করুন।"
        ),
    },
    {
        "name": "Late Blight (Phytophthora infestans)",
        "name_bn": "নাবি ধসা রোগ (Late Blight)",
        "crop": "Potato / Tomato",
        "crop_bn": "আলু / টমেটো",
        "status": "Infected",
        "description": (
            "Irregular water-soaked spots with white mildew growth on leaf undersides "
            "under cool, moist conditions."
        ),
        "description_bn": (
            "পাতার প্রান্তে ভেজা ভেজা বাদামী দাগ দেখা যায় এবং কুয়াশাচ্ছন্ন আবহাওয়ায় পাতার উল্টো পিঠে সাদা তুলার মতো ছত্রাকের আস্তরণ দেখা যায়।"
        ),
        "remedy": (
            "Spray Metalaxyl + Mancozeb (Ridomil Gold) at 2.5 g per litre. Ensure adequate "
            "drainage and spacing."
        ),
        "remedy_bn": (
            "রিডোমিল গোল্ড (মেটালাক্সিল + ম্যানকোজেব) প্রতি লিটার পানিতে ২.৫ গ্রাম হারে মিশিয়ে স্প্রে করুন। জমিতে রোদ-বাতাস নিশ্চিত করুন ও পানি নিষ্কাশন করুন।"
        ),
    },
    {
        "name": "Powdery Mildew",
        "name_bn": "পাউডারি মিলডিউ রোগ",
        "crop": "Vegetables / Cereals",
        "crop_bn": "সবজি / খাদ্যশস্য",
        "status": "Infected",
        "description": (
            "White talcum-like powdery spots on leaf surfaces reducing photosynthesis."
        ),
        "description_bn": (
            "পাতার উপরে পাউডার বা সাদা আটার মতো গুঁড়া দেখা যায়, যার ফলে পাতা খাদ্য তৈরি করতে পারে না এবং বিবর্ণ হয়ে যায়।"
        ),
        "remedy": (
            "Apply wettable sulfur (3 g/litre) or hexaconazole. Increase sunlight exposure "
            "and crop aeration."
        ),
        "remedy_bn": (
            "প্রতি লিটার পানিতে সালফার (যেমন কুমুলাস বা থিওভিট ২-৩ গ্রাম) অথবা হেক্সাকোনাজল ১ মিলি মিশিয়ে স্প্রে করুন।"
        ),
    },
    {
        "name": "Bacterial Leaf Streak",
        "name_bn": "ধানের ব্যাকটেরিয়াজনিত পাতার ডোরা রোগ",
        "crop": "Paddy / Rice",
        "crop_bn": "ধান (প্যাডি)",
        "status": "Infected",
        "description": (
            "Narrow, brown, water-soaked interveinal lesions along the leaf blades."
        ),
        "description_bn": (
            "পাতার শিরা বরাবর লম্বা লম্বা বাদামী জলছাপের মতো ডোরাকাটা দাগ দেখা যায় যা রোদে শুকিয়ে বাদামী হয়ে যায়।"
        ),
        "remedy": (
            "Avoid excess nitrogen fertilizer. Spray Copper Oxychloride (2.5 g/L) alongside "
            "Streptocycline (1 g/10 L)."
        ),
        "remedy_bn": (
            "ইউরিয়া সার সাময়িকভাবে বন্ধ রাখুন এবং জমিতে পটাশ সার প্রয়োগ করুন। কপার অক্সিক্লোরাইড (প্রতি লিটার পানিতে ২.৫ গ্রাম) স্প্রে করুন।"
        ),
    },
    {
        "name": "Rice Brown Spot (Bipolaris oryzae)",
        "name_bn": "ধানের বাদামী দাগ রোগ (Brown Spot)",
        "crop": "Paddy / Rice",
        "crop_bn": "ধান (প্যাডি)",
        "status": "Infected",
        "description": (
            "Small oval to circular dark-brown spots with yellowish halo across leaves, "
            "often linked to nutrient-deficient or water-stressed soil."
        ),
        "description_bn": (
            "পাতার ওপর ছোট ছোট ডিম্বাকৃতির গাঢ় বাদামী তিলের মতো দাগ পড়ে এবং দাগের চারপাশে হলুদ বলয় তৈরি হয়। পুষ্টিহীন জমিতে বেশি হয়।"
        ),
        "remedy": (
            "Apply balanced potassium and nitrogen fertilizers. Treat with Mancozeb (2 g/L) "
            "or Tricyclazole (0.6 g/L). Maintain proper soil moisture."
        ),
        "remedy_bn": (
            "জমিতে পর্যাপ্ত পটাশ ও জিংক সার দিন। নাটিভো (০.৬ গ্রাম/লিটার) অথবা ম্যানকোজেব (২ গ্রাম/লিটার) পানিতে গুলে পাতায় ভালো করে স্প্রে করুন।"
        ),
    },
    {
        "name": "Rice Leaf Blast (Magnaporthe oryzae)",
        "name_bn": "ধানের ব্লাস্ট রোগ (Leaf Blast)",
        "crop": "Paddy / Rice",
        "crop_bn": "ধান (প্যাডি)",
        "status": "Infected",
        "description": (
            "Spindle-shaped or elliptical lesions with grayish-white centres and dark brown borders. "
            "Can cause severe defoliation and yield loss."
        ),
        "description_bn": (
            "পাতায় চোখের বা মাকু আকৃতির দাগ তৈরি হয়। দাগের মাঝখানটা ছাই রঙের এবং কিনারা গাঢ় বাদামী হয়। দ্রুত আক্রমণ ছড়িয়ে পাতা ঝলসে যায়।"
        ),
        "remedy": (
            "Avoid late or high doses of nitrogen. Spray Tricyclazole 75 WP (0.6 g/L) or "
            "Azoxystrobin + Difenoconazole at recommended dosages immediately upon symptom detection."
        ),
        "remedy_bn": (
            "ইউরিয়া সার দেয়া বন্ধ রাখুন। জমিতে পানি ধরে রাখুন এবং অবিলম্বে ট্রাইসাইক্লাজোল (যেমন: ট্রপার বা বাণ ০.৭৫ গ্রাম/লিটার) অথবা নাটিভো স্প্রে করুন।"
        ),
    },
    {
        "name": "Rice Hispa (Dicladispa armigera)",
        "name_bn": "ধানের পামরী পোকা (Rice Hispa)",
        "crop": "Paddy / Rice",
        "crop_bn": "ধান (প্যাডি)",
        "status": "Infected",
        "description": (
            "Leaves show white streaks parallel to leaf veins where larvae mine the leaf tissue, "
            "and spiny adult beetles scrape green upper epidermal tissue."
        ),
        "description_bn": (
            "গায়ে কাঁটাযুক্ত কালো পোকা পাতার সবুজ অংশ কুরে কুরে খায়, ফলে পাতায় সাদা সাদা সমান্তরাল লম্বা দাগ পড়ে ও দূর থেকে পাতা পুড়ে গেছে বলে মনে হয়।"
        ),
        "remedy": (
            "Clip leaf tips containing eggs prior to transplanting. Spray Chlorpyrifos 20 EC (2 ml/L) "
            "or apply neem-based biopesticide during early infestation."
        ),
        "remedy_bn": (
            "হাতজাল দিয়ে পোকা ধরে মেরে ফেলুন। তীব্র আক্রমণে ক্লোরপাইরিফস ২০ ইসি (প্রতি লিটারে ২ মিলি) অথবা কার্বোফুরান গ্রুপের কীটনাশক সঠিক মাত্রায় প্রয়োগ করুন।"
        ),
    },
    {
        "name": "Rice Leaf Scald (Microdochium oryzae)",
        "name_bn": "ধানের পাতা ঝলসানো বা স্ক্যাল্ড রোগ (Leaf Scald)",
        "crop": "Paddy / Rice",
        "crop_bn": "ধান (প্যাডি)",
        "status": "Infected",
        "description": (
            "Zonate lesions starting from leaf tips or edges, forming characteristic chevron or "
            "scalloped banding patterns of light brown and dark brown."
        ),
        "description_bn": (
            "পাতার ডগা বা কিনারা থেকে শুরু হয়ে হালকা ও গাঢ় বাদামী ঢেউ খেলানো ব্যান্ড বা ফিতের মতো দাগ পড়ে পাতা শুকিয়ে যায়।"
        ),
        "remedy": (
            "Maintain balanced fertilization, especially avoid nitrogen overload. Apply "
            "Benomyl or Carbendazim 50 WP (1 g/L) at the boot-leaf stage."
        ),
        "remedy_bn": (
            "সুষম সার ব্যবহার করুন এবং অতিরিক্ত নাইট্রোজেন পরিহার করুন। কার্বেনডাজিম ৫০ ডব্লিউপি (যেমন নোইন বা অটোস্টিন ১ গ্রাম/লিটার) পানিতে মিশিয়ে স্প্রে করুন।"
        ),
    },
]


# ==========================================
# VERIFIED DEALER DIRECTORY (BILINGUAL)
# ==========================================
VERIFIED_DEALERS = [
    {
        "id": "dealer_1",
        "name": "গ্রিন ভ্যালি এগ্রো সাপ্লাইয়ার্স (Green Valley Agro Supplies)",
        "name_en": "Green Valley Agro Supplies",
        "address": "দোকান #১৪, কেন্দ্রীয় কৃষি পাইকারি বাজার, সড়ক ৩, রাজশাহী",
        "address_en": "Shop #14, Central Krishi Market, Road 3, Rajshahi",
        "phone": "+880 1711-223344",
        "phone_clean": "+8801711223344",
        "products": "কীটনাশক, ছত্রাকনাশক, প্রত্যয়িত হাইব্রিড বীজ",
        "products_en": "Pesticides, Fungicides, Certified Hybrid Seeds",
        "category": "seeds",
        "rating": "4.9",
        "verified": True,
    },
    {
        "id": "dealer_2",
        "name": "কিষাণ সেবা কীটনাশক ও সার ভাণ্ডার (Kishan Seva Pesticide & Fertilizer Store)",
        "name_en": "Kishan Seva Pesticide & Fertilizer Store",
        "address": "হোল্ডিং ৫৮, স্টেশন রোড বাজার, বগুড়া",
        "address_en": "Holding 58, Station Road Bazaar, Bogura",
        "phone": "+880 1822-556677",
        "phone_clean": "+8801822556677",
        "products": "ইউরিয়া, ডিএপি, পটাশ, অনুখাদ্য, স্প্রেয়ার মেশিন",
        "products_en": "Urea, DAP, Potash, Micronutrients, Sprayers",
        "category": "fert",
        "rating": "4.8",
        "verified": True,
    },
    {
        "id": "dealer_3",
        "name": "এগ্রিলিঙ্ক বায়ো-ক্রপ সলিউশনস (Agrilink Bio-Crop Solutions)",
        "name_en": "Agrilink Bio-Crop Solutions",
        "address": "প্লট ১২, উপজেলা কৃষি কমপ্লেক্স গেট, রংপুর",
        "address_en": "Plot 12, Upazila Agriculture Complex Gate, Rangpur",
        "phone": "+880 1933-889900",
        "phone_clean": "+8801933889900",
        "products": "জৈব সার, নিম নির্যাস, ফেরোমোন ফাঁদ ও ট্রাইকোডার্মা",
        "products_en": "Organic Bio-Fertilizers, Neem Extracts, Pheromone Traps",
        "category": "bio",
        "rating": "4.95",
        "verified": True,
    },
]


# ==========================================
# SAMPLE DASHBOARD DATA (BILINGUAL)
# ==========================================
SAMPLE_WEATHER = [
    {
        "icon": "thermometer",
        "key": "weather_temp",
        "label": "Temperature",
        "label_bn": "তাপমাত্রা",
        "value": "২৮ °সে",
        "value_en": "28 °C",
        "delta": "Sunny / normal",
        "delta_bn": "রৌদ্রোজ্জ্বল / স্বাভাবিক",
        "delta_tone": "neutral",
        "tone": "amber",
    },
    {
        "icon": "droplets",
        "key": "weather_humidity",
        "label": "Humidity",
        "label_bn": "আর্দ্রতা",
        "value": "৭২%",
        "value_en": "72%",
        "delta": "Optimal for crops",
        "delta_bn": "ফসলের জন্য উপযোগী",
        "delta_tone": "up",
        "tone": "blue",
    },
    {
        "icon": "cloud-rain",
        "key": "weather_rain",
        "label": "Rain chance",
        "label_bn": "বৃষ্টির সম্ভাবনা",
        "value": "১৫%",
        "value_en": "15%",
        "delta": "Low today",
        "delta_bn": "আজ বৃষ্টির সম্ভাবনা কম",
        "delta_tone": "neutral",
        "tone": "violet",
    },
    {
        "icon": "wind",
        "key": "weather_wind",
        "label": "Wind speed",
        "label_bn": "বাতাসের গতি",
        "value": "১১ কিমি/ঘণ্টা",
        "value_en": "11 km/h",
        "delta": "Gentle breeze",
        "delta_bn": "মৃদু বাতাস",
        "delta_tone": "neutral",
        "tone": "green",
    },
]

SAMPLE_MARKET = [
    {
        "product_id": "paddy",
        "category": "grain",
        "icon": "wheat",
        "name": "Paddy rice",
        "name_bn": "ধান (প্যাডি)",
        "price": "৳১১.৫০",
        "price_en": "৳11.50",
        "unit": "kg",
        "unit_bn": "কেজি",
        "delta": "+৳০.২০",
        "delta_en": "+৳0.20",
        "tone": "up",
        "trend": [11.2, 11.3, 11.25, 11.4, 11.45, 11.5, 11.6],
    },
    {
        "product_id": "potato",
        "category": "vegetable",
        "icon": "sprout",
        "name": "Potato",
        "name_bn": "গোল আলু",
        "price": "৳১৪",
        "price_en": "৳14",
        "unit": "kg",
        "unit_bn": "কেজি",
        "delta": "-৳০.৩০",
        "delta_en": "-৳0.30",
        "tone": "down",
        "trend": [14.4, 14.3, 14.25, 14.1, 14.05, 14.0, 13.95],
    },
    {
        "product_id": "onion",
        "category": "vegetable",
        "icon": "leaf",
        "name": "Red onion",
        "name_bn": "দেশি পেঁয়াজ",
        "price": "৳২৯",
        "price_en": "৳29",
        "unit": "kg",
        "unit_bn": "কেজি",
        "delta": "+৳১.৫০",
        "delta_en": "+৳1.50",
        "tone": "up",
        "trend": [27.0, 27.5, 28.0, 28.2, 28.6, 28.8, 29.0],
    },
    {
        "product_id": "maize",
        "category": "grain",
        "icon": "wheat",
        "name": "Yellow maize",
        "name_bn": "ভুট্টা",
        "price": "৳১২.৫০",
        "price_en": "৳12.50",
        "unit": "kg",
        "unit_bn": "কেজি",
        "delta": "+৳০.১০",
        "delta_en": "+৳0.10",
        "tone": "up",
        "trend": [12.3, 12.35, 12.4, 12.42, 12.45, 12.48, 12.5],
    },
]


# ==========================================
# PADDY (ধান) CATALOG
# ------------------------------------------
# Dedicated Paddy (ধান) product catalog for this section ONLY.
#
# - Only genuine paddy varieties; NOT processed rice (চাল), rice products,
#   or unrelated items. Unrelated records elsewhere (SAMPLE_MARKET, showcase,
#   chart) are untouched - this does not delete anything used elsewhere.
# - Variety names verified against public sources (BRRI released list,
#   BINA, Bangladeshi local-aromatic cultivars, Wikimedia 'Rice varieties
#   of Bangladesh'). No per-variety market PRICE is asserted - prices are
#   not verified and data is sample/indicative, not a live market feed.
# - Honesty notes: "পোলাও ধান" and commercial names like "Miniket" are
#   NOT asserted as officially-recognised paddy varieties here; aromatic
#   rice made from varieties such as Kalijira/Kataribhog is different
#   from verifying an official variety name. "BINA dhan" kept generic
#   (exact BINA release number not verified).
# - Image keys resolve per-variety via static/images/manifest.json.
from .varieties import list_varieties as _list_varieties

PADDY_CATALOG = [
    {
        "id": v["id"],
        "product_id": (v.get("image") or {}).get("primary", "paddy"),
        "category": "grain",
        "name": (v.get("name") or {}).get("en", v["id"]),
        "name_bn": (v.get("name") or {}).get("bn", v["id"]),
        "subtitle": (v.get("subtitle") or {}).get("bn", ""),
        "subtitle_en": (v.get("subtitle") or {}).get("en", ""),
    }
    for v in _list_varieties()
]

# ==========================================
# REGIONAL DISTRICT TELEMETRY
# ==========================================
DISTRICT_OPTIONS = {
    "rajshahi": {"name_bn": "রাজশাহী (Rajshahi)", "name_en": "Rajshahi", "temp": "২৮ °সে", "temp_en": "28 °C", "humidity": "৭২%", "rain": "১৫%", "wind": "১১ কিমি/ঘণ্টা", "wind_en": "11 km/h"},
    "bogura": {"name_bn": "বগুড়া (Bogura)", "name_en": "Bogura", "temp": "২৭ °সে", "temp_en": "27 °C", "humidity": "৭৬%", "rain": "২০%", "wind": "৯ কিমি/ঘণ্টা", "wind_en": "9 km/h"},
    "rangpur": {"name_bn": "রংপুর (Rangpur)", "name_en": "Rangpur", "temp": "২৫ °সে", "temp_en": "25 °C", "humidity": "৮১%", "rain": "৩৫%", "wind": "১৪ কিমি/ঘণ্টা", "wind_en": "14 km/h"},
    "jessore": {"name_bn": "যশোর (Jessore)", "name_en": "Jessore", "temp": "২৯ °সে", "temp_en": "29 °C", "humidity": "৬৮%", "rain": "১০%", "wind": "১০ কিমি/ঘণ্টা", "wind_en": "10 km/h"},
    "dinajpur": {"name_bn": "দিনাজপুর (Dinajpur)", "name_en": "Dinajpur", "temp": "২৬ °সে", "temp_en": "26 °C", "humidity": "৭৯%", "rain": "২৫%", "wind": "১২ কিমি/ঘণ্টা", "wind_en": "12 km/h"},
    "dhaka": {"name_bn": "ঢাকা (Dhaka)", "name_en": "Dhaka", "temp": "৩০ °সে", "temp_en": "30 °C", "humidity": "৬৫%", "rain": "৫%", "wind": "৮ কিমি/ঘণ্টা", "wind_en": "8 km/h"},
}


def get_district_weather(district_key: str = "rajshahi", lang: str = "bn") -> list[dict]:
    """Return localized 4-stat weather telemetry for the selected district."""
    dist = DISTRICT_OPTIONS.get(district_key, DISTRICT_OPTIONS["rajshahi"])

    def numerals(value: str) -> str:
        """Weather cards use Western digits in English mode."""
        return to_english_digits(value) if lang == "en" else value

    return [
        {
            "icon": "thermometer",
            "key": "weather_temp",
            "label": "Temperature" if lang == "en" else "তাপমাত্রা",
            "value": dist.get("temp" if lang == "bn" else "temp_en", dist["temp"]),
            "delta": "Sunny / normal" if lang == "en" else "রৌদ্রোজ্জ্বল / স্বাভাবিক",
            "delta_tone": "neutral",
            "tone": "amber",
            "visual": "sun",
        },
        {
            "icon": "droplets",
            "key": "weather_humidity",
            "label": "Humidity" if lang == "en" else "বাতাসের আর্দ্রতা",
            "value": numerals(dist["humidity"]),
            "delta": "Optimal for crops" if lang == "en" else "ফসলের জন্য উপযোগী",
            "delta_tone": "up",
            "tone": "blue",
            "visual": "humidity",
        },
        {
            "icon": "cloud-rain",
            "key": "weather_rain",
            "label": "Rain chance" if lang == "en" else "বৃষ্টির সম্ভাবনা",
            "value": numerals(dist["rain"]),
            "delta": "Low precipitation" if lang == "en" else "আজ বৃষ্টির সম্ভাবনা কম",
            "delta_tone": "neutral",
            "tone": "violet",
            "visual": "rain",
        },
        {
            "icon": "wind",
            "key": "weather_wind",
            "label": "Wind speed" if lang == "en" else "বাতাসের গতি",
            "value": dist.get("wind" if lang == "bn" else "wind_en", dist["wind"]),
            "delta": "Gentle breeze" if lang == "en" else "মৃদু বাতাস",
            "delta_tone": "neutral",
            "tone": "green",
            "visual": "wind",
        },
    ]


# ==========================================
# LEAF SAMPLE PRESETS FOR SCANNER PREVIEW
# ==========================================
SAMPLE_LEAF_PRESETS = {
    "rice_blast": {
        "name": "Rice Leaf Blast (Magnaporthe oryzae)",
        "name_bn": "ধানের ব্লাস্ট রোগ (Rice Leaf Blast)",
        "crop": "Paddy / Rice (Boro & Aman)",
        "crop_bn": "ধান (বোরো ও আমন)",
        "status": "Infected",
        "confidence": "94.2%",
        "confidence_bn": "৯৪.২%",
        "pathogen": "Fungal (Magnaporthe oryzae)",
        "pathogen_bn": "ছত্রাকজনিত (Magnaporthe oryzae)",
        "remedy": "Temporarily withhold nitrogen fertilizer. Maintain standing water in paddy. Spray Tricyclazole 75 WP at 0.75 g/L during late afternoon.",
        "remedy_bn": "ইউরিয়া সারের অতিরিক্ত প্রয়োগ বন্ধ রাখুন। জমিতে পানি ধরে রাখুন এবং ট্রাইসাইক্লাজোল ৭৫ ডব্লিউপি প্রতি লিটার পানিতে ০.৭৫ গ্রাম হারে স্প্রে করুন।",
    },
    "brown_spot": {
        "name": "Rice Brown Spot (Bipolaris oryzae)",
        "name_bn": "ধানের বাদামী দাগ রোগ (Brown Spot)",
        "crop": "Paddy / Rice",
        "crop_bn": "ধান (প্যাডি)",
        "status": "Infected",
        "confidence": "91.8%",
        "confidence_bn": "৯১.৮%",
        "pathogen": "Fungal (Bipolaris oryzae)",
        "pathogen_bn": "ছত্রাকজনিত (Bipolaris oryzae)",
        "remedy": "Apply balanced potassium and zinc fertilizers. Spray Nativo (0.6 g/L) or Mancozeb (2 g/L) thoroughly on foliage.",
        "remedy_bn": "জমিতে পর্যাপ্ত পটাশ ও জিংক সার দিন। নাটিভো (০.৬ গ্রাম/লিটার) অথবা ম্যানকোজেব (২ গ্রাম/লিটার) পানিতে গুলে পাতায় ভালো করে স্প্রে করুন।",
    },
    "healthy": {
        "name": "Healthy Leaf",
        "name_bn": "সুস্থ ও নিরোগ পাতা (Healthy Leaf)",
        "crop": "Vegetables / Cereals / Rice",
        "crop_bn": "সবজি / খাদ্যশস্য / ধান",
        "status": "Healthy",
        "confidence": "98.6%",
        "confidence_bn": "৯৮.৬%",
        "pathogen": "None detected",
        "pathogen_bn": "কোনো ক্ষতিকর জীবাণু পাওয়া যায়নি",
        "remedy": "Leaf is healthy and vibrant. Continue balanced irrigation and scheduled nutrition management.",
        "remedy_bn": "পাতা সম্পূর্ণ সুস্থ ও সতেজ। নিয়মিত পরিমিত সেচ ও সুষম সার প্রয়োগ বজায় রাখুন।",
    },
    "late_blight": {
        "name": "Late Blight (Phytophthora infestans)",
        "name_bn": "আলুর নাবি ধসা রোগ (Late Blight)",
        "crop": "Potato / Tomato",
        "crop_bn": "গোল আলু / টমেটো",
        "status": "Infected",
        "confidence": "96.3%",
        "confidence_bn": "৯৬.৩%",
        "pathogen": "Oomycete (Phytophthora infestans)",
        "pathogen_bn": "ছত্রাকসদৃশ ওওমাইসিট (Phytophthora infestans)",
        "remedy": "Spray Metalaxyl + Mancozeb (Ridomil Gold) at 2.5 g per litre. Remove and destroy infected foliage to prevent spread.",
        "remedy_bn": "রিডোমিল গোল্ড (মেটালাক্সিল + ম্যানকোজেব) প্রতি লিটার পানিতে ২.৫ গ্রাম হারে মিশিয়ে স্প্রে করুন এবং আক্রান্ত পাতা ধ্বংস করুন।",
    },
}

