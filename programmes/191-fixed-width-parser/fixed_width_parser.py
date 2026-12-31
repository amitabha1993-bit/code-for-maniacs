"""Fixed-width parsing. Stdlib only."""
def parse(lines,specs):
    if not specs: raise ValueError("specs required")
    for name,start,end in specs:
        if start<0 or end<=start: raise ValueError(f"bad spec {name}")
    return [{name:line[start:end].strip() for name,start,end in specs}
            for line in lines if line.strip()]
if __name__=="__main__":
    print(parse(["001PEN     003","002BOOK    005"],[("id",0,3),("name",3,11),("qty",11,14)]))
