"""Assemble retrieved chunks into a cited, budget-limited context block."""
def _normalise(text): return " ".join(text.lower().split())
def build_context(chunks,max_chars=4000):
    """chunks: list of dicts {text, source, score} or plain strings."""
    seen=set(); blocks=[]; used=0; citations=[]
    ordered=sorted(chunks,key=lambda c:-c.get("score",0) if isinstance(c,dict) else 0)
    for chunk in ordered:
        text=chunk["text"] if isinstance(chunk,dict) else str(chunk)
        source=chunk.get("source","unknown") if isinstance(chunk,dict) else "unknown"
        key=_normalise(text)[:200]
        if key in seen: continue
        seen.add(key)
        label=f"[{len(blocks)+1}] ({source})"
        block=f"{label} {text.strip()}"
        if used+len(block)>max_chars:
            remaining=max_chars-used-len(label)-2
            if remaining<50: break
            block=f"{label} {text.strip()[:remaining]}..."
        blocks.append(block); citations.append({"n":len(blocks),"source":source})
        used+=len(block)+2
        if used>=max_chars: break
    return {"context":"\n\n".join(blocks),"citations":citations,"chars":used}
def build_rag_prompt(question,chunks,max_chars=4000):
    ctx=build_context(chunks,max_chars)
    prompt=("Answer using only the context below. Cite sources like [1]. "
            "If the answer is not in the context, say so.\n\n"
            f"Context:\n{ctx['context']}\n\nQuestion: {question}\nAnswer:")
    return {"prompt":prompt,"citations":ctx["citations"]}
if __name__=="__main__":
    print(build_rag_prompt("What is X?",[{"text":"X is 42.","source":"doc1","score":0.9}])["prompt"])
