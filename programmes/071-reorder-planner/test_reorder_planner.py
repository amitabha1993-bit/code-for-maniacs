from reorder_planner import plan
def test_main():
    r=plan([{"name":"MCB","stock":10,"monthly_sale":300},{"name":"Tape","stock":500,"monthly_sale":30}])
    assert len(r)==1 and r[0]["item"]=="MCB"
