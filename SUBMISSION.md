# Devpost submission text (Twilio Voice AI Hackathon)

Project name: TokoKecil Voice
Tagline: A phone AI agent that takes orders for small Indonesian shops — no app needed.
Category: Best AI Phone Receptionist / Best Voice Agent for Customer Service

## Inspiration
Millions of small Indonesian sellers take orders by phone and chat, often while
cooking or serving. Customers without smartphones or data plans are left out.
A voice agent that answers, reads the menu in Indonesian, and records the order
gives every small shop a receptionist.

## What it does
Callers hear the shop menu in Indonesian, order by speaking ("saya mau 2 nasi
ayam geprek") or pressing keys, hear the total read back, confirm with 1 or
"ya", and the order is saved for the seller with caller number and total.
Press 9 for opening hours. Unknown items get a polite re-prompt.

## How we built it
Python 3 standard library only. A webhook server returns TwiML: Gather with
speech + DTMF input (id-ID), keyword/quantity parsing against the shop catalog,
stateless confirmation, JSON order storage, and a seller orders endpoint.
Unit tests replay realistic Twilio webhook payloads end to end.

## Challenges
Indonesian speech results are messy, so matching uses longest-keyword wins and
DTMF always works as fallback. Webhooks are stateless, so the pending order
travels in the confirmation action URL.

## What's next
Seller notifications (WhatsApp/Telegram), delivery address capture, multi-shop
catalogs, and Twilio ConversationRelay for a fully conversational agent.

Built with: Python, Twilio Voice, TwiML
Repo: https://github.com/cariuang15/tokokecil-voice (public, pushed 15 Dec 2026)
Deadline: 26 Jan 2027 08:00 WIB. Still needed before submit: Twilio trial
account + number (free, no card), public HTTPS host for the webhook, demo
video under 3 minutes.
