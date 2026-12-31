"""Stopword removal for English and Bangla with custom keep/extra sets."""
import re
EN=set("a an the and or but if then else of at by for with about into through after over between out against during without before under around among is are was were be been being have has had do does did will would shall should can could may might must i you he she it we they this that these those my your his her its our their me him us them as to in on not no so too very".split())
BN=set("এবং ও আর কিন্তু যদি তাহলে এর এই সেই যে যা আমি তুমি সে আমরা তারা আমার তোমার তার আমাদের তাদের কে কে না নয় হয় হয়েছে ছিল আছে থাকে করে করা থেকে জন্য দিয়ে মধ্যে উপর নিচে আগে পরে এখন তখন খুব অনেক".split())
def remove_stopwords(text,lang="en",extra=None,keep=None):
    stops=set(EN if lang=="en" else BN)
    if extra: stops|=set(extra)
    if keep: stops-=set(keep)
    tokens=re.findall(r"[^\s]+",text)
    return " ".join(t for t in tokens if t.strip(".,!?;:\"'()").lower() not in stops)
def stopword_ratio(text,lang="en"):
    stops=EN if lang=="en" else BN
    tokens=[t.strip(".,!?;:").lower() for t in text.split()]
    if not tokens: return 0.0
    return sum(1 for t in tokens if t in stops)/len(tokens)
if __name__=="__main__": print(remove_stopwords("the cat is on the mat"))
