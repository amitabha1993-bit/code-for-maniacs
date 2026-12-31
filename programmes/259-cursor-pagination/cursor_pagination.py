"""Cursor Pagination. Opaque base64 cursors over id-sorted items; stable under inserts before the cursor."""
import base64,json
def encode_cursor(last_id):
    return base64.urlsafe_b64encode(json.dumps({"last_id":last_id}).encode()).decode().rstrip("=")
def decode_cursor(cursor):
    try:
        padded=cursor+"="*(-len(cursor)%4)
        return json.loads(base64.urlsafe_b64decode(padded.encode()))["last_id"]
    except Exception as exc: raise ValueError("invalid cursor") from exc
def paginate(items,limit=20,cursor=None,id_key="id"):
    if limit<1: raise ValueError("limit must be >= 1")
    ordered=sorted(items,key=lambda x:x[id_key])
    if cursor is not None:
        last=decode_cursor(cursor); ordered=[x for x in ordered if x[id_key]>last]
    page=ordered[:limit]; has_more=len(ordered)>limit
    return {"items":page,"next_cursor":encode_cursor(page[-1][id_key]) if has_more and page else None,"has_more":has_more}
