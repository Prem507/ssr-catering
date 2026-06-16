"""
translations.py — Simple multi-language dictionary for SSR Catering
Languages: en (English), ta (Tamil), te (Telugu)

Usage in Flask:
    from translations import TRANSLATIONS, t
    app.jinja_env.globals['t'] = t

Usage in templates:
    {{ t('nav_home') }}
"""

from flask import session

TRANSLATIONS = {
    # ── Navigation ──
    "nav_home":      {"en": "Home",              "ta": "முகப்பு",                 "te": "హోమ్"},
    "nav_order":     {"en": "Order",              "ta": "ஆர்டர்",                  "te": "ఆర్డర్"},
    "nav_booking":   {"en": "Catering Booking",   "ta": "கேட்டரிங் முன்பதிவு",     "te": "కేటరింగ్ బుకింగ్"},
    "nav_plate":     {"en": "Per Leaf Booking",   "ta": "இலை வாரியாக முன்பதிவு",  "te": "ఆకు బుకింగ్"},
    "nav_workers":   {"en": "Workers",            "ta": "தொழிலாளர்கள்",            "te": "వర్కర్స్"},
    "nav_products":  {"en": "Products",           "ta": "பொருட்கள்",               "te": "ప్రొడక్ట్స్"},
    "nav_review":    {"en": "Review",             "ta": "விமர்சனம்",               "te": "రివ్యూ"},

    # ── Common ──
    "btn_submit":       {"en": "Submit",                "ta": "சமர்ப்பிக்கவும்",          "te": "సమర్పించండి"},
    "btn_add":          {"en": "Add",                   "ta": "சேர்",                     "te": "జోడించు"},
    "btn_delete":       {"en": "Delete",                "ta": "நீக்கு",                   "te": "తొలగించు"},
    "btn_back":         {"en": "Back",                  "ta": "பின்னால்",                 "te": "వెనుకకు"},
    "btn_book_now":     {"en": "Book Now",              "ta": "இப்போது முன்பதிவு செய்யவும்","te": "ఇప్పుడు బుక్ చేయండి"},
    "btn_buy_now":      {"en": "Buy Now",               "ta": "இப்போது வாங்கவும்",         "te": "ఇప్పుడు కొనండి"},
    "btn_add_to_cart":  {"en": "Add to Cart",           "ta": "கார்ட்டில் சேர்",          "te": "కార్ట్‌కు జోడించు"},
    "btn_add_random":   {"en": "+ Add Random Food",     "ta": "+ சீரற்ற உணவு சேர்",        "te": "+ రాండమ్ ఫుడ్ జోడించు"},
    "btn_add_custom":   {"en": "+ Add Your Own Item",   "ta": "+ உங்கள் பொருளை சேர்",      "te": "+ మీ ఐటెమ్ జోడించండి"},
    "label_name":       {"en": "Your Name",             "ta": "உங்கள் பெயர்",             "te": "మీ పేరు"},
    "label_phone":      {"en": "Phone Number",          "ta": "தொலைபேசி எண்",            "te": "ఫోన్ నంబర్"},
    "label_date":       {"en": "Event Date",            "ta": "நிகழ்வு தேதி",             "te": "ఈవెంట్ తేదీ"},
    "label_guests":     {"en": "Number of Guests",      "ta": "விருந்தினர் எண்ணிக்கை",     "te": "అతిథుల సంఖ్య"},
    "label_address":    {"en": "Address",               "ta": "முகவரி",                   "te": "చిరునామా"},
    "label_notes":      {"en": "Special Notes",         "ta": "சிறப்பு குறிப்புகள்",       "te": "ప్రత్యేక గమనికలు"},
    "label_total":      {"en": "Total",                 "ta": "மொத்தம்",                  "te": "మొత్తం"},
    "label_qty":        {"en": "Qty",                   "ta": "அளவு",                     "te": "పరిమాణం"},
    "label_price":      {"en": "Price",                 "ta": "விலை",                     "te": "ధర"},

    # ── Home page ──
    "home_hero_title":    {"en": "SSR Catering Service",                 "ta": "SSR கேட்டரிங் சேவை",                "te": "SSR కేటరింగ్ సర్వీస్"},
    "home_hero_subtitle": {"en": "✨ Divine Dining Experience ✨",         "ta": "✨ தெய்வீக உணவு அனுபவம் ✨",          "te": "✨ దివ్య భోజన అనుభవం ✨"},
    "home_hero_desc":     {"en": "Authentic South Indian Catering for Weddings, Functions & Events", "ta": "திருமணங்கள், விழாக்கள் மற்றும் நிகழ்வுகளுக்கான தென்னிந்திய கேட்டரிங்", "te": "వివాహాలు, ఫంక్షన్లు & ఈవెంట్లకు అసలైన దక్షిణ భారత కేటరింగ్"},
    "home_products_title": {"en": "🛍️ Our Home Made Products",          "ta": "🛍️ எங்கள் வீட்டில் தயாரிக்கும் பொருட்கள்", "te": "🛍️ మా హోమ్ మేడ్ ప్రొడక్ట్స్"},
    "home_products_sub":   {"en": "Authentic homemade podis, pickles and appalams — order online, delivered to your door!", "ta": "சுயமாக தயாரிக்கப்படும் பொடிகள், ஊறுகாய்கள் மற்றும் அப்பளங்கள் — ஆன்லைனில் ஆர்டர் செய்யவும்!", "te": "హోమ్ మేడ్ పొడులు, పచ్చళ్ళు & అప్పడాలు — ఆన్‌లైన్‌లో ఆర్డర్ చేయండి!"},
    "home_booking_title":  {"en": "🍽️ Catering Booking",                "ta": "🍽️ கேட்டரிங் முன்பதிவு",             "te": "🍽️ కేటరింగ్ బుకింగ్"},
    "home_booking_sub":    {"en": "Choose Veg, Non-Veg or Both — customize your menu in 1 click!", "ta": "வெஜ், நான்-வெஜ் அல்லது இரண்டும் — ஒரு கிளிக்கில் தனிப்பயனாக்கவும்!", "te": "వెజ్, నాన్-వెజ్ లేదా రెండూ — ఒక క్లిక్‌లో మీ మెనూని కస్టమైజ్ చేయండి!"},
    "home_plate_title":    {"en": "🍃 Per-Leaf Catering",                "ta": "🍃 இலை வாரியாக கேட்டரிங்",            "te": "🍃 ఆకు వారీగా కేటరింగ్"},
    "home_plate_sub":      {"en": "Build your own banana-leaf menu — we'll send you a custom quote!", "ta": "உங்கள் வாழை இலை மெனுவை உருவாக்குங்கள் — தனிப்பயன் விலைப்பட்டியல் அனுப்புவோம்!", "te": "మీ బనానా లీఫ్ మెనూని తయారు చేయండి — మేము కస్టమ్ కోటేషన్ పంపుతాము!"},
    "home_events_title":  {"en": "🍃 Function Packages",                 "ta": "🍃 விழா தொகுப்புகள்",                 "te": "🍃 ఫంక్షన్ ప్యాకేజీలు"},
    "home_workers_title": {"en": "👷 Hire Our Workers",                   "ta": "👷 எங்கள் தொழிலாளர்களை பணியமர்த்துங்கள்", "te": "👷 మా వర్కర్లను నియమించుకోండి"},

    # ── Booking selection page ──
    "booking_select_title": {"en": "🍽️ Catering Booking",                "ta": "🍽️ கேட்டரிங் முன்பதிவு",            "te": "🍽️ కేటరింగ్ బుకింగ్"},
    "booking_select_sub":   {"en": "Choose your food preference to view the menu", "ta": "மெனுவைப் பார்க்க உங்கள் உணவு வகையை தேர்வு செய்யவும்", "te": "మెనూ చూడటానికి మీ ఫుడ్ ప్రాధాన్యతను ఎంచుకోండి"},
    "booking_veg":     {"en": "🟢 Vegetarian",      "ta": "🟢 சைவம்",        "te": "🟢 వెజ్"},
    "booking_nonveg":  {"en": "🔴 Non-Vegetarian",  "ta": "🔴 அசைவம்",      "te": "🔴 నాన్-వెజ్"},
    "booking_both":    {"en": "🍽️ Both (Veg + Non-Veg)", "ta": "🍽️ இரண்டும் (சைவம் + அசைவம்)", "te": "🍽️ రెండూ (వెజ్ + నాన్-వెజ్)"},
    "booking_veg_desc":    {"en": "Pure vegetarian food items", "ta": "தூய சைவ உணவு பொருட்கள்", "te": "ప్యూర్ వెజ్ ఫుడ్ ఐటెమ్స్"},
    "booking_nonveg_desc": {"en": "Chicken, Mutton, Fish & more", "ta": "கோழி, மட்டன், மீன் மற்றும் பல", "te": "చికెన్, మటన్, ఫిష్ మరియు మరిన్ని"},
    "booking_both_desc":   {"en": "Mix of vegetarian and non-vegetarian", "ta": "சைவம் மற்றும் அசைவ உணவுகளின் கலவை", "te": "వెజ్ మరియు నాన్-వెజ్ కలయిక"},
    "booking_page_title": {"en": "Select Your Food Items",  "ta": "உங்கள் உணவு பொருட்களைத் தேர்ந்தெடுக்கவும்", "te": "మీ ఫుడ్ ఐటెమ్స్ ఎంచుకోండి"},
    "booking_page_sub":   {"en": "Tick items you want, adjust quantity, or add your own dishes below.", "ta": "தேவையான பொருட்களைத் தேர்ந்து, அளவை மாற்றி, கீழே உங்கள் சொந்த உணவுகளையும் சேர்க்கலாம்.", "te": "మీకు కావాల్సిన ఐటెమ్స్ ఎంచుకోండి, పరిమాణం సర్దుబాటు చేయండి లేదా మీ స్వంత వంటకాలు జోడించండి."},

    # ── Plate Catering page ──
    "plate_title": {"en": "🍃 Per-Leaf Catering Booking", "ta": "🍃 இலை வாரியாக கேட்டரிங் முன்பதிவு", "te": "🍃 ఆకు వారీగా కేటరింగ్ బుకింగ్"},
    "plate_sub":   {"en": "Build your banana leaf menu item-by-item. No prices shown here — we'll review your list and send you a custom quote on WhatsApp!", "ta": "உங்கள் வாழை இலை மெனுவை உருவாக்குங்கள். இங்கு விலைகள் காட்டப்படவில்லை — நாங்கள் பரிசீலித்து WhatsApp இல் விலைப்பட்டியல் அனுப்புவோம்!", "te": "మీ బనానా లీఫ్ మెనూని ఐటెమ్ బై ఐటెమ్‌గా తయారు చేయండి. ఇక్కడ ధరలు చూపబడవు — మేము సమీక్షించి WhatsAppలో కోటేషన్ పంపుతాము!"},
    "plate_items_label": {"en": "🍃 Leaf Items (per guest)", "ta": "🍃 இலை பொருட்கள் (ஒரு நபருக்கு)", "te": "🍃 ఆకు ఐటెమ్స్ (ఒక్కొక్కరికి)"},
    "plate_submit_note": {"en": "After submitting, our team will review your leaf list and contact you with the final price.", "ta": "சமர்ப்பித்த பிறகு, எங்கள் குழு உங்கள் இலை பட்டியலை பரிசீலித்து இறுதி விலையுடன் தொடர்பு கொள்ளும்.", "te": "సమర్పించిన తర్వాత, మా టీమ్ మీ ఆకు లిస్ట్‌ను సమీక్షించి ఫైనల్ ధరతో మిమ్మల్ని సంప్రదిస్తుంది."},

    # ── Review page ──
    "review_title": {"en": "Loved Our Food?",  "ta": "எங்கள் உணவு பிடித்ததா?", "te": "మా ఫుడ్ నచ్చిందా?"},
    "review_desc":  {"en": "Tap below to leave us a quick Google review!", "ta": "கீழே தட்டி எங்களுக்கு ஒரு கூகுள் விமர்சனம் தரவும்!", "te": "క్రింద టాప్ చేసి మాకు గూగుల్ రివ్యూ ఇవ్వండి!"},
    "review_btn":   {"en": "⭐ Leave a Google Review", "ta": "⭐ கூகுள் விமர்சனம் தரவும்", "te": "⭐ గూగుల్ రివ్యూ ఇవ్వండి"},

    # ── Confirm page ──
    "confirm_title": {"en": "Order Received!", "ta": "ஆர்டர் பெறப்பட்டது!", "te": "ఆర్డర్ అందుకున్నాం!"},
    "confirm_wa":    {"en": "💬 Send to WhatsApp", "ta": "💬 WhatsApp க்கு அனுப்பவும்", "te": "💬 WhatsAppకు పంపండి"},
}


def t(key):
    """Return translated string for current session language, fallback to English."""
    lang = session.get("lang", "en")
    entry = TRANSLATIONS.get(key)
    if not entry:
        return key
    return entry.get(lang, entry.get("en", key))


def current_lang():
    return session.get("lang", "en")
