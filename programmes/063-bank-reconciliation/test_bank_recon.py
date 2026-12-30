from bank_recon import reconcile
def test_main():
    r=reconcile([{"amount":100,"ref":"a"},{"amount":50,"ref":"x"}],[{"amount":100,"ref":"a"}])
    assert len(r["matched"])==1 and len(r["unmatched_bank"])==1
