"""Multipart Form Parser. Parse multipart/form-data bodies into fields and files without a framework."""
import re
def parse_multipart(body,content_type):
    found=re.search(r"boundary=([^;]+)",content_type or "")
    if not found: raise ValueError("missing multipart boundary")
    boundary=found.group(1).strip().strip('"').encode()
    fields={}; files={}
    for chunk in body.split(b"--"+boundary):
        chunk=chunk.strip(b"\r\n")
        if not chunk or chunk==b"--": continue
        if chunk.endswith(b"--"): chunk=chunk[:-2].strip(b"\r\n")
        if b"\r\n\r\n" not in chunk: continue
        raw_headers,data=chunk.split(b"\r\n\r\n",1)
        headers={}
        for line in raw_headers.split(b"\r\n"):
            if b":" in line:
                key,value=line.split(b":",1); headers[key.strip().lower().decode()]=value.strip().decode()
        disposition=headers.get("content-disposition","")
        name_match=re.search(r'name="([^"]+)"',disposition)
        if not name_match: continue
        name=name_match.group(1)
        file_match=re.search(r'filename="([^"]*)"',disposition)
        if file_match and file_match.group(1):
            files[name]={"filename":file_match.group(1),
                         "content_type":headers.get("content-type","application/octet-stream"),
                         "data":data.rstrip(b"\r\n")}
        else:
            fields[name]=data.decode(errors="replace").rstrip("\r\n")
    return fields,files
