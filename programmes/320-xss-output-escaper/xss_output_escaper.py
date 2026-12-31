"""XSS Output Escaper. Context-aware escaping for HTML text, attributes, JS strings and URLs."""
import html,json
from urllib.parse import quote
def escape_html(text): return html.escape(str(text),quote=False)
def escape_attr(text): return html.escape(str(text),quote=True)
def escape_js_string(text):
    # JSON string literal is a safe JS string; also neutralise </script>
    return json.dumps(str(text)).replace("</","<\\/")
def escape_url_component(text): return quote(str(text),safe="")
def safe_href(url):
    cleaned=str(url).strip()
    low=cleaned.lower()
    if low.startswith(("javascript:","data:","vbscript:")): return "#"
    return escape_attr(cleaned)
