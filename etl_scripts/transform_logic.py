def transform_record(record):

    record["product_name"] = \
        record["product_name"].upper()

    record["total_order_value"] = \
        float(record["item_price"]) * \
        int(record["quantity"])

    return record