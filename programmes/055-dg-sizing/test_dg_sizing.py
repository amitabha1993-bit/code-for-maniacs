from dg_sizing import dg_size
def test_main():
    assert dg_size(64)["standard_kva"]==100
