import pandas as pd

from generate_customers import generate_customers
from generate_subscriptions import generate_subscriptions

customers_df = generate_customers()

subscriptions_df = generate_subscriptions(customers_df)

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