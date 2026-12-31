"""Offset Pagination Metadata. Page/per-page slicing with clamping, totals and prev/next link parameters."""
def paginate(items,page=1,per_page=20,max_per_page=100):
    page=max(1,int(page)); per_page=max(1,min(int(per_page),max_per_page))
    total=len(items); total_pages=(total+per_page-1)//per_page if total else 0
    if total_pages and page>total_pages: page=total_pages
    start=(page-1)*per_page
    return {"items":list(items[start:start+per_page]),"page":page,"per_page":per_page,"total":total,
            "total_pages":total_pages,"has_prev":page>1,"has_next":page<total_pages,
            "prev_page":page-1 if page>1 else None,"next_page":page+1 if page<total_pages else None}
def page_range(current,total_pages,window=2):
    if total_pages<1: return []
    lo=max(1,current-window); hi=min(total_pages,current+window)
    return list(range(lo,hi+1))
