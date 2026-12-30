from transformer_sizing import size
def test_main():
    assert size(68)["standard_kva"]==100
