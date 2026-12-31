"""Generate a linked table of contents from Markdown headings."""
import re
def slugify_heading(text):
    slug=text.strip().lower()
    slug=re.sub(r"[^\w\s-]","",slug)
    slug=re.sub(r"[\s_]+","-",slug)
    return slug.strip("-")
def extract_headings(markdown):
    headings=[]; in_code=False
    for line in markdown.splitlines():
        if line.strip().startswith("```"):
            in_code=not in_code; continue
        if in_code: continue
        m=re.match(r"^(#{1,6})\s+(.+?)\s*#*$",line)
        if m:
            headings.append({"level":len(m.group(1)),"text":m.group(2).strip()})
    # GitHub-style duplicate anchor suffixes
    seen={}
    for h in headings:
        base=slugify_heading(h["text"])
        count=seen.get(base,0); seen[base]=count+1
        h["anchor"]=base if count==0 else f"{base}-{count}"
    return headings
def generate_toc(markdown,max_depth=3,min_level=1):
    lines=[]
    for h in extract_headings(markdown):
        if min_level<=h["level"]<=max_depth:
            indent="  "*(h["level"]-min_level)
            lines.append(f"{indent}- [{h['text']}](#{h['anchor']})")
    return "\n".join(lines)
if __name__=="__main__":
    print(generate_toc("# Title\n## Getting Started\n## Getting Started\n### Details!"))
