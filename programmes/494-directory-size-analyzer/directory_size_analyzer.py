"""Directory size analysis from entries or a real filesystem walk."""
import os
def _human(n):
    for unit in ["B","KB","MB","GB","TB"]:
        if n<1024: return f"{n:.1f} {unit}"
        n/=1024
    return f"{n:.1f} PB"
def analyze_entries(entries,top_n=10):
    """entries: [{path, size}]"""
    total=sum(e["size"] for e in entries)
    by_ext={}; by_dir={}
    for e in entries:
        ext=os.path.splitext(e["path"])[1].lower() or "(none)"
        by_ext[ext]=by_ext.get(ext,0)+e["size"]
        folder=os.path.dirname(e["path"]) or "."
        by_dir[folder]=by_dir.get(folder,0)+e["size"]
    largest=sorted(entries,key=lambda e:-e["size"])[:top_n]
    return {"total_bytes":total,"total_human":_human(total),
            "file_count":len(entries),
            "largest":[{"path":e["path"],"size":e["size"],"human":_human(e["size"])}
                       for e in largest],
            "by_extension":dict(sorted(by_ext.items(),key=lambda kv:-kv[1])),
            "by_directory":dict(sorted(by_dir.items(),key=lambda kv:-kv[1]))}
def scan_directory(path,top_n=10):
    entries=[]
    for root,dirs,files in os.walk(path):
        for name in files:
            full=os.path.join(root,name)
            try: entries.append({"path":full,"size":os.path.getsize(full)})
            except OSError: continue
    return analyze_entries(entries,top_n)
if __name__=="__main__":
    print(analyze_entries([{"path":"a/x.jpg","size":2048},{"path":"a/y.jpg","size":1024}]))
