"""Readability metrics: Flesch ease, Flesch-Kincaid grade, Gunning Fog."""
import re
def _syllables(word):
    w=re.sub(r"[^a-z]","",word.lower())
    if not w: return 0
    if len(w)<=3: return 1
    w=re.sub(r"(?:[^laeiouy]e|ed|es)$","",w)
    return max(1,len(re.findall(r"[aeiouy]+",w)))
def _stats(text):
    sentences=max(1,len(re.findall(r"[.!?]+",text)))
    words=re.findall(r"[A-Za-z]+",text)
    syllables=sum(_syllables(w) for w in words)
    complex_words=sum(1 for w in words if _syllables(w)>=3)
    return sentences,words,syllables,complex_words
def flesch_reading_ease(text):
    s,words,syl,_=_stats(text)
    return 206.835-1.015*(len(words)/s)-84.6*(syl/max(1,len(words)))
def flesch_kincaid_grade(text):
    s,words,syl,_=_stats(text)
    return 0.39*(len(words)/s)+11.8*(syl/max(1,len(words)))-15.59
def gunning_fog(text):
    s,words,_,complex_words=_stats(text)
    return 0.4*((len(words)/s)+100*(complex_words/max(1,len(words))))
def readability_report(text):
    s,words,syl,_=_stats(text)
    ease=flesch_reading_ease(text)
    level=("very easy" if ease>=80 else "easy" if ease>=60 else
           "standard" if ease>=50 else "difficult" if ease>=30 else "very difficult")
    return {"sentences":s,"words":len(words),"syllables":syl,
            "flesch_ease":round(ease,2),"fk_grade":round(flesch_kincaid_grade(text),2),
            "gunning_fog":round(gunning_fog(text),2),"level":level}
if __name__=="__main__": print(readability_report("The cat sat on the mat. It was warm."))
