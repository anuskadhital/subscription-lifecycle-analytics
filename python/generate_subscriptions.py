import pandas as pd
import numpy as np
from datetime import timedelta


def generate_subscriptions(customers_df):

    subscriptions = []

    subscription_id = 5001

    for index, customer in customers_df.iterrows():

        # -----------------------------
        # Choose subscription plan
        # -----------------------------

        plan_id = np.random.choice(
            [1, 2, 3],
            p=[0.40, 0.40, 0.20]
        )


        # -----------------------------
        # Choose marketing channel
        # -----------------------------

        channel_id = np.random.choice(
            [1, 2, 3, 4, 5, 6],
            p=[0.25, 0.20, 0.15, 0.15, 0.15, 0.10]
        )


        # -----------------------------
        # Determine cancellation chance
        # -----------------------------

        cancel_probability = 0.20


        # Premium customers stay longer
        if plan_id == 3:
            cancel_probability = 0.10


        # Referral customers stay longer
        if channel_id == 4:
            cancel_probability -= 0.05


        # -----------------------------
        # Determine subscription status
        # -----------------------------

        random_value = np.random.random()


        if random_value < cancel_probability:

            status = "Cancelled"

        elif random_value < cancel_probability + 0.10:

            status = "Paused"

        else:

            status = "Active"


        # -----------------------------
        # Create cancel date
        # -----------------------------

        cancel_date = None


        if status == "Cancelled":

            days_after_signup = np.random.randint(30, 500)

            cancel_date = (
                customer["signup_date"]
                + timedelta(days=days_after_signup)
            )


        # -----------------------------
        # Store subscription
        # -----------------------------

        subscriptions.append({

            "subscription_id": subscription_id,

            "customer_id": customer["customer_id"],

            "plan_id": plan_id,

            "channel_id": channel_id,

            "status": status,

            "start_date": customer["signup_date"],

            "cancel_date": cancel_date

        })


        subscription_id += 1


    return pd.DataFrame(subscriptions)