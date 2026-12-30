from file_dedupe import *

def test_main():
    import tempfile,os
    with tempfile.TemporaryDirectory() as d:
     a=os.path.join(d,'a');b=os.path.join(d,'b');open(a,'w').write('x');open(b,'w').write('x');assert dedupe([a,b])==[b]
