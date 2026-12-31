"""Extract XML records. Stdlib only."""
import xml.etree.ElementTree as ET
def extract_records(xml_text,tag):
    try: root=ET.fromstring(xml_text)
    except ET.ParseError as exc: raise ValueError(f"invalid XML: {exc}") from exc
    rows=[]
    for e in root.iter(tag):
        row=dict(e.attrib)
        for child in e: row[child.tag]=(child.text or "").strip()
        rows.append(row)
    return rows
if __name__=="__main__":
    print(extract_records("<data><row id='1'><name>pen</name><qty>3</qty></row></data>","row"))
