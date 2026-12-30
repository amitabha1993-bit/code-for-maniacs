"""Match bank entries with book entries by amount and reference."""
def reconcile(bank,books):
    used=set(); matched=[]; unmatched_bank=[]
    for b in bank:
        hit=None
        for i,k in enumerate(books):
            if i not in used and k["amount"]==b["amount"] and k.get("ref")==b.get("ref"): hit=i; break
        if hit is None: unmatched_bank.append(b)
        else: used.add(hit); matched.append((b,books[hit]))
    unmatched_books=[k for i,k in enumerate(books) if i not in used]
    return {"matched":matched,"unmatched_bank":unmatched_bank,"unmatched_books":unmatched_books}
