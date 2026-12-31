"""Semantic Version Parser. Parse, compare (including prerelease precedence) and bump semver versions."""
import re
PATTERN=re.compile(r"^(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?(?:\+([0-9A-Za-z.-]+))?$")
def parse(version):
    found=PATTERN.match(str(version).strip().lstrip("v"))
    if not found: raise ValueError(f"invalid semver: {version!r}")
    major,minor,patch,prerelease,build=found.groups()
    return {"major":int(major),"minor":int(minor),"patch":int(patch),
            "prerelease":prerelease.split(".") if prerelease else [],"build":build}
def _key(parsed):
    pre=parsed["prerelease"]
    # release > prerelease; numeric identifiers compare numerically and below alphanumeric
    pre_key=(1,) if not pre else (0,tuple((0,int(p),"") if p.isdigit() else (1,0,p) for p in pre))
    return (parsed["major"],parsed["minor"],parsed["patch"],pre_key)
def compare(a,b):
    ka,kb=_key(parse(a)),_key(parse(b))
    return (ka>kb)-(ka<kb)
def bump(version,part):
    parsed=parse(version)
    if part=="major": parsed.update(major=parsed["major"]+1,minor=0,patch=0)
    elif part=="minor": parsed.update(minor=parsed["minor"]+1,patch=0)
    elif part=="patch": parsed.update(patch=parsed["patch"]+1)
    else: raise ValueError("part must be major/minor/patch")
    return f"{parsed['major']}.{parsed['minor']}.{parsed['patch']}"
