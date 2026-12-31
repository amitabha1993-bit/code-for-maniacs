"""Archive planning by file age and size with retention rules."""
import time
def plan_archive(files,older_than_days=90,now=None,min_size=0,keep_extensions=None):
    now=now if now is not None else time.time()
    cutoff=now-older_than_days*86400
    keep_extensions={e.lower() for e in (keep_extensions or [])}
    plan=[]
    for f in files:
        path=f["path"]; modified=f.get("modified",now); size=f.get("size",0)
        ext="."+path.rsplit(".",1)[-1].lower() if "." in path else ""
        if ext in keep_extensions:
            action,reason="keep","protected extension"
        elif modified<cutoff and size>=min_size:
            action,reason="archive",f"older than {older_than_days} days"
        elif modified<cutoff:
            action,reason="keep","old but below size threshold"
        else:
            action,reason="keep","recent"
        plan.append({"path":path,"action":action,"reason":reason,
                     "age_days":round((now-modified)/86400,1),"size":size})
    return plan
def retention_report(plan):
    report={"archive_count":0,"keep_count":0,"archive_bytes":0}
    for item in plan:
        if item["action"]=="archive":
            report["archive_count"]+=1; report["archive_bytes"]+=item["size"]
        else: report["keep_count"]+=1
    report["archive_mb"]=round(report["archive_bytes"]/1_000_000,3)
    return report
if __name__=="__main__":
    now=1_800_000_000
    print(plan_archive([{"path":"old.log","modified":now-200*86400,"size":5000}],now=now))
