# TokoKecil Voice

A phone AI agent that takes orders for small Indonesian shops, built for the
Twilio Voice AI Hackathon (Devpost). Customers call a Twilio number, hear the
menu in Indonesian, order by speaking or pressing keys, confirm, and the order
is saved for the seller. No app, no smartphone needed — important for small
sellers and their customers.

## How it works

- `POST /voice` — Twilio Voice webhook: greeting + menu, `<Gather>` speech/DTMF (id-ID)
- `POST /voice/order` — parses the spoken/pressed order (product + quantity), reads back the total, asks to confirm
- `POST /voice/confirm` — saves the confirmed order to `orders.json`
- `GET /orders` — seller view of saved orders (JSON)
- Press 9 anytime for opening hours. Unknown items get a polite re-prompt.

Pure Python 3 standard library. No dependencies, no API keys in code.

## Run locally

```bash
python3 server.py 8080
python3 -m unittest discover -s tests -v
```

## Connect a real Twilio number (needs a Twilio account)

1. Create a free Twilio trial account (no credit card) and get a phone number.
2. Expose this server over HTTPS (any host/tunnel).
3. In the Twilio console, set the number's Voice webhook to `https://<host>/voice` (POST).
4. Call the number and order: "saya mau 2 nasi ayam geprek", then press 1.

Seed shop: "Dapur Sari" home kitchen (edit `app/catalog.py` for a real shop).
