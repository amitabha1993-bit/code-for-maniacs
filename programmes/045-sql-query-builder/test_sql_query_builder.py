from sql_query_builder import Query
def test_main():
    sql,p=Query("items").filter("qty",">",5).filter("name","LIKE","%cable%").limit(10).build()
    assert sql=="SELECT * FROM items WHERE qty > ? AND name LIKE ? LIMIT 10" and p==(5,"%cable%")
