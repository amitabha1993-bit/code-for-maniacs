"""Quote-aware delimited splitting. Stdlib only."""
import csv, io
def split_line(line,delimiter=","):
    if len(delimiter)!=1: raise ValueError("single-char delimiter")
    if line is None: raise ValueError("line required")
    rows=list(csv.reader(io.StringIO(line),delimiter=delimiter,skipinitialspace=True))
    return [c.strip() for c in rows[0]] if rows else []
if __name__=="__main__":
    print(split_line('pen,"book, large",3'))
