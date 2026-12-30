"""Word Frequency - original, stdlib only."""
from collections import Counter
import re
def word_freq(text):
 return dict(Counter(re.findall(r'[a-z]+',text.lower())))

if __name__=="__main__":
    print("Word Frequency ready")
