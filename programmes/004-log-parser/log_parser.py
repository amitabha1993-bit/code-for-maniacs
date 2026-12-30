"""Log Parser - original, stdlib only."""
def parse_log(lines):
 from collections import Counter
 return dict(Counter(l.split()[0] for l in lines if l.strip()))

if __name__=="__main__":
    print("Log Parser ready")
