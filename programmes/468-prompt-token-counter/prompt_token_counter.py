"""Heuristic token counting and budget trimming for prompts."""
import re
def count_tokens(text):
    # words + punctuation, long words split into ~4-char subwords
    total=0
    for token in re.findall(r"[A-Za-z]+|\d+|[^\sA-Za-z\d]",text):
        if token.isalpha() and len(token)>4:
            total+= (len(token)+3)//4
        else:
            total+=1
    return total
def fits_budget(text,max_tokens,reserved=0):
    return count_tokens(text)+reserved<=max_tokens
def trim_to_budget(text,max_tokens,ellipsis="..."):
    if count_tokens(text)<=max_tokens: return text
    words=text.split(); kept=[]
    for w in words:
        candidate=" ".join(kept+[w])
        if count_tokens(candidate)+count_tokens(ellipsis)>max_tokens: break
        kept.append(w)
    return " ".join(kept)+ellipsis
def budget_report(parts,max_tokens):
    counts={name:count_tokens(text) for name,text in parts.items()}
    total=sum(counts.values())
    return {"parts":counts,"total":total,"max":max_tokens,
            "remaining":max_tokens-total,"fits":total<=max_tokens}
if __name__=="__main__": print(count_tokens("Hello, world! This is a test."))
