import pandas as pd
import numpy as np
from datetime import timedelta


def generate_orders(subscriptions_df):

    orders = []
    order_id = 1

    # Monthly price by plan
    plan_prices = {
        1: 35.00,
        2: 49.00,
        3: 69.00
    }

    shipment_statuses = [
        "Delivered",
        "Delivered",
        "Delivered",
        "Delivered",
        "Shipped",
        "Processing"
    ]

    for _, subscription in subscriptions_df.iterrows():

        start_date = pd.to_datetime(subscription["start_date"])

        if pd.notna(subscription["cancel_date"]):
            end_date = pd.to_datetime(subscription["cancel_date"])
        else:
            end_date = pd.Timestamp("2026-06-30")

        current_date = start_date
        status = subscription["status"]

        while current_date <= end_date:

            # ----------------------------
            # Paused customers sometimes skip a month
            # ----------------------------
            if status == "Paused" and np.random.random() < 0.25:
                current_date += timedelta(days=60)
                continue

            # Small refill delay (0-3 days)
            refill_delay = np.random.randint(0, 4)

            actual_order_date = current_date + timedelta(days=refill_delay)

            orders.append({
                "order_id": order_id,
                "subscription_id": subscription["subscription_id"],
                "customer_id": subscription["customer_id"],
                "order_date": actual_order_date,
                "order_amount": plan_prices[subscription["plan_id"]],
                "quantity": 1,
                "shipment_status": np.random.choice(shipment_statuses),
                "refill_delay_days": refill_delay
            })

            order_id += 1

            # Move to next month
            current_date += timedelta(days=30)

    return pd.DataFrame(orders)