"""Detect CSV dialect. Stdlib only."""
import csv, io
def sniff(text, delimiters=",;\t|"):
    if not text or not text.strip(): raise ValueError("empty text")
    sample="\n".join(text.strip().splitlines()[:20])
    try:
        d=csv.Sniffer().sniff(sample, delimiters=delimiters)
        delim, quote = d.delimiter, d.quotechar
    except csv.Error:
        counts={c: sample.count(c) for c in delimiters}
        delim=max(counts, key=counts.get); quote='"'
        if counts[delim]==0: delim=","
    try: has_header=csv.Sniffer().has_header(sample)
    except csv.Error: has_header=False
    rows=list(csv.reader(io.StringIO(sample), delimiter=delim))
    return {"delimiter":delim,"quotechar":quote,"has_header":bool(has_header),"columns":len(rows[0]) if rows else 0}
if __name__=="__main__":
    print(sniff("id;name;qty\n1;pen;3\n2;book;5"))
