"""Page-range parsing and split planning for PDF tools (pure logic)."""
def parse_page_range(spec,total_pages):
    pages=[]
    for part in str(spec).split(","):
        part=part.strip()
        if not part: continue
        if "-" in part:
            a,b=part.split("-",1)
            start=int(a) if a.strip() else 1
            end=int(b) if b.strip() else total_pages
            if start>end: start,end=end,start
            pages.extend(range(start,end+1))
        else:
            pages.append(int(part))
    seen=[]; 
    for p in pages:
        if p<1 or p>total_pages: raise ValueError(f"page {p} out of range 1-{total_pages}")
        if p not in seen: seen.append(p)
    return seen
def plan_page_split(total_pages,ranges):
    """ranges: list of specs -> list of {name, pages} output plans."""
    plan=[]
    for i,spec in enumerate(ranges,1):
        pages=parse_page_range(spec,total_pages)
        label=f"{pages[0]}-{pages[-1]}" if len(pages)>1 else str(pages[0])
        plan.append({"output":f"part{i}_pages_{label}.pdf","pages":pages})
    return plan
def chunk_pages(total_pages,chunk_size):
    return [list(range(s,min(s+chunk_size,total_pages+1)))
            for s in range(1,total_pages+1,chunk_size)]
if __name__=="__main__": print(plan_page_split(20,["1-5","8","10-"]))
