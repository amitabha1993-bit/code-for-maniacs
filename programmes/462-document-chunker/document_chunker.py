"""Chunk documents for embeddings/RAG with overlap and metadata."""
import re
def chunk_text(text,chunk_size=500,overlap=50):
    if overlap>=chunk_size: raise ValueError("overlap must be < chunk_size")
    text=text.strip()
    if len(text)<=chunk_size: return [text] if text else []
    chunks=[]; start=0
    while start<len(text):
        end=min(start+chunk_size,len(text))
        if end<len(text):
            # prefer breaking at sentence/space boundary in last 20%
            window=text[start:end]
            cut=max(window.rfind(". "),window.rfind("\n"),window.rfind(" "))
            if cut>chunk_size*0.8: end=start+cut+1
        chunks.append(text[start:end].strip())
        if end>=len(text): break
        start=max(end-overlap,start+1)
    return [c for c in chunks if c]
def chunk_by_sentences(text,max_sentences=5,overlap_sentences=1):
    sentences=[s.strip() for s in re.split(r"(?<=[.!?])\s+",text.strip()) if s.strip()]
    chunks=[]; step=max(1,max_sentences-overlap_sentences)
    for i in range(0,len(sentences),step):
        chunks.append(" ".join(sentences[i:i+max_sentences]))
        if i+max_sentences>=len(sentences): break
    return chunks
def chunk_documents(docs,chunk_size=500,overlap=50):
    out=[]
    for doc_id,doc in enumerate(docs):
        text=doc["text"] if isinstance(doc,dict) else str(doc)
        source=doc.get("source",doc_id) if isinstance(doc,dict) else doc_id
        for i,chunk in enumerate(chunk_text(text,chunk_size,overlap)):
            out.append({"id":f"{source}#{i}","source":source,"chunk_index":i,"text":chunk})
    return out
if __name__=="__main__": print(chunk_text("word "*200,100,20)[:2])
