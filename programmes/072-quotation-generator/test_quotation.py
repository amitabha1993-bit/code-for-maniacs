from quotation import quote
def test_main():
    r=quote([{"qty":10,"rate":100}]); assert r["material"]==1000 and r["total"]==1357.0
