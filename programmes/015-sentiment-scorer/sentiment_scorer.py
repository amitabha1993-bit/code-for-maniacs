"""Sentiment Scorer - original, stdlib only."""
POS={'good','great','love','happy'};NEG={'bad','hate','sad','poor'}
def sentiment(text):
 w=set(text.lower().split());s=len(w&POS)-len(w&NEG);return 'positive' if s>0 else 'negative' if s<0 else 'neutral'

if __name__=="__main__":
    print("Sentiment Scorer ready")
