"""HTML Sanitizer (Allowlist). Strip disallowed tags/attributes/protocols while keeping safe markup."""
import html
from html.parser import HTMLParser
ALLOWED_TAGS={"p","b","i","strong","em","a","ul","ol","li","br","code","blockquote"}
ALLOWED_ATTRS={"a":{"href","title"}}
class _Sanitizer(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.out=[]; self.skip=0
    def handle_starttag(self,tag,attrs):
        if tag in ("script","style"): self.skip+=1; return
        if tag not in ALLOWED_TAGS: return
        clean=[]
        for name,value in attrs:
            if name not in ALLOWED_ATTRS.get(tag,set()): continue
            if name=="href" and (value or "").strip().lower().startswith(("javascript:","data:")): continue
            clean.append(f' {name}="{html.escape(value or "",quote=True)}"')
        self.out.append(f"<{tag}{''.join(clean)}>")
    def handle_endtag(self,tag):
        if tag in ("script","style") and self.skip: self.skip-=1; return
        if tag in ALLOWED_TAGS and tag!="br": self.out.append(f"</{tag}>")
    def handle_data(self,data):
        if not self.skip: self.out.append(html.escape(data))
def sanitize(markup):
    parser=_Sanitizer(); parser.feed(markup or ""); parser.close()
    return "".join(parser.out)
