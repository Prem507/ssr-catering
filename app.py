from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
import json, os
from datetime import datetime
from translations import t, current_lang

app = Flask(__name__)
app.jinja_env.add_extension('jinja2.ext.loopcontrols')
app.secret_key = "ssr_catering_secret_2024"
app.jinja_env.globals['t'] = t
app.jinja_env.globals['current_lang'] = current_lang

ORDERS_FILE        = "orders.json"
MENU_FILE          = "menu_data.json"
EVENTS_FILE        = "events_data.json"
PRODUCTS_FILE      = "products_data.json"
BOOKING_FOODS_FILE = "booking_foods_data.json"
LEAF_ITEMS_FILE    = "leaf_items_data.json"

WHATSAPP_NUMBER = "917094544434"   # 91 + 7094544434

# ── Default Veg Menu (10 items) ────────────────────────────────────────────
DEFAULT_VEG_ITEMS = [
    {"name": "Boiled Rice",        "price": 60,  "desc": "Fresh ponni boiled rice",          "grocery": {"Rice": 1.0},              "type": "veg"},
    {"name": "Sambar",             "price": 80,  "desc": "Toor dal sambar with vegetables",  "grocery": {"Toor Dal": 0.1, "Tamarind": 0.02, "Tomato": 0.1}, "type": "veg"},
    {"name": "Rasam",              "price": 60,  "desc": "Thin peppery tomato rasam",        "grocery": {"Tamarind": 0.01, "Pepper": 0.01, "Tomato": 0.05}, "type": "veg"},
    {"name": "Kootu (Mixed Veg)", "price": 120, "desc": "Mixed veg kootu with coconut",     "grocery": {"Mixed Veg": 0.6, "Coconut": 0.1},  "type": "veg"},
    {"name": "Beans Poriyal",      "price": 100, "desc": "Stir fried beans with coconut",   "grocery": {"Beans": 0.7, "Coconut": 0.05},     "type": "veg"},
    {"name": "Avial",              "price": 150, "desc": "Kerala style mixed veg in coconut","grocery": {"Mixed Veg": 0.5, "Coconut": 0.2},  "type": "veg"},
    {"name": "Payasam",            "price": 200, "desc": "Kheer / Payasam with milk & sugar","grocery": {"Milk": 0.8, "Sugar": 0.1},         "type": "veg"},
    {"name": "Kesari",             "price": 180, "desc": "Rava kesari with saffron & ghee", "grocery": {"Rava": 0.25, "Sugar": 0.3, "Ghee": 0.05}, "type": "veg"},
    {"name": "Curd",               "price": 70,  "desc": "Fresh set curd / thayir",          "grocery": {"Curd": 1.0},               "type": "veg"},
    {"name": "Papad",              "price": 5,   "desc": "Fried urad papad",                 "grocery": {"Papad": 1},                "type": "veg"},
]

# ── Default Non-Veg Menu (10 items) ──────────────────────────────────────
DEFAULT_NONVEG_ITEMS = [
    {"name": "Chicken Curry",       "price": 350, "desc": "Spicy chicken gravy",             "grocery": {"Chicken": 0.8, "Onion": 0.1, "Tomato": 0.1},  "type": "non_veg"},
    {"name": "Mutton Curry",        "price": 550, "desc": "Rich mutton gravy",               "grocery": {"Mutton": 0.7, "Onion": 0.15, "Spices": 0.02}, "type": "non_veg"},
    {"name": "Fish Fry",            "price": 400, "desc": "Masala fish fry",                 "grocery": {"Fish": 0.8, "Masala": 0.03},                   "type": "non_veg"},
    {"name": "Egg Curry",           "price": 200, "desc": "Egg in spicy onion-tomato gravy", "grocery": {"Eggs": 2, "Onion": 0.1, "Tomato": 0.1},       "type": "non_veg"},
    {"name": "Chicken Biryani",     "price": 450, "desc": "Aromatic basmati chicken biryani","grocery": {"Chicken": 0.5, "Rice": 0.3, "Spices": 0.03},   "type": "non_veg"},
    {"name": "Mutton Biryani",      "price": 650, "desc": "Rich mutton dum biryani",         "grocery": {"Mutton": 0.4, "Rice": 0.3, "Spices": 0.04},   "type": "non_veg"},
    {"name": "Prawn Masala",        "price": 500, "desc": "Prawn in spicy tomato masala",    "grocery": {"Prawn": 0.6, "Onion": 0.1, "Masala": 0.03},   "type": "non_veg"},
    {"name": "Fish Curry",          "price": 380, "desc": "Tamarind-based fish curry",       "grocery": {"Fish": 0.7, "Tamarind": 0.02, "Spices": 0.02}, "type": "non_veg"},
    {"name": "Chicken 65",          "price": 300, "desc": "Deep fried spicy chicken 65",     "grocery": {"Chicken": 0.5, "Masala": 0.04},                "type": "non_veg"},
    {"name": "Mutton Chukka",       "price": 600, "desc": "Dry roasted mutton chukka",       "grocery": {"Mutton": 0.5, "Spices": 0.05, "Onion": 0.1},  "type": "non_veg"},
]

# ── Default Snacks & Extras ───────────────────────────────────────────────
DEFAULT_EXTRAS = [
    {"name": "Medu Vada",  "price": 15,  "desc": "Crispy urad dal vada",         "grocery": {"Urad Dal": 0.05}, "type": "veg"},
    {"name": "Poori",      "price": 10,  "desc": "Wheat flour deep fried poori", "grocery": {"Wheat Flour": 0.04}, "type": "veg"},
    {"name": "Pickle",     "price": 200, "desc": "Mango / lemon pickle",         "grocery": {"Pickle": 1.0},   "type": "veg"},
    {"name": "Halwa",      "price": 250, "desc": "Carrot / Moong dal halwa",     "grocery": {"Carrot": 0.4, "Ghee": 0.08}, "type": "veg"},
    {"name": "Ladoo",      "price": 30,  "desc": "Besan or boondi ladoo",        "grocery": {"Besan": 0.05},   "type": "veg"},
]

DEFAULT_MENU = [
    {"category": "🟢 Veg Items",          "type": "veg",     "dishes": DEFAULT_VEG_ITEMS},
    {"category": "🔴 Non-Veg Items",      "type": "non_veg", "dishes": DEFAULT_NONVEG_ITEMS},
    {"category": "🍿 Snacks & Extras",    "type": "veg",     "dishes": DEFAULT_EXTRAS},
]

# ── Default Events ────────────────────────────────────────────────────────
DEFAULT_EVENTS = [
    {"id":"marriage","name":"Marriage / Wedding","icon":"💍","color":"#c8963e","desc":"Full traditional wedding feast on banana leaf","leaf_items":[{"item":"Rice (Boiled)","qty_per_head":0.3,"unit":"kg"},{"item":"Sambar","qty_per_head":0.15,"unit":"kg"},{"item":"Rasam","qty_per_head":0.1,"unit":"litre"},{"item":"Kootu (Mixed Veg)","qty_per_head":0.1,"unit":"kg"},{"item":"Poriyal (Beans)","qty_per_head":0.08,"unit":"kg"},{"item":"Avial","qty_per_head":0.1,"unit":"kg"},{"item":"Papad","qty_per_head":2,"unit":"pieces"},{"item":"Pickle","qty_per_head":0.02,"unit":"kg"},{"item":"Sweet (Payasam)","qty_per_head":0.15,"unit":"litre"},{"item":"Sweet (Kesari)","qty_per_head":0.1,"unit":"kg"},{"item":"Banana","qty_per_head":1,"unit":"pieces"},{"item":"Curd","qty_per_head":0.1,"unit":"kg"},{"item":"Ghee","qty_per_head":0.02,"unit":"litre"},{"item":"Banana Leaf","qty_per_head":1,"unit":"pieces"}],"price_per_head":450},
    {"id":"death_ceremony","name":"Death Ceremony / Sadavinai","icon":"🕯️","color":"#888888","desc":"Simple traditional sadhya for mourning ceremony","leaf_items":[{"item":"Rice (Boiled)","qty_per_head":0.3,"unit":"kg"},{"item":"Sambar","qty_per_head":0.15,"unit":"kg"},{"item":"Rasam","qty_per_head":0.1,"unit":"litre"},{"item":"Kootu","qty_per_head":0.1,"unit":"kg"},{"item":"Poriyal","qty_per_head":0.08,"unit":"kg"},{"item":"Papad","qty_per_head":2,"unit":"pieces"},{"item":"Pickle","qty_per_head":0.02,"unit":"kg"},{"item":"Curd","qty_per_head":0.1,"unit":"kg"},{"item":"Banana Leaf","qty_per_head":1,"unit":"pieces"}],"price_per_head":200},
    {"id":"birthday","name":"Birthday Celebration","icon":"🎂","color":"#e07b39","desc":"Festive meals with sweets and special items","leaf_items":[{"item":"Rice (Boiled)","qty_per_head":0.3,"unit":"kg"},{"item":"Sambar","qty_per_head":0.15,"unit":"kg"},{"item":"Rasam","qty_per_head":0.1,"unit":"litre"},{"item":"Poriyal","qty_per_head":0.1,"unit":"kg"},{"item":"Papad","qty_per_head":2,"unit":"pieces"},{"item":"Sweet (Halwa)","qty_per_head":0.1,"unit":"kg"},{"item":"Payasam","qty_per_head":0.15,"unit":"litre"},{"item":"Curd","qty_per_head":0.1,"unit":"kg"},{"item":"Banana Leaf","qty_per_head":1,"unit":"pieces"}],"price_per_head":280},
    {"id":"house_warming","name":"House Warming / Grihapravesam","icon":"🏠","color":"#b87333","desc":"Traditional feast for new home blessing","leaf_items":[{"item":"Rice (Boiled)","qty_per_head":0.3,"unit":"kg"},{"item":"Sambar","qty_per_head":0.15,"unit":"kg"},{"item":"Rasam","qty_per_head":0.1,"unit":"litre"},{"item":"Kootu","qty_per_head":0.1,"unit":"kg"},{"item":"Poriyal","qty_per_head":0.08,"unit":"kg"},{"item":"Papad","qty_per_head":2,"unit":"pieces"},{"item":"Sweet (Payasam)","qty_per_head":0.15,"unit":"litre"},{"item":"Curd","qty_per_head":0.1,"unit":"kg"},{"item":"Banana Leaf","qty_per_head":1,"unit":"pieces"}],"price_per_head":300},
    {"id":"naming_ceremony","name":"Naming Ceremony / Namakaran","icon":"👶","color":"#d4a0c0","desc":"Joyful celebration for new born naming","leaf_items":[{"item":"Rice (Boiled)","qty_per_head":0.25,"unit":"kg"},{"item":"Sambar","qty_per_head":0.12,"unit":"kg"},{"item":"Rasam","qty_per_head":0.1,"unit":"litre"},{"item":"Poriyal","qty_per_head":0.08,"unit":"kg"},{"item":"Papad","qty_per_head":2,"unit":"pieces"},{"item":"Sweet (Halwa)","qty_per_head":0.1,"unit":"kg"},{"item":"Curd","qty_per_head":0.1,"unit":"kg"},{"item":"Banana Leaf","qty_per_head":1,"unit":"pieces"}],"price_per_head":250},
    {"id":"corporate","name":"Corporate / Office Event","icon":"💼","color":"#4a7eb5","desc":"Professional catering for office functions","leaf_items":[{"item":"Rice (Boiled)","qty_per_head":0.25,"unit":"kg"},{"item":"Sambar","qty_per_head":0.12,"unit":"kg"},{"item":"Dal","qty_per_head":0.1,"unit":"kg"},{"item":"Poriyal","qty_per_head":0.08,"unit":"kg"},{"item":"Papad","qty_per_head":2,"unit":"pieces"},{"item":"Curd","qty_per_head":0.1,"unit":"kg"},{"item":"Banana Leaf","qty_per_head":1,"unit":"pieces"}],"price_per_head":180},
]

# ── Default Products (Home Made Products) ──────────────────────────────────
DEFAULT_PRODUCTS = [
    # Powders
    {"id":"p1","category":"Powders","name":"Andhra Podi",        "price":120,"desc":"Spicy Andhra-style gun powder for rice & idli","unit":"250g","img":"🌶️"},
    {"id":"p2","category":"Powders","name":"Special Andhra Podi","price":150,"desc":"Extra special Andhra podi with more spice blend","unit":"250g","img":"🌶️"},
    {"id":"p3","category":"Powders","name":"Murungai Powder",    "price":100,"desc":"Drumstick leaf powder, rich in iron & nutrients","unit":"100g","img":"🌿"},
    {"id":"p4","category":"Powders","name":"Curry Leaves Powder","price":90, "desc":"Aromatic curry leaves powder for rice & snacks","unit":"100g","img":"🍃"},
    # Pickles
    {"id":"p5","category":"Pickles","name":"Mango Pickle",  "price":180,"desc":"Traditional spicy raw mango pickle","unit":"500g","img":"🥭"},
    {"id":"p6","category":"Pickles","name":"Lemon Pickle",  "price":160,"desc":"Tangy lemon pickle with spices",   "unit":"500g","img":"🍋"},
    {"id":"p7","category":"Pickles","name":"Citron Pickle", "price":200,"desc":"Narthangai pickle with herbal benefits","unit":"500g","img":"🟡"},
    {"id":"p8","category":"Pickles","name":"Tomato Pickle", "price":150,"desc":"Homemade tangy tomato pickle",    "unit":"500g","img":"🍅"},
    # Fried Appalam
    {"id":"p9", "category":"Fried Appalam","name":"Rice Appalam",  "price":80, "desc":"Crispy traditional rice appalam","unit":"200g","img":"🫓"},
    {"id":"p10","category":"Fried Appalam","name":"Spicy Appalam",  "price":90, "desc":"Spicy masala fried appalam",  "unit":"200g","img":"🌶️"},
    {"id":"p11","category":"Fried Appalam","name":"Sundakka Dry",   "price":110,"desc":"Dried turkey berry / sundakkai","unit":"100g","img":"🫘"},
]

# ── Default "Common Foods" for Catering Booking (Veg/NonVeg/Both) ─────────
# Prices kept for admin reference / grocery only — NOT shown to customers.
DEFAULT_BOOKING_FOODS = {
    "veg": [
        {"name": "Boiled Rice",   "price": 60,  "unit": "kg"},
        {"name": "Sambar",        "price": 80,  "unit": "litre"},
        {"name": "Rasam",         "price": 60,  "unit": "litre"},
        {"name": "Kootu (Mixed Veg)", "price": 120, "unit": "kg"},
        {"name": "Beans Poriyal", "price": 100, "unit": "kg"},
        {"name": "Avial",         "price": 150, "unit": "kg"},
        {"name": "Payasam",       "price": 200, "unit": "litre"},
        {"name": "Curd",          "price": 70,  "unit": "kg"},
        {"name": "Papad",         "price": 5,   "unit": "piece"},
        {"name": "Pickle",        "price": 200, "unit": "kg"},
    ],
    "non_veg": [
        {"name": "Chicken Curry",   "price": 350, "unit": "kg"},
        {"name": "Mutton Curry",    "price": 550, "unit": "kg"},
        {"name": "Fish Fry",        "price": 400, "unit": "kg"},
        {"name": "Egg Curry",       "price": 200, "unit": "kg"},
        {"name": "Chicken Biryani", "price": 450, "unit": "kg"},
        {"name": "Mutton Biryani",  "price": 650, "unit": "kg"},
        {"name": "Prawn Masala",    "price": 500, "unit": "kg"},
        {"name": "Fish Curry",      "price": 380, "unit": "kg"},
        {"name": "Chicken 65",      "price": 300, "unit": "kg"},
        {"name": "Mutton Chukka",   "price": 600, "unit": "kg"},
    ],
}

# ── Default Leaf Items for Plate (Per-Leaf) Catering ──
# qty_per_head/unit retained for admin grocery reference only — customers
# just see a checklist of item names.
DEFAULT_LEAF_ITEMS = [
    {"item": "Rice (Boiled)",      "qty_per_head": 0.3,  "unit": "kg"},
    {"item": "Sambar",             "qty_per_head": 0.15, "unit": "litre"},
    {"item": "Rasam",              "qty_per_head": 0.1,  "unit": "litre"},
    {"item": "Kootu (Mixed Veg)",  "qty_per_head": 0.1,  "unit": "kg"},
    {"item": "Poriyal (Beans)",    "qty_per_head": 0.08, "unit": "kg"},
    {"item": "Avial",              "qty_per_head": 0.1,  "unit": "kg"},
    {"item": "Papad",              "qty_per_head": 2,    "unit": "pieces"},
    {"item": "Pickle",             "qty_per_head": 0.02, "unit": "kg"},
    {"item": "Sweet (Payasam)",    "qty_per_head": 0.15, "unit": "litre"},
    {"item": "Curd",               "qty_per_head": 0.1,  "unit": "kg"},
    {"item": "Banana",             "qty_per_head": 1,    "unit": "pieces"},
    {"item": "Banana Leaf",        "qty_per_head": 1,    "unit": "pieces"},
]

# ── File helpers ─────────────────────────────────────────────────────────────
def load_json(path, default):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return default

def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def load_orders():        return load_json(ORDERS_FILE, [])
def load_menu():           return load_json(MENU_FILE, DEFAULT_MENU)
def load_events():         return load_json(EVENTS_FILE, DEFAULT_EVENTS)
def load_products():       return load_json(PRODUCTS_FILE, DEFAULT_PRODUCTS)
def load_booking_foods():  return load_json(BOOKING_FOODS_FILE, DEFAULT_BOOKING_FOODS)
def load_leaf_items():     return load_json(LEAF_ITEMS_FILE, DEFAULT_LEAF_ITEMS)

def save_order(order_data):
    orders = load_orders()
    order_data["id"]        = len(orders) + 1
    order_data["timestamp"] = datetime.now().strftime("%d-%m-%Y %H:%M")
    order_data["status"]    = order_data.get("status","Pending")
    orders.append(order_data)
    save_json(ORDERS_FILE, orders)
    return order_data["id"]

def build_whatsapp_message(order):
    """Build WhatsApp message from order dict. No prices/maths — just a clear list."""
    lines = [
        f"🍽️ *NEW ORDER #{order['id']} — SSR Catering*",
        f"📂 *Type:* {order.get('order_type','Function Order')}",
        f"",
        f"👤 *Name:* {order.get('name','')}",
        f"📞 *Phone:* {order.get('phone','')}",
        f"📅 *Event Date:* {order.get('event_date','')}",
        f"🎉 *Function:* {order.get('event_type','Not specified')}",
        f"👥 *Guests:* {order.get('guests','?')}",
        f"📍 *Address:* {order.get('address','')}",
        f"",
    ]
    if order.get("event_pkg"):
        pkg = order["event_pkg"]
        lines.append(f"📦 *Package:* {pkg.get('icon','')} {pkg.get('name','')}")
    if order.get("selected_items"):
        lines.append(f"✅ *Selected Items:*")
        for n in order["selected_items"]:
            lines.append(f"  • {n}")
    if order.get("leaf_items"):
        lines.append(f"🍃 *Leaf Items:*")
        for n in order["leaf_items"]:
            lines.append(f"  • {n}")
    if order.get("custom_items"):
        lines.append(f"➕ *Customer's Own Items:*")
        for n in order["custom_items"]:
            lines.append(f"  • {n}")
    if order.get("product_cart"):
        lines.append(f"🛍️ *Home Made Products:*")
        for p in order["product_cart"]:
            lines.append(f"  • {p['name']} x{p['qty']} = ₹{p['price']*p['qty']}")
        total = sum(p["price"]*p["qty"] for p in order["product_cart"])
        lines += [f"", f"💰 *Total: ₹{total}*"]
    else:
        budget = (order.get("budget") or "").strip()
        if budget:
            lines += [f"", f"💰 *Customer's Expected Total/Budget:* {budget}"]
        else:
            lines += [f"", f"💰 *Total:* To be discussed on call"]
    if order.get("notes"):
        lines.append(f"📝 *Notes:* {order['notes']}")
    return "\n".join(lines)

# ══════════════════════════════════════════════════════════════════════════
# LANGUAGE
# ══════════════════════════════════════════════════════════════════════════
@app.route("/lang/<code>")
def set_language(code):
    if code in ("en", "ta", "te"):
        session["lang"] = code
    return redirect(request.referrer or url_for("home"))

# ══════════════════════════════════════════════════════════════════════════
# CUSTOMER ROUTES — HOME
# ══════════════════════════════════════════════════════════════════════════
@app.route("/")
def home():
    return render_template("home.html",
        menu=load_menu(), events=load_events(), products=load_products())

# ══════════════════════════════════════════════════════════════════════════
# CATERING BOOKING (Veg / Non-Veg / Both) — separate pages
# ══════════════════════════════════════════════════════════════════════════
@app.route("/booking")
def booking_select():
    return render_template("booking_select.html")

@app.route("/booking/<food_type>", methods=["GET", "POST"])
def booking_foods(food_type):
    if food_type not in ("veg", "non_veg", "both"):
        return redirect(url_for("booking_select"))

    bf = load_booking_foods()

    if food_type == "veg":
        items = bf["veg"]
    elif food_type == "non_veg":
        items = bf["non_veg"]
    else:  # both
        items = bf["veg"] + bf["non_veg"]

    if request.method == "POST":
        selected_json = request.form.get("selected_items_data", "[]")
        custom_json   = request.form.get("custom_items_data", "[]")
        try: selected_items = json.loads(selected_json)
        except: selected_items = []
        try: custom_items = json.loads(custom_json)
        except: custom_items = []

        order_data = {
            "order_type":  "Catering Booking (" + food_type.replace("_"," ").title() + ")",
            "food_pref":   food_type,
            "name":        request.form.get("name","").strip(),
            "phone":       request.form.get("phone","").strip(),
            "event_date":  request.form.get("event_date",""),
            "event_type":  request.form.get("event_type","").strip(),
            "guests":      int(request.form.get("guests") or 0),
            "address":     request.form.get("address","").strip(),
            "budget":      request.form.get("budget","").strip(),
            "notes":       request.form.get("notes","").strip(),
            "selected_items": selected_items,
            "custom_items": custom_items,
            "event_pkg":   None,
            "product_cart": [],
            "leaf_items":  [],
            "total":       0,
        }
        if not order_data["name"] or not order_data["phone"]:
            flash("Please fill your name and phone number!", "error")
            return redirect(url_for("booking_foods", food_type=food_type))

        order_id = save_order(order_data)
        order_data["id"] = order_id
        wa_msg = build_whatsapp_message(order_data)
        return redirect(url_for("confirm", order_id=order_id, wa_msg=wa_msg, wa_num=WHATSAPP_NUMBER))

    return render_template("booking_foods.html", food_type=food_type, items=items)

# ══════════════════════════════════════════════════════════════════════════
# PER-LEAF (PLATE) CATERING — checklist only, no prices/qty shown
# ══════════════════════════════════════════════════════════════════════════
@app.route("/plate-catering", methods=["GET", "POST"])
def plate_catering():
    leaf_items = load_leaf_items()

    if request.method == "POST":
        leaf_json = request.form.get("leaf_items_data", "[]")
        try: items = json.loads(leaf_json)
        except: items = []

        order_data = {
            "order_type": "Per-Leaf Catering",
            "name":       request.form.get("name","").strip(),
            "phone":      request.form.get("phone","").strip(),
            "event_date": request.form.get("event_date",""),
            "event_type": request.form.get("event_type","").strip(),
            "guests":     int(request.form.get("guests") or 0),
            "address":    request.form.get("address","").strip(),
            "budget":     request.form.get("budget","").strip(),
            "notes":      request.form.get("notes","").strip(),
            "selected_items": [],
            "custom_items": [],
            "event_pkg":  None,
            "product_cart": [],
            "leaf_items": items,
            "total":      0,
            "status":     "Pending",
        }
        if not order_data["name"] or not order_data["phone"]:
            flash("Please fill your name and phone number!", "error")
            return redirect(url_for("plate_catering"))

        order_id = save_order(order_data)
        order_data["id"] = order_id
        wa_msg = build_whatsapp_message(order_data)
        return redirect(url_for("confirm", order_id=order_id, wa_msg=wa_msg, wa_num=WHATSAPP_NUMBER))

    return render_template("plate_catering.html", leaf_items=leaf_items)

# ══════════════════════════════════════════════════════════════════════════
# HOME MADE PRODUCTS — Buy Now → admin
# ══════════════════════════════════════════════════════════════════════════
@app.route("/products")
def products():
    return render_template("products.html", products=load_products())

@app.route("/products/buy", methods=["POST"])
def buy_product():
    prod_json = request.form.get("product_cart_data","[]")
    try: product_cart = json.loads(prod_json)
    except: product_cart = []
    total = sum(p["price"]*p["qty"] for p in product_cart)
    order_data = {
        "order_type":   "Home Made Products",
        "name":         request.form.get("name","").strip(),
        "phone":        request.form.get("phone","").strip(),
        "address":      request.form.get("address","").strip(),
        "notes":        request.form.get("notes","").strip(),
        "budget":       "",
        "event_date":   datetime.now().strftime("%d-%m-%Y"),
        "event_type":   "Product Purchase",
        "guests":       0,
        "selected_items": [],
        "event_pkg":    None,
        "product_cart": product_cart,
        "custom_items": [],
        "leaf_items":   [],
        "total":        total,
    }
    if not order_data["name"] or not order_data["phone"]:
        flash("Please fill your name and phone!", "error")
        return redirect(url_for("products"))
    order_id = save_order(order_data)
    order_data["id"] = order_id
    wa_msg = build_whatsapp_message(order_data)
    return redirect(url_for("confirm", order_id=order_id, wa_msg=wa_msg, wa_num=WHATSAPP_NUMBER))

# ══════════════════════════════════════════════════════════════════════════
# FUNCTION ORDER (original) — Events + Menu (checklist, no maths, no workers)
# ══════════════════════════════════════════════════════════════════════════
@app.route("/order", methods=["GET","POST"])
def order():
    if request.method == "POST":
        data = request.form
        selected_json = data.get("selected_items_data", "[]")
        event_json     = data.get("event_data", "{}")
        custom_json    = data.get("custom_items_data", "[]")
        leaf_json      = data.get("leaf_items_data", "[]")

        try: selected_items = json.loads(selected_json)
        except: selected_items = []
        try: event_pkg = json.loads(event_json)
        except: event_pkg = None
        try: custom_items = json.loads(custom_json)
        except: custom_items = []
        try: leaf_items = json.loads(leaf_json)
        except: leaf_items = []

        order_data = {
            "order_type":   "Function Order",
            "name":         data.get("name","").strip(),
            "phone":        data.get("phone","").strip(),
            "event_date":   data.get("event_date",""),
            "event_type":   data.get("event_type",""),
            "guests":       int(data.get("guests") or 0),
            "address":      data.get("address","").strip(),
            "budget":       data.get("budget","").strip(),
            "notes":        data.get("notes","").strip(),
            "selected_items": selected_items,
            "event_pkg":    event_pkg,
            "product_cart": [],
            "custom_items": custom_items,
            "leaf_items":   leaf_items,
            "total":        0,
        }
        if not order_data["name"] or not order_data["phone"]:
            flash("Please fill your name and phone number!", "error")
            return redirect(url_for("order"))

        order_id = save_order(order_data)
        order_data["id"] = order_id
        wa_msg   = build_whatsapp_message(order_data)
        return redirect(url_for("confirm", order_id=order_id,
                                wa_msg=wa_msg, wa_num=WHATSAPP_NUMBER))

    return render_template("order.html",
        menu=load_menu(), events=load_events())

@app.route("/confirm/<int:order_id>")
def confirm(order_id):
    orders = load_orders()
    o = next((x for x in orders if x["id"] == order_id), None)
    wa_msg = request.args.get("wa_msg","")
    wa_num = request.args.get("wa_num", WHATSAPP_NUMBER)
    return render_template("confirm.html", order=o, wa_msg=wa_msg, wa_num=wa_num)

@app.route("/review")
def review():
    return render_template("review.html")

# ══════════════════════════════════════════════════════════════════════════
# ADMIN ROUTES
# ══════════════════════════════════════════════════════════════════════════
@app.route("/admin")
def admin():
    all_orders = sorted(load_orders(), key=lambda x: x["id"], reverse=True)
    function_orders = [o for o in all_orders if o.get("order_type") in (None, "Function Order")]
    booking_orders  = [o for o in all_orders if (o.get("order_type") or "").startswith("Catering Booking")]
    plate_orders    = [o for o in all_orders if o.get("order_type") == "Per-Leaf Catering"]
    product_orders  = [o for o in all_orders if o.get("order_type") == "Home Made Products"]

    return render_template("admin.html",
        orders=all_orders,
        function_orders=function_orders,
        booking_orders=booking_orders,
        plate_orders=plate_orders,
        product_orders=product_orders)

@app.route("/admin/grocery/<int:order_id>")
def grocery(order_id):
    orders = load_orders()
    o = next((x for x in orders if x["id"] == order_id), None)
    if not o: return "Order not found", 404
    guests      = int(o.get("guests") or 0)
    grocery_map = {}

    # Build a name -> {qty_per_head, unit} lookup from event package + leaf item defaults
    leaf_lookup = {}
    pkg = o.get("event_pkg") or {}
    if pkg:
        events = load_events()
        ev = next((e for e in events if e.get("id") == pkg.get("id")), None)
        if ev:
            for li in ev.get("leaf_items", []):
                leaf_lookup[li["item"]] = {"qty_per_head": li["qty_per_head"], "unit": li["unit"]}
    for li in load_leaf_items():
        leaf_lookup.setdefault(li["item"], {"qty_per_head": li["qty_per_head"], "unit": li["unit"]})

    for name in (o.get("leaf_items") or []):
        info = leaf_lookup.get(name)
        if info and guests:
            total = info["qty_per_head"] * guests
            grocery_map[name] = {"qty": grocery_map.get(name,{}).get("qty",0)+total, "unit": info["unit"]}
        else:
            grocery_map.setdefault(name, {"qty": 0, "unit": "(qty to be decided)"})

    # Selected veg/non-veg/extra items — look up grocery ingredients per dish
    dish_lookup = {}
    for cat in load_menu():
        for d in cat.get("dishes", []):
            dish_lookup[d["name"]] = d.get("grocery", {})
    bf = load_booking_foods()
    for d in bf.get("veg", []) + bf.get("non_veg", []):
        dish_lookup.setdefault(d["name"], {})

    for name in (o.get("selected_items") or []):
        g = dish_lookup.get(name)
        if g:
            for ingr, qty_per_unit in g.items():
                total = qty_per_unit * (guests if guests else 1)
                grocery_map[ingr] = {"qty": grocery_map.get(ingr,{}).get("qty",0)+total, "unit":"kg"}
        else:
            grocery_map.setdefault(name, {"qty": 0, "unit": "(qty to be decided)"})

    for name in (o.get("custom_items") or []):
        grocery_map.setdefault(name, {"qty": 0, "unit": "(qty to be decided)"})

    return render_template("grocery.html", order=o, grocery=grocery_map, guests=guests)

@app.route("/admin/update_status", methods=["POST"])
def update_status():
    data   = request.json
    orders = load_orders()
    for o in orders:
        if o["id"] == data["id"]:
            o["status"] = data["status"]
            break
    save_json(ORDERS_FILE, orders)
    return jsonify({"success": True})

# ── Admin: Set final quote for Per-Leaf Catering order ──
@app.route("/admin/plate-price/<int:order_id>", methods=["GET","POST"])
def plate_price(order_id):
    orders = load_orders()
    o = next((x for x in orders if x["id"] == order_id), None)
    if not o:
        return "Order not found", 404

    if request.method == "POST":
        quote = request.form.get("quote","").strip()
        o["quote"]  = quote
        o["status"] = "Priced"
        save_json(ORDERS_FILE, orders)
        flash("Quote saved successfully!", "success")
        return redirect(url_for("admin"))

    return render_template("admin_plate_price.html", order=o)

# ── Admin: Menu / Events / Products management ──
@app.route("/admin/menu")
def admin_menu():
    return render_template("admin_menu.html",
        menu=load_menu(), events=load_events(),
        products=load_products(),
        booking_foods=load_booking_foods(), leaf_items=load_leaf_items())

@app.route("/admin/menu/save", methods=["POST"])
def save_menu():
    save_json(MENU_FILE, request.json)
    return jsonify({"success": True})

@app.route("/admin/events/save", methods=["POST"])
def save_events():
    save_json(EVENTS_FILE, request.json)
    return jsonify({"success": True})

@app.route("/admin/products/save", methods=["POST"])
def save_products():
    save_json(PRODUCTS_FILE, request.json)
    return jsonify({"success": True})

@app.route("/admin/booking-foods/save", methods=["POST"])
def save_booking_foods():
    save_json(BOOKING_FOODS_FILE, request.json)
    return jsonify({"success": True})

@app.route("/admin/leaf-items/save", methods=["POST"])
def save_leaf_items():
    save_json(LEAF_ITEMS_FILE, request.json)
    return jsonify({"success": True})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
