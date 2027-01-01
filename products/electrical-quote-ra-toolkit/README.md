# Electrical Quote → Re-price → RA Bill Toolkit (India)

For electrical subcontractors who lose money when copper moves between quote and purchase.

**What it does**
- Item BOQ / point-wiring quotation with GST, validity, 50% advance terms
- Copper-change re-pricing: only the copper-sensitive share of each rate moves
- RA bill: work done %, previous billed, retention, TDS, GST, advance recovery, net payable
- Indicative cable current / voltage-drop / MCB check (IS/CEA disclaimer — not a design sign-off)
- WhatsApp-ready quotation text
- Dated rate-card CSV template (bring your own dealer rates — that is the moat)

**Quick start**
```bash
PYTHONPATH=src python3 -m electrical_toolkit.cli demo
PYTHONPATH=src python3 -m electrical_toolkit.cli cable --kw 3 --length 30 --size 2.5
PYTHONPATH=src python3 -m electrical_toolkit.cli ra --contract 100000 --done-pct 50
PYTHONPATH=src python3 -m pytest tests -q   # or: python3 -m unittest discover tests
```

**Honesty note:** example rates are placeholders. Replace with your dated dealer rate card before quoting a client. Calculations are indicative; a licensed engineer must verify design, protection and compliance.

Built by Amitabha Chakraborty, electrical engineer (Kolkata). BOQ/SLD service: https://itab-boq-desk.vercel.app/
