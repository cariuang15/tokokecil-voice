"""TwiML builders + call flow logic (pure functions, easy to test)."""
from xml.sax.saxutils import escape
from .catalog import PRODUCTS, SHOP, find_product, rupiah

VOICE = 'voice="Polly.Matthew" language="id-ID"'

def say(text):
    return f"<Say {VOICE}>{escape(text)}</Say>"

def twiml(*parts):
    return '<?xml version="1.0" encoding="UTF-8"?><Response>' + "".join(parts) + "</Response>"

def gather(action, prompt, num_digits=None):
    attrs = f'action="{action}" method="POST" input="speech dtmf" speechTimeout="auto" language="id-ID" timeout="6"'
    if num_digits:
        attrs += f' numDigits="{num_digits}"'
    return f"<Gather {attrs}>{say(prompt)}</Gather>"

def welcome():
    menu = ", ".join(f"{i+1} {p['name']} {rupiah(p['price'])}" for i, p in enumerate(PRODUCTS))
    prompt = (f"Halo, selamat datang di {SHOP['name']}. "
              f"Sebutkan pesanan Anda, atau tekan nomor menu. Menu hari ini: {menu}. "
              "Tekan 9 untuk info jam buka.")
    return twiml(gather("/voice/order", prompt),
                 say("Maaf, saya tidak mendengar. Silakan telepon lagi. Terima kasih."))

def handle_order(params):
    """Returns (twiml, pending_order_or_None)."""
    digits = (params.get("Digits") or "").strip()
    speech = (params.get("SpeechResult") or "").strip()
    if digits == "9":
        return twiml(say(f"Kami buka {SHOP['hours']}, {SHOP['area']}."), 
                     gather("/voice/order", "Sebutkan pesanan Anda, atau tekan nomor menu.")), None
    product = None
    qty = 1
    if digits.isdigit() and 1 <= int(digits) <= len(PRODUCTS):
        product = PRODUCTS[int(digits) - 1]
    elif speech:
        product = find_product(speech)
        for word in speech.lower().split():
            if word.isdigit():
                qty = max(1, min(50, int(word)))
    if not product:
        return twiml(gather("/voice/order",
                            "Maaf, menu itu belum ada. Sebutkan pesanan lain, misalnya nasi ayam geprek.")), None
    total = product["price"] * qty
    pending = {"item": product["name"], "qty": qty, "total": total,
               "from": params.get("From", ""), "call_sid": params.get("CallSid", "")}
    prompt = (f"Pesanan Anda: {qty} {product['name']}, total {rupiah(total)}. "
              "Tekan 1 atau bilang ya untuk konfirmasi. Tekan 2 untuk batal.")
    # pending order travels in the confirm URL (stateless webhook)
    import urllib.parse
    q = urllib.parse.urlencode(pending)
    return twiml(gather(f"/voice/confirm?{q}", prompt, num_digits=1)), pending

def handle_confirm(params, save):
    digits = (params.get("Digits") or "").strip()
    speech = (params.get("SpeechResult") or "").lower()
    if digits == "1" or "ya" in speech or "betul" in speech:
        order = save({"item": params.get("item", ""), "qty": int(params.get("qty", 1)),
                      "total": int(params.get("total", 0)),
                      "from": params.get("from", ""), "call_sid": params.get("call_sid", "")})
        return twiml(say(f"Terima kasih. Pesanan nomor {order['id']} diterima: "
                         f"{order['qty']} {order['item']}, total {rupiah(order['total'])}. "
                         "Kami antar sebentar lagi. Sampai jumpa.")), order
    return twiml(say("Pesanan dibatalkan. Terima kasih sudah menelepon.")), None
