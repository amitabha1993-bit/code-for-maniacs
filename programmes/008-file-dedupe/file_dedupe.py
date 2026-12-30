"""File Dedupe by Hash - original, stdlib only."""
import hashlib,os
def dedupe(paths):
 seen={};dups=[]
 for p in paths:
  h=hashlib.sha256(open(p,'rb').read()).hexdigest()
  (dups.append(p) if h in seen else seen.update({h:p}))
 return dups

if __name__=="__main__":
    print("File Dedupe by Hash ready")
