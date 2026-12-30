from jsonl_etl import transform,dumps,loads
def test_main():
    rows=transform([{"a":1,"b":2}],rename={"a":"id"},drop=("b",))
    assert rows==[{"id":1}] and loads(dumps(rows))==rows
