"""Dockerfile Linter. Flag common Dockerfile smells: latest tags, root user, cache-hostile copies."""
import re
def lint_dockerfile(text):
    findings=[]; lines=text.splitlines(); has_user=False; stages=0
    for number,raw in enumerate(lines,1):
        line=raw.strip()
        if not line or line.startswith("#"): continue
        instruction=line.split(None,1)[0].upper()
        if instruction=="FROM":
            stages+=1
            image=line.split()[1] if len(line.split())>1 else ""
            if ":" not in image and "@" not in image:
                findings.append({"line":number,"rule":"unpinned-base","message":f"pin a version for {image}"})
            elif image.endswith(":latest"):
                findings.append({"line":number,"rule":"latest-tag","message":"avoid :latest"})
        elif instruction=="USER":
            has_user=True
            if line.split()[1] in ("root","0"):
                findings.append({"line":number,"rule":"root-user","message":"run as non-root"})
        elif instruction in ("COPY","ADD") and re.search(r"^(COPY|ADD)\s+\.\s",line):
            findings.append({"line":number,"rule":"copy-all","message":"copy dependency files first for layer cache"})
        elif instruction=="RUN" and "apt-get install" in line and "rm -rf /var/lib/apt/lists" not in line:
            findings.append({"line":number,"rule":"apt-cache","message":"clean apt lists in same layer"})
        elif instruction=="CMD" and not line.split(None,1)[1].strip().startswith("["):
            findings.append({"line":number,"rule":"shell-cmd","message":"prefer exec-form CMD"})
    if not has_user:
        findings.append({"line":len(lines),"rule":"no-user","message":"add a non-root USER"})
    return findings
