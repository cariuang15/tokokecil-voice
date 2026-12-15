import json, os, threading, time
_lock = threading.Lock()
PATH = os.environ.get("ORDERS_PATH", os.path.join(os.path.dirname(__file__), "..", "orders.json"))

def save_order(order):
    order = dict(order, id=int(time.time() * 1000) % 100000000, status="baru")
    with _lock:
        data = []
        if os.path.exists(PATH):
            try: data = json.load(open(PATH))
            except Exception: data = []
        data.append(order)
        json.dump(data, open(PATH, "w"), ensure_ascii=False, indent=2)
    return order

def list_orders():
    if os.path.exists(PATH):
        try: return json.load(open(PATH))
        except Exception: return []
    return []
