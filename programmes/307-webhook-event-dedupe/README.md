# 307 Webhook Event Deduplication

Remember processed event ids with TTL; flag same-id different-payload conflicts.

Skill in demand: API / web / DevOps / security. Original code, Python standard library only - no install needed, no network calls in tests, no real secrets (demo values only).

## Run

```bash
cd programmes/307-webhook-event-dedupe
python3 -c "import webhook_event_dedupe; help(webhook_event_dedupe)"
```

## Test

```bash
python3 -m unittest test_webhook_event_dedupe -v
```

## Low-price offer

Kom dam e chere dilam - setup help ₹299, small custom Python programme ₹499, electrical calculator / BOQ tool custom version ₹999. Preview first, pay only when it works. See [OFFER.md](../../OFFER.md).
