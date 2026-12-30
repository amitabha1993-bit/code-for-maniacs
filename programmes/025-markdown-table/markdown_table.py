"""Markdown Table Maker - original, stdlib only."""
def md_table(headers,rows):
 out=['| '+' | '.join(headers)+' |','| '+' | '.join('---' for _ in headers)+' |']
 out+=['| '+' | '.join(map(str,r))+' |' for r in rows];return '\n'.join(out)

if __name__=="__main__":
    print("Markdown Table Maker ready")
