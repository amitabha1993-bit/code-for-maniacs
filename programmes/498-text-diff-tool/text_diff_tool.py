"""Text diffs: unified, word-level operations and change statistics."""
import difflib
def unified_diff(a,b,fromfile="original",tofile="modified"):
    return "\n".join(difflib.unified_diff(
        a.splitlines(),b.splitlines(),fromfile=fromfile,tofile=tofile,lineterm=""))
def word_diff(a,b):
    aw,bw=a.split(),b.split()
    matcher=difflib.SequenceMatcher(None,aw,bw)
    ops=[]
    for tag,i1,i2,j1,j2 in matcher.get_opcodes():
        ops.append({"op":tag,"original":" ".join(aw[i1:i2]),
                    "modified":" ".join(bw[j1:j2])})
    return ops
def similarity_ratio(a,b):
    return round(difflib.SequenceMatcher(None,a,b).ratio(),4)
def diff_stats(a,b):
    ops=word_diff(a,b)
    added=sum(len(o["modified"].split()) for o in ops if o["op"] in ("insert","replace"))
    removed=sum(len(o["original"].split()) for o in ops if o["op"] in ("delete","replace"))
    unchanged=sum(len(o["original"].split()) for o in ops if o["op"]=="equal")
    return {"added_words":added,"removed_words":removed,
            "unchanged_words":unchanged,"similarity":similarity_ratio(a,b)}
if __name__=="__main__":
    print(unified_diff("hello world\nbye","hello brave world\nbye"))
    print(diff_stats("the cat sat","the dog sat"))
