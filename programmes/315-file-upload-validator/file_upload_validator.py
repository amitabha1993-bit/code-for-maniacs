"""File Upload Validator. Check extension, magic bytes, size and filename safety before accepting uploads."""
import os,re
MAGIC={".png":b"\x89PNG\r\n\x1a\n",".jpg":b"\xff\xd8\xff",".jpeg":b"\xff\xd8\xff",
       ".gif":b"GIF8",".pdf":b"%PDF",".zip":b"PK\x03\x04"}
def sanitize_filename(name):
    base=os.path.basename(name or "").strip()
    base=re.sub(r"[^A-Za-z0-9._-]","_",base).strip("._")
    return base or "upload"
def validate_upload(filename,data,allowed=(".png",".jpg",".pdf"),max_bytes=5_000_000):
    errors=[]; ext=os.path.splitext(filename or "")[1].lower()
    if ext not in allowed: errors.append(f"extension {ext or '(none)'} not allowed")
    if len(data)==0: errors.append("empty file")
    if len(data)>max_bytes: errors.append(f"file larger than {max_bytes} bytes")
    magic=MAGIC.get(ext)
    if magic and not data.startswith(magic):
        errors.append("content does not match extension (magic bytes)")
    if b"\x00" in (filename or "").encode(): errors.append("null byte in filename")
    return {"ok":not errors,"errors":errors,"safe_name":sanitize_filename(filename),"extension":ext,"size":len(data)}
