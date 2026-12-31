"""API Response Envelope Builder. Consistent success/error JSON envelopes with request ids and pagination meta."""
def success(data,request_id=None,meta=None):
    body={"ok":True,"data":data}
    if meta: body["meta"]=dict(meta)
    if request_id: body["request_id"]=request_id
    return body
def error(code,message,details=None,request_id=None):
    body={"ok":False,"error":{"code":code,"message":message}}
    if details: body["error"]["details"]=details
    if request_id: body["request_id"]=request_id
    return body
def paginated(items,page,per_page,total,request_id=None):
    if page<1 or per_page<1: raise ValueError("page/per_page must be >= 1")
    pages=(total+per_page-1)//per_page if total else 0
    return success(list(items),request_id,{"page":page,"per_page":per_page,"total":total,"total_pages":pages,"has_next":page<pages})
def is_success(body): return isinstance(body,dict) and body.get("ok") is True
