import pandas as pd

from generate_customers import generate_customers
from generate_subscriptions import generate_subscriptions
from generate_orders import generate_orders

customers_df = generate_customers()

subscriptions_df = generate_subscriptions(customers_df)
orders_df = generate_orders(subscriptions_df)
orders_df.to_csv(
    "../data/orders.csv",
    index=False
)
customers_df.to_csv(
    "../data/customers.csv",
    index=False
)

subscriptions_df.to_csv(
    "../data/subscriptions.csv",
    index=False
)

print("customers.csv created!")
print("subscriptions.csv created!")

print("\nCustomers")
print(customers_df.head())

print("\nSubscriptions")
print(subscriptions_df.head())

print("\nOrders")
print(orders_df.head())
