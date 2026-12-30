"""Score leads so sales calls the hottest first."""
def score(lead):
    s=0
    s+=30 if lead.get("budget") else 0
    s+=25 if lead.get("replied") else 0
    s+=20 if lead.get("visited_pricing") else 0
    s+=15 if lead.get("phone") else 0
    s+=10 if lead.get("city") else 0
    return s
def rank(leads): return sorted(leads,key=score,reverse=True)
