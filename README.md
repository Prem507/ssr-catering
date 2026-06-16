# SSR Catering Service — Website (v3)

A full-featured Flask website for SSR Catering with home-made products, veg/non-veg/both
catering booking, per-leaf custom catering, worker hiring, and a multi-section admin panel.
Supports **English, Tamil and Telugu**.

---

## 🆕 What's New in v3

1. **Home page reordered** — "Home Made Products" (Powders, Pickles, Fried Appalam) now
   appear first, right after the hero section.
2. **Catering Booking (Veg / Non-Veg / Both)** — `/booking`
   - Choose Veg, Non-Veg, or Both → goes to a dedicated page listing common food items
     (Rice, Sambar, Rasam, etc.)
   - Tick items + set quantity, **delete** any item from the list, click
     **"+ Add Random Food"** to pull a suggestion from the random pool, or
     **"+ Add Your Own Item"** to add a custom dish with your own rate.
   - Submit → order is saved and sent to **Admin Panel** + WhatsApp (+91 70945 44434).
3. **Per-Leaf Catering** — `/plate-catering`
   - Customer builds their banana-leaf menu item by item (add/edit/delete), sets
     quantity per head — **no prices shown to the customer**.
   - On submit, the order goes to Admin with status **"Pending Price"**.
   - Admin opens **"Set Price"** on that order, enters price per unit for every item,
     the page auto-calculates line totals & grand total (Qty/head × Guests × Price/unit),
     and saves — order status becomes **"Priced"**.
4. **Home Made Products → Buy Now** — adds to cart, customer details captured, order
   appears in Admin under **"Home Products"** tab and is sent to WhatsApp.
5. **Admin Panel tabs** — `/admin`
   - All Orders / Function Orders / Catering Booking / Per-Leaf / Home Products
   - Each order shows type tag, items, leaf items (with admin price if set), totals,
     WhatsApp quick-reply button, Grocery List, and status buttons.
6. **Admin → Menu & Settings** — `/admin/menu`
   - Veg Menu, Non-Veg Menu, Extras, Function Packages, Workers, Products — **plus**:
   - **Booking Foods** tab — edit the Veg/Non-Veg lists shown on `/booking/<type>`
     pages, and the "Random Food" suggestion pools.
   - **Leaf Items** tab — edit the default item list shown on `/plate-catering`
     (no prices — those are set per-order by admin).
7. **Language Switcher (EN / தமிழ் / తెలుగు)** — top-right of every page. Stored in
   session. Key UI text (nav, home, booking pages, plate catering, review, confirm)
   is translated via `translations.py`. Add more strings/languages there.

---

## 📂 Key Files

| File | Purpose |
|------|---------|
| `app.py` | All routes, default data, order logic |
| `translations.py` | EN / TA / TE translation dictionary + `t()` helper |
| `templates/home.html` | Landing page (products first) |
| `templates/booking_select.html` | Veg / Non-Veg / Both selector |
| `templates/booking_foods.html` | Food list + custom items + random food |
| `templates/plate_catering.html` | Per-leaf builder (no prices) |
| `templates/admin.html` | Tabbed orders dashboard |
| `templates/admin_plate_price.html` | Admin sets prices for per-leaf orders |
| `templates/admin_menu.html` | Manage menu, events, workers, products, booking foods, leaf items |

### Data files (auto-created, JSON)
- `orders.json` — all customer orders
- `menu_data.json` — Veg/Non-Veg/Extras menu (used by the `/order` page)
- `booking_foods_data.json` — Veg/Non-Veg lists + random pools for `/booking/<type>`
- `leaf_items_data.json` — default leaf items for `/plate-catering`
- `events_data.json`, `workers_data.json`, `products_data.json`

---

## 🚀 Deploy FREE on Render.com

### Step 1 — Upload to GitHub
1. Go to https://github.com and create a new repository
2. Upload all project files
3. Make sure all files are committed

### Step 2 — Deploy on Render (Free)
1. Go to https://render.com and sign up (free)
2. Click **New** → **Web Service**
3. Connect your GitHub repo
4. Fill in:
   - **Name**: ssr-catering
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Plan**: Free
5. Click **Deploy** 🎉

Your site will be live at: `https://ssr-catering.onrender.com`

---

## ⭐ Set Up Google Review QR Code

1. Go to Google Maps and search for your business
2. Click on your business listing
3. Click **Get more reviews** — it will give you a short link like:
   `https://g.page/r/YOUR-ID/review`
4. Open `templates/review.html` and `templates/home.html`, replace the link
   `https://g.page/r/ssr-catering/review` with your real link.
5. Replace `static/images/review_qr.png` with your QR code image.

---

## 📱 Pages

| Page | URL | Purpose |
|------|-----|---------|
| Home | `/` | Landing page — products, booking, plate catering, events, workers |
| Catering Booking | `/booking` | Choose Veg / Non-Veg / Both |
| Booking Foods | `/booking/<veg\|non_veg\|both>` | Select food items, custom items, random food |
| Per-Leaf Catering | `/plate-catering` | Build banana-leaf menu (no price) |
| Function Order | `/order` | Original full order form (events, workers, menu) |
| Home Products | `/products` | Powders, pickles, appalams — Buy Now |
| Workers | `/workers` | Hire cook teams |
| Confirm | `/confirm/<id>` | Order confirmation + WhatsApp button |
| Review | `/review` | Google review QR code |
| Admin | `/admin` | Tabbed dashboard — all order types |
| Admin Set Price | `/admin/plate-price/<id>` | Price per-leaf orders |
| Admin Menu & Settings | `/admin/menu` | Manage all menus, foods, leaf items |
| Language | `/lang/<en\|ta\|te>` | Switch site language |

---

## 🛠 Local Testing

```bash
pip install -r requirements.txt
python app.py
# Open http://localhost:5000
```

---

## 📋 Admin Panel

Visit `/admin` to:
- See all customer orders grouped by type (tabs)
- Set custom price for Per-Leaf Catering orders
- Mark orders as Confirmed / Completed / Cancelled
- Open WhatsApp chat directly with the customer
- Generate grocery list / print

Visit `/admin/menu` to:
- Edit Veg/Non-Veg/Extras menu items, prices, descriptions
- Edit Function Packages (event types + leaf items + price/head)
- Edit Worker packages
- Edit Home Made Products (Powders, Pickles, Fried Appalam)
- Edit Catering Booking food lists + random food pools
- Edit Per-Leaf Catering default item list

> **Tip**: Add a password / login to `/admin` and `/admin/menu` before going live!

---

## 🌐 Multi-language

Language switcher (EN / தமிழ் / తెలుగు) is in the navbar on every page. To add or edit
translations, open `translations.py` — each key has `en`, `ta`, `te` values. Add new
keys and reference them in templates with `{{ t('your_key') }}`.
