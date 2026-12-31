"""XML to dict. Stdlib only."""
import xml.etree.ElementTree as ET
def _elem(e):
    out={}
    for k,v in e.attrib.items(): out["@"+k]=v
    for child in e:
        val=_elem(child)
        if child.tag in out:
            if not isinstance(out[child.tag],list): out[child.tag]=[out[child.tag]]
            out[child.tag].append(val)
        else: out[child.tag]=val
    text=(e.text or "").strip()
    if text:
        if out: out["#text"]=text
        else: return text
    return out
def xml_to_dict(xml_text):
    try: root=ET.fromstring(xml_text)
    except ET.ParseError as exc: raise ValueError(f"invalid XML: {exc}") from exc
    return {root.tag:_elem(root)}
if __name__=="__main__":
    print(xml_to_dict('<root><item id="1">pen</item><item id="2">book</item></root>'))
