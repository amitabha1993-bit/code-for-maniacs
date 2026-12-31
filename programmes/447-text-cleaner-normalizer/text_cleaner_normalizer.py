"""Configurable text cleaning: unicode, contractions, urls, punctuation."""
import re, unicodedata
CONTRACTIONS={"can't":"cannot","won't":"will not","don't":"do not","doesn't":"does not",
"isn't":"is not","aren't":"are not","i'm":"i am","it's":"it is","we're":"we are",
"they're":"they are","i've":"i have","you'll":"you will","didn't":"did not","couldn't":"could not"}
def normalize_unicode(text):
    text=unicodedata.normalize("NFKD",text)
    text=text.replace("\u201c",'"').replace("\u201d",'"').replace("\u2019","'")
    text=text.replace("\u2013","-").replace("\u2014","-").replace("\u00a0"," ")
    return "".join(c for c in text if not unicodedata.combining(c))
def expand_contractions(text):
    def repl(m): return CONTRACTIONS.get(m.group(0).lower(),m.group(0))
    return re.sub(r"[A-Za-z]+'[A-Za-z]+",repl,text)
def clean_text(text,lowercase=True,remove_urls=True,remove_emails=True,
               expand=True,remove_punct=False,remove_digits=False):
    text=normalize_unicode(text)
    if expand: text=expand_contractions(text)
    if remove_urls: text=re.sub(r"https?://\S+|www\.\S+"," ",text)
    if remove_emails: text=re.sub(r"\S+@\S+\.\S+"," ",text)
    if remove_digits: text=re.sub(r"\d+"," ",text)
    if remove_punct: text=re.sub(r"[^\w\s]"," ",text)
    if lowercase: text=text.lower()
    return re.sub(r"\s+"," ",text).strip()
if __name__=="__main__": print(clean_text("I can't visit https://x.com — Café!"))
