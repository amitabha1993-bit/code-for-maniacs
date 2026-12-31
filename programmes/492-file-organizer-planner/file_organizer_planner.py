"""Plan organising files into folders by type, date or size."""
import os
from datetime import datetime
CATEGORIES={
 "Images":{".jpg",".jpeg",".png",".gif",".webp",".svg"},
 "Documents":{".pdf",".doc",".docx",".txt",".md",".odt"},
 "Spreadsheets":{".csv",".xls",".xlsx"},
 "Audio":{".mp3",".wav",".flac",".ogg"},
 "Video":{".mp4",".mkv",".mov",".avi"},
 "Archives":{".zip",".tar",".gz",".rar",".7z"},
 "Code":{".py",".js",".html",".css",".java",".c",".cpp"},
}
def categorize(filename):
    ext=os.path.splitext(filename)[1].lower()
    for category,exts in CATEGORIES.items():
        if ext in exts: return category
    return "Other"
def plan_organize(files,by="type"):
    """files: list of dicts {path, size, modified(timestamp)} or plain paths."""
    plan=[]
    for f in files:
        if isinstance(f,str): f={"path":f}
        path=f["path"]; name=os.path.basename(path)
        if by=="type": folder=categorize(name)
        elif by=="date":
            ts=f.get("modified",0)
            folder=datetime.fromtimestamp(ts).strftime("%Y/%m") if ts else "Unknown date"
        elif by=="size":
            size=f.get("size",0)
            folder=("Large" if size>100_000_000 else "Medium" if size>1_000_000 else "Small")
        else: raise ValueError("by must be type, date or size")
        plan.append({"old":path,"new":os.path.join(folder,name),"folder":folder})
    return plan
def summarize_plan(plan):
    summary={}
    for item in plan: summary[item["folder"]]=summary.get(item["folder"],0)+1
    return summary
if __name__=="__main__":
    print(summarize_plan(plan_organize(["a.jpg","b.pdf","c.py","d.xyz"])))
