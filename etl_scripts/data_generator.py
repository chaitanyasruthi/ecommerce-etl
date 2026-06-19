from faker import Faker
import pandas as pd
import random

fake = Faker()

records = []

for i in range(100):

    records.append({
        "order_id": f"ORD{i}",
        "customer_id": fake.uuid4(),
        "product_name": fake.word(),
        "item_price": round(random.uniform(10,500),2),
        "quantity": random.randint(1,5),
        "order_date": fake.date_time_this_year()
    })

df = pd.DataFrame(records)

df.to_csv(
    "data/raw_orders/orders_20230101.csv",
    index=False
)

print("File Created")