"""Config Loader - original, stdlib only."""
def load_config(text):
 d={}
 for line in text.splitlines():
  if '=' in line and not line.strip().startswith('#'):
   k,v=line.split('=',1);d[k.strip()]=v.strip()
 return d

if __name__=="__main__":
    print("Config Loader ready")
