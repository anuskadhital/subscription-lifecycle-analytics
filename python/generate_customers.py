import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime

fake = Faker()

np.random.seed(42)
Faker.seed(42)


def generate_customers(num_customers=5000):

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

    customers = []

    for customer_id in range(1001, 1001 + num_customers):

        customers.append({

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

        })

    return pd.DataFrame(customers)