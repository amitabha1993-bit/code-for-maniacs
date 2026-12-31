"""HTTP Content Negotiation. Choose the best response media type from an Accept header with q-values and wildcards."""
def parse_accept(header):
    entries=[]
    for part in (header or "*/*").split(","):
        part=part.strip()
        if not part: continue
        bits=[b.strip() for b in part.split(";")]; media=bits[0].lower(); q=1.0
        for b in bits[1:]:
            if b.startswith("q="):
                try: q=float(b[2:])
                except ValueError: q=0.0
        entries.append((media,max(0.0,min(1.0,q))))
    return entries
def negotiate(header,available):
    best=None; best_score=(-1,-1)
    for idx,candidate in enumerate(available):
        cand=candidate.lower(); score=0.0; specificity=-1
        for media,q in parse_accept(header):
            if media==cand: s=2
            elif media.endswith("/*") and cand.split("/")[0]==media.split("/")[0]: s=1
            elif media=="*/*": s=0
            else: continue
            if (q,s)>(score,specificity): score,specificity=q,s
        key=(score,specificity,-idx)
        if score>0 and key>best_score: best,best_score=candidate,key
    return best
