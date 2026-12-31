"""Parse PDF header version, Info dictionary and page count from raw bytes."""
import re
def pdf_version(data):
    m=re.search(rb"%PDF-(\d+\.\d+)",data)
    return m.group(1).decode() if m else None
def _decode_pdf_string(raw):
    raw=raw.strip()
    if raw.startswith(b"<") and raw.endswith(b">"):
        hexs=re.sub(rb"\s",b"",raw[1:-1])
        if len(hexs)%2: hexs+=b"0"
        b=bytes.fromhex(hexs.decode())
        if b.startswith(b"\xfe\xff"): return b[2:].decode("utf-16-be","replace")
        return b.decode("latin-1","replace")
    s=raw[1:-1].decode("latin-1","replace") if raw.startswith(b"(") else raw.decode("latin-1","replace")
    return s.replace("\\(","(").replace("\\)",")").replace("\\\\","\\")
def parse_pdf_info(data):
    info={}
    # find the Info dictionary (contains /Title or /Author etc.)
    for m in re.finditer(rb"<<(.*?)>>",data,re.DOTALL):
        body=m.group(1)
        if b"/Title" in body or b"/Author" in body or b"/Producer" in body:
            for key in [b"Title",b"Author",b"Creator",b"Producer",b"Subject",b"Keywords",b"CreationDate",b"ModDate"]:
                km=re.search(rb"/"+key+rb"\s*(\((?:\\.|[^()\\])*\)|<[^>]*>)",body)
                if km: info[key.decode()]=_decode_pdf_string(km.group(1))
            if info: break
    info["version"]=pdf_version(data)
    info["pages"]=count_pages(data)
    info["encrypted"]=b"/Encrypt" in data
    return info
def count_pages(data):
    # /Type /Page but not /Pages
    return len(re.findall(rb"/Type\s*/Page(?![a-zA-Z])",data))
if __name__=="__main__":
    pdf=b"%PDF-1.7 << /Title (My Doc) /Author (Amitabha) >> /Type /Page /Type /Page"
    print(parse_pdf_info(pdf))
