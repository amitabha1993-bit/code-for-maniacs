"""Lexicon emotion classifier with intensifier and negation handling."""
import re
EMOTIONS={
 "joy":{"happy","joy","delighted","glad","cheerful","excited","wonderful","laugh","smile","love","great"},
 "anger":{"angry","furious","annoyed","rage","hate","irritated","outrage","mad"},
 "sadness":{"sad","unhappy","cry","tears","lonely","depressed","grief","sorry","miss"},
 "fear":{"afraid","scared","fear","terrified","worried","anxious","nervous","panic"},
 "surprise":{"surprised","shocked","amazed","wow","unexpected","astonished","suddenly"},
 "disgust":{"disgusting","gross","nasty","revolting","yuck","filthy"},
}
def classify_emotion(text):
    tokens=re.findall(r"[a-z]+",text.lower())
    scores={e:0.0 for e in EMOTIONS}
    for i,tok in enumerate(tokens):
        weight=1.0
        if i>0 and tokens[i-1] in {"very","so","extremely","really"}: weight=1.5
        if i>0 and tokens[i-1] in {"not","never"}: weight=-0.5
        for emotion,words in EMOTIONS.items():
            if tok in words: scores[emotion]+=weight
    total=sum(max(v,0) for v in scores.values())
    dominant=max(scores,key=scores.get) if total>0 else "neutral"
    normalised={e:round(max(v,0)/total,4) if total else 0.0 for e,v in scores.items()}
    return {"dominant":dominant,"scores":scores,"distribution":normalised}
if __name__=="__main__": print(classify_emotion("I am so happy and excited today"))
