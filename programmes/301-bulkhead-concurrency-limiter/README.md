# 301 Bulkhead Concurrency Limiter

Global plus per-tenant concurrency caps so one tenant cannot starve others.

Skill in demand: API / web / DevOps / security. Original code, Python standard library only - no install needed, no network calls in tests, no real secrets (demo values only).

## Run

```bash
cd programmes/301-bulkhead-concurrency-limiter
python3 -c "import bulkhead_concurrency_limiter; help(bulkhead_concurrency_limiter)"
```

## Test

```bash
python3 -m unittest test_bulkhead_concurrency_limiter -v
```

## Low-price offer

Kom dam e chere dilam - setup help ₹299, small custom Python programme ₹499, electrical calculator / BOQ tool custom version ₹999. Preview first, pay only when it works. See [OFFER.md](../../OFFER.md).
