"""XML Entity (XXE) Guard. Detect DOCTYPE entities, external references and entity-expansion bombs in XML."""
import re
def inspect_xml(text):
    findings=[]
    if re.search(r"<!DOCTYPE",text,re.I): findings.append("doctype present")
    entities=re.findall(r"<!ENTITY\s+(\S+)\s+([^>]*)>",text,re.I)
    for name,rest in entities:
        if re.search(r"\b(SYSTEM|PUBLIC)\b",rest,re.I):
            findings.append(f"external entity: {name}")
    if len(entities)>10: findings.append(f"many entities ({len(entities)}): expansion risk")
    refs=re.findall(r"&([A-Za-z_][\w.-]*);",text)
    defined={name for name,_ in entities}
    builtin={"amp","lt","gt","quot","apos"}
    for ref in sorted(set(refs)-defined-builtin):
        findings.append(f"undefined entity reference: {ref}")
    if re.search(r"<!ENTITY\s+%\s",text,re.I): findings.append("parameter entity present")
    return {"safe":not findings,"findings":findings,"entity_count":len(entities)}
