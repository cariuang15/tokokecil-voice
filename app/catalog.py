"""Seed catalog for Dapur Sari, a small Indonesian home kitchen."""
PRODUCTS = [
    {"id": "nasi-ayam", "name": "Nasi Ayam Geprek", "price": 15000, "keywords": ["ayam geprek", "geprek", "ayam"]},
    {"id": "nasi-rendang", "name": "Nasi Rendang Sapi", "price": 22000, "keywords": ["rendang", "sapi"]},
    {"id": "mie-goreng", "name": "Mie Goreng Telur", "price": 13000, "keywords": ["mie goreng", "mie", "telur"]},
    {"id": "es-teh", "name": "Es Teh Manis", "price": 5000, "keywords": ["es teh", "teh"]},
    {"id": "kerupuk", "name": "Kerupuk Udang", "price": 3000, "keywords": ["kerupuk"]},
]
SHOP = {"name": "Dapur Sari", "hours": "setiap hari jam 8 pagi sampai 8 malam", "area": "antar radius 3 kilometer"}

def find_product(text):
    t = (text or "").lower()
    best = None
    for p in PRODUCTS:
        for k in p["keywords"]:
            if k in t and (best is None or len(k) > best[0]):
                best = (len(k), p)
    return best[1] if best else None

def rupiah(n):
    return "Rp" + f"{n:,}".replace(",", ".")
