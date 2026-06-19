from datetime import datetime

def validate_order(record):

    if not record["order_id"]:
        return False,"Missing order_id"

    if float(record["item_price"]) <= 0:
        return False,"Invalid Price"

    if int(record["quantity"]) <= 0:
        return False,"Invalid Quantity"

    return True,None