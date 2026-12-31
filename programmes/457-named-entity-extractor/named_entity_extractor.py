"""Rule-based entity extraction from free text."""
import re
PATTERNS={
 "email":r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
 "url":r"https?://[^\s]+|www\.[^\s]+",
 "money":r"(?:₹|Rs\.?|INR|\$|€|£)\s?[\d,]+(?:\.\d{1,2})?",
 "date":r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b|\b\d{4}-\d{2}-\d{2}\b",
 "phone":r"(?:\+91[\s-]?)?[6-9]\d{9}\b",
 "percentage":r"\b\d+(?:\.\d+)?\s?%",
}
def extract_entities(text):
    entities={}
    masked=text
    for kind,pattern in PATTERNS.items():
        found=re.findall(pattern,masked)
        entities[kind]=found
        masked=re.sub(pattern," ",masked)
    names=re.findall(r"\b(?:[A-Z][a-z]+)(?:\s+[A-Z][a-z]+)+\b",masked)
    lead_verbs={"Mail","Call","Pay","Contact","Send","Dear","Hello","Meet","Ask","Tell"}
    cleaned=[]
    for name in names:
        parts=name.split()
        if parts[0] in lead_verbs and len(parts)>2: parts=parts[1:]
        if len(parts)>=2: cleaned.append(" ".join(parts))
    entities["person_or_org"]=cleaned
    entities["hashtag"]=re.findall(r"#(\w+)",text)
    entities["mention"]=re.findall(r"@(\w+)",text)
    return entities
if __name__=="__main__":
    print(extract_entities("Mail Amitabha Chakraborty at a@b.com, pay ₹1,500 by 31/12/2026 #work"))
