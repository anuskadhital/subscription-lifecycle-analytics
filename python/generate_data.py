import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime

# ----------------------------------------
# Setup
# ----------------------------------------

fake = Faker()

np.random.seed(42)
Faker.seed(42)

NUM_CUSTOMERS = 500

# ----------------------------------------
# Generate Customers
# ----------------------------------------

customers = []

states = [
    "Texas",
    "California",
    "Florida",
    "New York",
    "Illinois",
    "Arizona",
    "Colorado",
    "Georgia",
    "Washington",
    "North Carolina"
]

genders = [
    "Male",
    "Female",
    "Other"
]

for customer_id in range(1001, 1001 + NUM_CUSTOMERS):

    customer = {
        "customer_id": customer_id,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "age": np.random.randint(18, 71),
        "gender": np.random.choice(
            genders,
            p=[0.49, 0.49, 0.02]
        ),
        "state": np.random.choice(states),
        "signup_date": fake.date_between(
            start_date=datetime(2024, 1, 1),
            end_date=datetime(2025, 12, 31)
        )
    }

    customers.append(customer)

customers_df = pd.DataFrame(customers)

# ----------------------------------------
# Subscription Plans
# ----------------------------------------

plans_df = pd.DataFrame({
    "plan_id": [1, 2, 3],
    "plan_name": [
        "Basic",
        "Standard",
        "Premium"
    ],
    "monthly_price": [
        29,
        49,
        79
    ]
})

# ----------------------------------------
# Marketing Channels
# ----------------------------------------

channels_df = pd.DataFrame({
    "channel_id": [1, 2, 3, 4, 5, 6],
    "channel_name": [
        "Google Ads",
        "Instagram",
        "Facebook",
        "Referral",
        "Organic Search",
        "Email Campaign"
    ]
})

# ----------------------------------------
# Save CSV Files
# ----------------------------------------

customers_df.to_csv(
    "data/customers.csv",
    index=False
)

plans_df.to_csv(
    "data/plans.csv",
    index=False
)

channels_df.to_csv(
    "data/marketing_channels.csv",
    index=False
)

# ----------------------------------------
# Preview
# ----------------------------------------

print("customers.csv created successfully!")
print("plans.csv created successfully!")
print("marketing_channels.csv created successfully!\n")

print(customers_df.head())