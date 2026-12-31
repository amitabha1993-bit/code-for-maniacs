"""Changelog Parser. Parse Keep-a-Changelog style markdown into versions and change sections."""
import re
def parse_changelog(text):
    releases=[]; current=None; section=None
    for line in text.splitlines():
        version_match=re.match(r"^##\s+\[?([^\]\s]+)\]?(?:\s+-\s+(\S+))?",line)
        section_match=re.match(r"^###\s+(.+)",line)
        item_match=re.match(r"^[-*]\s+(.+)",line)
        if version_match:
            current={"version":version_match.group(1),"date":version_match.group(2),"sections":{}}
            releases.append(current); section=None
        elif section_match and current is not None:
            section=section_match.group(1).strip()
            current["sections"].setdefault(section,[])
        elif item_match and current is not None and section:
            current["sections"][section].append(item_match.group(1).strip())
    return releases
def latest_release(text):
    releases=[r for r in parse_changelog(text) if r["version"].lower()!="unreleased"]
    return releases[0] if releases else None
def changes_for(text,version):
    for release in parse_changelog(text):
        if release["version"]==version: return release["sections"]
    return {}
