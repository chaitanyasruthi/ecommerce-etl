from etl_scripts.data_validation import validate_order

def test_validation():

    record = {
        "order_id":"ORD1",
        "item_price":100,
        "quantity":2
    }

    valid,msg = validate_order(record)

    assert valid == True