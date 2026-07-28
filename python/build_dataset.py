import pandas as pd

from generate_customers import generate_customers

# -------------------------
# Customers
# -------------------------

customers_df = generate_customers()

customers_df.to_csv(
    "../data/customers.csv",
    index=False
)

print("customers.csv created!")
print(customers_df.head())