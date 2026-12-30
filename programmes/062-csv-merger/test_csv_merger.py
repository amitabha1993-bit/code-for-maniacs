from csv_merger import merge
def test_main():
    f,r=merge(["id,name\n1,A\n2,B","id,name\n2,B\n3,C"],dedupe_key="id")
    assert f==["id","name"] and len(r)==3
