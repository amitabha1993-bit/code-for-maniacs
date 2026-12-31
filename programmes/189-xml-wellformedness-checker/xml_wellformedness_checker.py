"""Check XML well-formedness. Stdlib only."""
import xml.etree.ElementTree as ET
def check(xml_text):
    if not xml_text or not xml_text.strip():
        return {"valid":False,"error":"empty","root":None,"elements":0}
    try: root=ET.fromstring(xml_text)
    except ET.ParseError as exc:
        return {"valid":False,"error":str(exc),"root":None,"elements":0}
    return {"valid":True,"error":None,"root":root.tag,"elements":sum(1 for _ in root.iter())}
if __name__=="__main__":
    print(check("<root><a/></root>"))
