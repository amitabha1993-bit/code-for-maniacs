from sales_report import report
def test_main():
    r=report([{"date":"2026-12-29","item":"Cable","amount":100},{"date":"2026-12-30","item":"Cable","amount":50}])
    assert r["total"]==150 and r["top_item"]=="Cable"
