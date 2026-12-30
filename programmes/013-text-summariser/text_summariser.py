"""Text Summariser - original, stdlib only."""
def summarise(text, n=2):
 s=[x.strip() for x in text.split('.') if x.strip()];return '. '.join(s[:n])+'.' if s else ''

if __name__=="__main__":
    print("Text Summariser ready")
