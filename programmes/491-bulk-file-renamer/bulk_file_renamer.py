"""Bulk rename planning with pattern tokens and collision resolution."""
import os, re
from datetime import datetime
def plan_rename(files,pattern="{name}_{n:03d}{ext}",start=1):
    plan=[]; used=set()
    for i,path in enumerate(files):
        directory,filename=os.path.split(path)
        stem,ext=os.path.splitext(filename)
        values={"name":stem,"ext":ext,"n":start+i,
                "date":datetime.now().strftime("%Y%m%d")}
        try:
            new_name=pattern.format(**values)
        except (KeyError,IndexError,ValueError):
            new_name=re.sub(r"\{(\w+)(?::[^}]*)?\}",
                            lambda m:str(values.get(m.group(1),m.group(0))),pattern)
        candidate=os.path.join(directory,new_name) if directory else new_name
        base,ext2=os.path.splitext(candidate); suffix=1
        while candidate in used or (candidate!=path and os.path.exists(candidate)):
            candidate=f"{base}_{suffix}{ext2}"; suffix+=1
        used.add(candidate)
        plan.append({"old":path,"new":candidate,"changed":candidate!=path})
    return plan
def apply_plan(plan,dry_run=True):
    results=[]
    for item in plan:
        if not item["changed"]:
            results.append({**item,"status":"unchanged"}); continue
        if dry_run:
            results.append({**item,"status":"would rename"})
        else:
            os.rename(item["old"],item["new"])
            results.append({**item,"status":"renamed"})
    return results
def slugify_filename(name):
    stem,ext=os.path.splitext(name)
    slug=re.sub(r"[^a-z0-9]+","-",stem.lower()).strip("-")
    return slug+ext.lower()
if __name__=="__main__":
    print(plan_rename(["photo a.jpg","photo b.jpg"],"{name}_{n:02d}{ext}"))
