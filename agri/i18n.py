"""Bilingual (Bangla / English) localization dictionaries and helper functions."""

# Translations for general UI elements, headers, navigation, labels, and messages
TRANSLATIONS = {
    "bn": {
        # App & Brand
        "app_title": "স্মার্ট কৃষি সহকারী",
        "brand_name": "কৃষি সহকারী",
        "brand_sub": "সহজ ও আধুনিক কৃষিসেবা",
        "sidebar_tip_title": "জরুরি পরামর্শ",
        "sidebar_tip_body": "সঠিক রোগ শনাক্তকরণের জন্য আক্রান্ত পাতার স্পষ্ট ও পর্যাপ্ত আলোর ছবি তুলুন।",
        "sidebar_footer": "কৃষি কর্মকর্তা দ্বারা যাচাইকৃত",
        "language_label": "ভাষা নির্বাচন করুন (Language)",

        # Navigation
        "nav_dashboard": "ড্যাশবোর্ড",
        "nav_advisory": "এআই কৃষি পরামর্শ",
        "nav_scanner": "ফসলের রোগ নির্ণয়",
        "nav_dealers": "ডিলার ডিরেক্টরি",

        # Dashboard Hero
        "dash_hero_badge": "খামার পরিস্থিতি",
        "dash_hero_title": "এক নজরে আপনার খামার",
        "dash_hero_sub": "আবহাওয়া বার্তা, পাইকারি বাজারদর ও দৈনন্দিন কৃষি পরামর্শ এক জায়গায়।",
        "dash_chip_sample": "নমুনা তথ্য",
        "dash_chip_refresh": "রিফ্রেশ করলে আপডেট হয়",

        # Weather Card Labels & Deltas
        "weather_temp": "তাপমাত্রা",
        "weather_temp_delta": "রৌদ্রোজ্জ্বল / স্বাভাবিক",
        "weather_humidity": "বাতাসের আর্দ্রতা",
        "weather_humidity_delta": "ফসলের জন্য উপযোগী",
        "weather_rain": "বৃষ্টির সম্ভাবনা",
        "weather_rain_delta": "আজ বৃষ্টির সম্ভাবনা কম",
        "weather_wind": "বাতাসের গতি",
        "weather_wind_delta": "মৃদু বাতাস",

        # Market Section
        "market_section_title": "পাইকারি বাজারদর",
        "market_section_sub": "প্রতি কুইন্টাল (১০০ কেজি) সম্ভাব্য দর। নমুনা প্রদর্শনী।",
        "crop_paddy": "ধান (প্যাডি)",
        "crop_potato": "গোল আলু",
        "crop_onion": "দেশি পেঁয়াজ",
        "crop_maize": "ভুট্টা",
        "unit_quintal": "কুইন্টাল",

        # Trend Chart
        "chart_section_title": "৭ দিনের বাজারদর প্রবণতা",
        "chart_section_sub": "ধান, আলু, পেঁয়াজ এবং ভুট্টার সাপ্তাহিক মূল্যচিত্র (টাকা/কুইন্টাল)।",
        "insight_title": "বাজার বিশ্লেষণ ও টিপস",
        "insight_1": "ধানের দাম স্থিতিশীল — ভালোভাবে শুকিয়ে গুদামজাত করলে ভালো লাভ হতে পারে।",
        "insight_2": "পেঁয়াজের চাহিদা তুঙ্গে; সর্বোচ্চ দাম পেতে অল্প অল্প করে বাজারে ছাড়ুন।",
        "insight_3": "আলুর বাজার স্বাভাবিক; হিমাগার থেকে খালাসের পরিস্থিতি পর্যবেক্ষণ করুন।",

        "dash_alert_title": "দৈনিক বাজার পরামর্শ",
        "dash_alert_msg": "এই সপ্তাহে খাদ্যশস্যের পাইকারি চাহিদা সন্তোষজনক। শুকানো ধান সংরক্ষণ করতে পারলে আগামী দুই সপ্তাহে আরও ভালো দাম পাওয়ার সম্ভাবনা রয়েছে।",

        # Advisory Hero
        "adv_hero_badge": "কৃষি পরামর্শক",
        "adv_hero_title": "ফসল সম্পর্কে যেকোনো প্রশ্ন করুন",
        "adv_hero_sub": "প্রশ্ন লিখে বা বাংলায় কথা বলে সরাসরি বিশেষজ্ঞ কৃষি পরামর্শ ও অডিও শুনুন।",
        "adv_chip_text": "লিখে প্রশ্ন করুন",
        "adv_chip_mic": "মুখে বলে প্রশ্ন করুন",
        "adv_chip_audio": "বাংলায় অডিও শুনুন",

        "adv_section_title": "আপনার প্রশ্নটি করুন",
        "adv_section_sub": "কৃষি বিশেষজ্ঞ জ্ঞানভাণ্ডার থেকে নির্ভরযোগ্য সমাধান পাবেন।",
        "adv_type_title": "প্রশ্ন লিখুন",
        "adv_input_placeholder": "যেমন: আলুর নাবি ধসা রোগ থেকে কীভাবে বাঁচব?",
        "adv_speak_title": "মুখে কথা বলে প্রশ্ন করুন",
        "adv_rec_start": "🔴 কথা বলতে চাপ দিন",
        "adv_rec_stop": "⏹️ রেকর্ডিং বন্ধ করুন",
        "adv_transcribing": "কথা সনাক্ত করা হচ্ছে...",
        "adv_rec_success": "আপনার কথা সনাক্ত হয়েছে",
        "adv_rec_fail_title": "কথা বোঝা যায়নি",
        "adv_rec_fail_msg": "অনুগ্রহ করে মাইক্রোফোনের কাছে এসে আবার স্পষ্ট করে বলুন।",
        "adv_speech_error": "ভয়েস সার্ভিস সমস্যা",
        "adv_mic_unavailable": "মাইক্রোফোন উপলব্ধ নয়, তবে আপনি লিখে প্রশ্ন করতে পারেন।",
        "adv_quick_label": "সহজে জানতে নিচের প্রশ্নে চাপ দিন",
        "adv_btn_submit": "কৃষি পরামর্শ নিন",
        "adv_btn_spinner": "কৃষি তথ্যভাণ্ডার যাচাই করা হচ্ছে...",
        "adv_error_title": "প্রশ্ন প্রয়োজন",
        "adv_error_msg": "অনুগ্রহ করে আপনার প্রশ্নটি লিখুন অথবা মুখে রেকর্ড করুন।",
        "adv_result_title": "বিশেষজ্ঞ কৃষি পরামর্শ",
        "adv_result_based": "প্রশ্নের উত্তর:",
        "adv_listen_label": "পরামর্শটি বাংলায় শুনুন",
        "adv_empty_title": "আপনার পরামর্শ এখানে প্রদর্শিত হবে",
        "adv_empty_sub": "উপরে আপনার প্রশ্নটি লিখুন বা রেকর্ড করুন।",

        # Scanner Hero
        "scan_hero_badge": "পাতা রোগ নির্ণয়",
        "scan_hero_title": "মুহূর্তেই ফসলের রোগ শনাক্ত করুন",
        "scan_hero_sub": "আক্রান্ত পাতার একটি স্পষ্ট ছবি আপলোড করে রোগ, লক্ষণ ও সঠিক প্রতিকার জানুন।",
        "scan_chip_format": "JPG বা PNG ছবি",
        "scan_chip_privacy": "নিরাপদ ও তাৎক্ষণিক বিশ্লেষণ",

        "scan_section_title": "পাতার ছবি আপলোড করুন",
        "scan_section_sub": "সঠিক ফলের জন্য পর্যাপ্ত আলোতে শুধুমাত্র একটি পাতার স্পষ্ট ছবি তুলুন।",
        "scan_uploader_label": "পাতার ছবি আপলোড করুন (JPG, JPEG, PNG):",
        "scan_empty_title": "এখনো কোনো ছবি দেওয়া হয়নি",
        "scan_empty_sub": "উপরে ব্রাউজ করে আপনার ফসলের পাতার একটি ছবি নির্বাচন করুন।",
        "scan_leaf_caption": "আপলোডকৃত পাতার ছবি",
        "scan_analyzing": "পাতা বিশ্লেষণ করা হচ্ছে...",
        "scan_heuristic_title": "কার্যপদ্ধতি তথ্য",
        "scan_heuristic_msg": "এটি ছবির প্রাথমিক বিশ্লেষণ ভিত্তিক ফলাফল। প্রয়োজনে স্থানীয় উপ-সহকারী কৃষি কর্মকর্তার সাথে যোগাযোগ করুন।",
        "scan_listen_label": "রোগের প্রতিকার বাংলায় শুনুন",
        "scan_audio_prefix": "রোগ নির্ণয় সম্পন্ন হয়েছে। শনাক্তকৃত রোগ: ",
        "scan_audio_conf": "। নিশ্চিত হওয়ার মাত্রা শতকরা ",
        "scan_audio_remedy": " ভাগ। রোগ নিরাময়ে পরামর্শ: ",
        "scan_dealers_title": "নিকটস্থ অনুমোদিত কৃষি ডিলার",
        "scan_dealers_sub": "সার, কীটনাশক ও উন্নত বীজের বিশ্বস্ত ডিলার পয়েন্ট।",

        # Scanner result card
        "card_diagnosis": "রোগ নির্ণয়",
        "card_healthy": "সুস্থ ও নিরোগ",
        "card_infected": "রোগাক্রান্ত",
        "card_target_crop": "আক্রান্ত ফসল",
        "card_confidence": "নিশ্চিত মাত্রা",
        "card_symptoms": "রোগের লক্ষণ",
        "card_healthy_remedy_title": "পরিচর্যা চালিয়ে যান",
        "card_infected_remedy_title": "প্রস্তাবিত প্রতিকার ও সমাধান",

        # Dealer Directory
        "dealer_hero_badge": "বিশ্বস্ত নেটওয়ার্ক",
        "dealer_hero_title": "কাছের বিশ্বস্ত কৃষি ডিলার খুঁজুন",
        "dealer_hero_sub": "অনুমোদিত সার, বালাইনাশক ও মানসম্মত বীজ বিক্রেতাদের সাথে যোগাযোগ করুন।",
        "dealer_chip_verified": "কৃষি বিভাগ অনুমোদিত",
        "dealer_chip_genuine": "আসল ও ভেজালমুক্ত পণ্য",
        "dealer_search_title": "ডিলার খুঁজুন",
        "dealer_search_sub": "দোকানের নাম বা প্রয়োজনীয় পণ্যের নাম দিয়ে সন্ধান করুন।",
        "dealer_search_placeholder": "যেমন: ইউরিয়া, বীজ, সার, কীটনাশক",
        "dealer_empty_title": "কোনো ডিলার পাওয়া যায়নি",
        "dealer_empty_sub": "অন্য কোনো নাম বা কি-ওয়ার্ড (যেমন: সার, বীজ) দিয়ে চেষ্টা করুন।",
        "dealer_found_count": "টি অনুমোদিত ডিলার পাওয়া গেছে",
        "dealer_alert_title": "যাচাইকৃত তথ্য",
        "dealer_alert_msg": "তালিকাভুক্ত সকল ডিলার স্থানীয় কৃষি সম্প্রসারণ অধিদপ্তর কর্তৃক নিবন্ধিত ও যাচাইকৃত।",
        "dealer_badge_verified": "অনুমোদিত",
    },
    "en": {
        # App & Brand
        "app_title": "Smart Agricultural Assistant",
        "brand_name": "AgroAssistant",
        "brand_sub": "Smart farming, simplified",
        "sidebar_tip_title": "Quick tip",
        "sidebar_tip_body": "Upload well-lit, close-up leaf photos for the most useful diagnosis.",
        "sidebar_footer": "Verified by extension officers",
        "language_label": "Select Language / ভাষা",

        # Navigation
        "nav_dashboard": "Dashboard",
        "nav_advisory": "AI Advisory",
        "nav_scanner": "Disease Scanner",
        "nav_dealers": "Dealer Directory",

        # Dashboard Hero
        "dash_hero_badge": "Farm overview",
        "dash_hero_title": "Your farm at a glance",
        "dash_hero_sub": "Track weather, wholesale prices and daily guidance in one clean workspace.",
        "dash_chip_sample": "Illustrative sample data",
        "dash_chip_refresh": "Updates on refresh",

        # Weather Card Labels & Deltas
        "weather_temp": "Temperature",
        "weather_temp_delta": "Sunny / normal",
        "weather_humidity": "Humidity",
        "weather_humidity_delta": "Optimal for crops",
        "weather_rain": "Rain chance",
        "weather_rain_delta": "Low today",
        "weather_wind": "Wind speed",
        "weather_wind_delta": "Gentle breeze",

        # Market Section
        "market_section_title": "Wholesale market prices",
        "market_section_sub": "Indicative rates per quintal (100 kg). Sample data for demonstration.",
        "crop_paddy": "Paddy rice",
        "crop_potato": "Potato",
        "crop_onion": "Red onion",
        "crop_maize": "Yellow maize",
        "unit_quintal": "quintal",

        # Trend Chart
        "chart_section_title": "Seven-day price trend",
        "chart_section_sub": "Paddy, potato, onion and maize in BDT per quintal.",
        "insight_title": "What to watch",
        "insight_1": "Paddy is firm — storing properly dried grain may pay off.",
        "insight_2": "Onion demand is high; sell in small lots to capture the peak.",
        "insight_3": "Potato is stable; watch cold-store releases before selling.",

        "dash_alert_title": "Daily market guidance",
        "dash_alert_msg": "Wholesale grain demand is generally stable this week. Farmers may store properly dried paddy if storage is available, as procurement prices often rise over the coming fortnight.",

        # Advisory Hero
        "adv_hero_badge": "AI advisory",
        "adv_hero_title": "Ask anything about your crops",
        "adv_hero_sub": "Type a question or record your voice to get practical, crop-specific guidance with audio playback.",
        "adv_chip_text": "Text input",
        "adv_chip_mic": "Voice input",
        "adv_chip_audio": "Audio answers",

        "adv_section_title": "Ask your question",
        "adv_section_sub": "Answers come from a curated agricultural knowledge base (no external LLM).",
        "adv_type_title": "Type your question",
        "adv_input_placeholder": "e.g., How do I protect potatoes from late blight?",
        "adv_speak_title": "Speak your question",
        "adv_rec_start": "🔴 Click to Record Query",
        "adv_rec_stop": "⏹️ Stop Recording",
        "adv_transcribing": "Transcribing audio...",
        "adv_rec_success": "Recognized speech",
        "adv_rec_fail_title": "Could not understand the audio",
        "adv_rec_fail_msg": "Please try again, speaking closer to the microphone.",
        "adv_speech_error": "Speech service unavailable",
        "adv_mic_unavailable": "The recorder library is not loaded, but you can still type your question.",
        "adv_quick_label": "Try a quick question",
        "adv_btn_submit": "Get agricultural advice",
        "adv_btn_spinner": "Analyzing the advisory knowledge base...",
        "adv_error_title": "Question needed",
        "adv_error_msg": "Please type a question or record your voice first.",
        "adv_result_title": "Expert recommendation",
        "adv_result_based": "Based on:",
        "adv_listen_label": "Listen to this advice",
        "adv_empty_title": "Your recommendation will appear here",
        "adv_empty_sub": "Ask a question above to get practical, crop-specific guidance.",

        # Scanner Hero
        "scan_hero_badge": "Leaf diagnostics",
        "scan_hero_title": "Scan a leaf in seconds",
        "scan_hero_sub": "Upload a clear leaf photo to receive a diagnosis, a confidence score and a treatment plan.",
        "scan_chip_format": "JPG or PNG",
        "scan_chip_privacy": "Processed in-session",

        "scan_section_title": "Upload a leaf photo",
        "scan_section_sub": "Use a well-lit, close-up image of a single leaf for the best result.",
        "scan_uploader_label": "Upload leaf photo (JPG, JPEG, PNG):",
        "scan_empty_title": "No image uploaded yet",
        "scan_empty_sub": "Drag and drop a JPG or PNG leaf photo above, or click Browse files.",
        "scan_leaf_caption": "Uploaded leaf image",
        "scan_analyzing": "Analyzing leaf image...",
        "scan_heuristic_title": "How this works",
        "scan_heuristic_msg": "This is a deterministic image heuristic, not a validated model. For a reliable diagnosis, consult an agricultural extension officer.",
        "scan_listen_label": "Listen to the remedy",
        "scan_audio_prefix": "Diagnosis complete. Detected ",
        "scan_audio_conf": " with ",
        "scan_audio_remedy": " percent confidence. Recommended remedy: ",
        "scan_dealers_title": "Nearby verified dealers",
        "scan_dealers_sub": "Authorized shops for certified agrochemicals, seeds and equipment.",

        # Scanner result card
        "card_diagnosis": "Diagnosis",
        "card_healthy": "Healthy",
        "card_infected": "Infection detected",
        "card_target_crop": "Target crop",
        "card_confidence": "Confidence",
        "card_symptoms": "Symptoms",
        "card_healthy_remedy_title": "Keep it up",
        "card_infected_remedy_title": "Recommended treatment",

        # Dealer Directory
        "dealer_hero_badge": "Verified network",
        "dealer_hero_title": "Find trusted dealers near you",
        "dealer_hero_sub": "Search certified suppliers for seeds, fertilizer and crop protection products.",
        "dealer_chip_verified": "Extension verified",
        "dealer_chip_genuine": "Genuine products",
        "dealer_search_title": "Search the directory",
        "dealer_search_sub": "Find a dealer by name or by the products they stock.",
        "dealer_search_placeholder": "e.g., Fertilizer, Seeds, Green Valley",
        "dealer_empty_title": "No dealers found",
        "dealer_empty_sub": "Try a different keyword such as Fertilizer, Seeds, or a dealer name.",
        "dealer_found_count": "verified dealers found",
        "dealer_alert_title": "Verified network",
        "dealer_alert_msg": "All listed dealers are verified by regional agricultural extension officers.",
        "dealer_badge_verified": "Verified",
    },
}

QUICK_QUESTIONS_BILINGUAL = {
    "bn": [
        ("আলুর নাবি ধসা", "আলুর নাবি ধসা রোগ থেকে কীভাবে বাঁচব?"),
        ("ধানের সার প্রয়োগ", "ধান চাষে কোন সার কীভাবে দেওয়া উচিত?"),
        ("জৈব বালাইনাশক", "কীটপতঙ্গ ও পোকা দমনে নিম তেল ও প্রাকৃতিক উপায় কী?"),
        ("গমের সেচ", "গমে কখন কখন সেচ দেওয়া প্রয়োজন?"),
    ],
    "en": [
        ("Potato blight", "How do I protect potatoes from late blight?"),
        ("Rice fertilizer", "Which fertilizer should I use for rice?"),
        ("Organic pest control", "How do I control aphids organically?"),
        ("Wheat irrigation", "When should I irrigate wheat?"),
    ],
}


def t(key: str, lang: str = "bn") -> str:
    """Retrieve translated string with fallback to English then key."""
    lang_dict = TRANSLATIONS.get(lang, TRANSLATIONS["bn"])
    return lang_dict.get(key, TRANSLATIONS["en"].get(key, key))
