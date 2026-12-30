from data_quality import check
def test_main():
    r=check([{"id":1,"qty":5},{"id":"","qty":999}],["id"],{"qty":(0,100)})
    assert not r["clean"] and len(r["issues"])==2
    assert check([{"id":1}],["id"])["clean"]
