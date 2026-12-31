"""Lexicon sentiment with negation flipping and intensifier scaling."""
import re
LEXICON={"good":2,"great":3,"excellent":4,"amazing":4,"love":3,"happy":3,"best":3,
"nice":2,"fast":1,"easy":2,"helpful":2,"beautiful":3,"win":2,"success":3,
"bad":-2,"terrible":-4,"awful":-4,"hate":-3,"sad":-3,"worst":-4,"poor":-2,
"slow":-1,"hard":-1,"broken":-3,"fail":-3,"angry":-3,"boring":-2,"ugly":-2,"wrong":-2}
NEGATORS={"not","no","never","n't","cannot","without"}
INTENSIFIERS={"very":1.5,"extremely":2.0,"really":1.4,"so":1.3,"slightly":0.5,"somewhat":0.7,"barely":0.4}
EMOJI={":)":2,":-)":2,":(": -2,":-(":-2,"<3":3}
def analyze_sentiment(text):
    tokens=re.findall(r"[a-z]+(?:n't)?|[:;]-?[()]",text.lower())
    score=0.0; hits=[]
    for i,tok in enumerate(tokens):
        if tok in EMOJI:
            score+=EMOJI[tok]; hits.append((tok,EMOJI[tok])); continue
        if tok not in LEXICON: continue
        val=float(LEXICON[tok])
        window=tokens[max(0,i-3):i]
        for w in window:
            if w in INTENSIFIERS: val*=INTENSIFIERS[w]
        if any(w in NEGATORS or w.endswith("n't") for w in window):
            val=-val*0.9
        score+=val; hits.append((tok,round(val,2)))
    # shouting caps boost
    caps=sum(1 for w in text.split() if len(w)>3 and w.isupper())
    if caps and score: score*=1+0.1*min(caps,3)
    compound=score/(abs(score)+4) if score else 0.0
    label="positive" if compound>0.05 else "negative" if compound<-0.05 else "neutral"
    return {"score":round(score,2),"compound":round(compound,4),"label":label,"hits":hits}
if __name__=="__main__": print(analyze_sentiment("not very good, actually terrible :("))
