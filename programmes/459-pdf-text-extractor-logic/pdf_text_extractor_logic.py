"""Extract text from PDF content streams: (text) Tj and [(a) -10 (b)] TJ."""
import re, zlib
def _unescape(s):
    out=""; i=0
    while i<len(s):
        if s[i]=="\\" and i+1<len(s):
            nxt=s[i+1]
            mapping={"n":"\n","r":"\r","t":"\t","(":"(",")":")","\\":"\\"}
            if nxt in mapping: out+=mapping[nxt]; i+=2
            elif nxt.isdigit():
                j=i+1; oct_digits=""
                while j<len(s) and j<i+4 and s[j] in "01234567":
                    oct_digits+=s[j]; j+=1
                out+=chr(int(oct_digits,8)); i=j
            else: out+=nxt; i+=2
        else:
            out+=s[i]; i+=1
    return out
def extract_text_from_content_stream(stream):
    if isinstance(stream,bytes): stream=stream.decode("latin-1")
    pieces=[]
    # TJ arrays: [(Hello) -120 (World)] TJ  -> spacing hint becomes space when gap large
    for m in re.finditer(r"\[(.*?)\]\s*TJ",stream,re.DOTALL):
        parts=re.findall(r"\((?:\\.|[^()\\])*\)|-?\d+(?:\.\d+)?",m.group(1))
        line=""
        for part in parts:
            if part.startswith("("): line+=_unescape(part[1:-1])
            elif float(part)<-200: line+=" "
        pieces.append(line)
    stream_no_tj=re.sub(r"\[.*?\]\s*TJ","",stream,flags=re.DOTALL)
    for m in re.finditer(r"\((?:\\.|[^()\\])*\)\s*(?:Tj|'|\")",stream_no_tj):
        token=m.group(0)
        pieces.append(_unescape(token[1:token.rindex(")")]))
    # newline operators between text blocks
    return "\n".join(p for p in pieces if p!="")
def extract_text_from_pdf_bytes(data):
    texts=[]
    for m in re.finditer(rb"stream\r?\n(.*?)endstream",data,re.DOTALL):
        raw=m.group(1).strip(b"\r\n")
        try: raw=zlib.decompress(raw)
        except zlib.error: pass
        t=extract_text_from_content_stream(raw)
        if t: texts.append(t)
    return "\n".join(texts)
if __name__=="__main__":
    print(extract_text_from_content_stream(r"BT (Hello \(World\)) Tj [(Amit) -300 (abha)] TJ ET"))
