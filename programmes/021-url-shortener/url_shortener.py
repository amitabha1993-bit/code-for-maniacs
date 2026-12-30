"""URL Shortener - original, stdlib only."""
class Shortener:
 def __init__(self): self.d={};self.n=0
 def shorten(self,url):
  self.n+=1;k=f's{self.n}';self.d[k]=url;return k
 def expand(self,k): return self.d.get(k)

if __name__=="__main__":
    print("URL Shortener ready")
