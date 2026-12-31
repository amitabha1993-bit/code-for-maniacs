"""TSV to CSV conversion. Stdlib only."""
import csv, io
def tsv_to_csv(text):
    if text is None: raise ValueError("text required")
    rows=list(csv.reader(io.StringIO(text),delimiter="\t"))
    out=io.StringIO(); csv.writer(out,lineterminator="\n").writerows(rows)
    return out.getvalue()
def convert_delimiter(text,src,dst):
    if len(src)!=1 or len(dst)!=1: raise ValueError("single-char delimiters")
    rows=list(csv.reader(io.StringIO(text),delimiter=src))
    out=io.StringIO(); csv.writer(out,delimiter=dst,lineterminator="\n").writerows(rows)
    return out.getvalue()
if __name__=="__main__":
    print(tsv_to_csv("a\tb\n1\t2"))
