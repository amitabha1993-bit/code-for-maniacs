"""User-Agent Parser. Detect browser, OS, device class and bots from a User-Agent string."""
import re
BROWSERS=[("Edg/","Edge"),("OPR/","Opera"),("Chrome/","Chrome"),("Firefox/","Firefox"),("Safari/","Safari")]
def parse_user_agent(ua):
    ua=ua or ""; low=ua.lower()
    is_bot=any(word in low for word in ("bot","crawler","spider","curl/","python-requests","headless"))
    browser="Unknown"; version=None
    for marker,name in BROWSERS:
        if marker in ua:
            browser=name
            found=re.search(re.escape(marker)+r"([\d.]+)",ua)
            version=found.group(1) if found else None
            break
    if "Windows" in ua: os_name="Windows"
    elif "Android" in ua: os_name="Android"
    elif "iPhone" in ua or "iPad" in ua: os_name="iOS"
    elif "Mac OS X" in ua: os_name="macOS"
    elif "Linux" in ua: os_name="Linux"
    else: os_name="Unknown"
    if "iPad" in ua or "Tablet" in ua: device="tablet"
    elif "Mobile" in ua or "iPhone" in ua or "Android" in ua: device="mobile"
    else: device="desktop"
    return {"browser":browser,"version":version,"os":os_name,"device":device,"is_bot":is_bot}
