"""Tiny API router - the idea behind FastAPI, stdlib only."""
import re
class Router:
    def __init__(self): self.routes=[]
    def add(self,method,pattern,handler):
        regex=re.sub(r"\{(\w+)\}",r"(?P<\1>[^/]+)",pattern)
        self.routes.append((method.upper(),re.compile("^"+regex+"$"),handler))
    def handle(self,method,path):
        for m,rx,h in self.routes:
            if m==method.upper():
                match=rx.match(path)
                if match: return 200,h(**match.groupdict())
        return 404,{"error":"not found"}
