-- Customer Lifecycle Analytics View
-- Combines subscription status, order activity, and refill behavior
-- to assign each customer to a lifecycle segment.

DROP VIEW IF EXISTS customer_lifecycle;

CREATE VIEW customer_lifecycle AS

WITH refill_history AS (
    SELECT
        customer_id,
        order_date,

        LAG(order_date) OVER (
            PARTITION BY customer_id
            ORDER BY order_date
        ) AS previous_order_date

    FROM orders
),

order_summary AS (
    SELECT
        customer_id,
        COUNT(*) AS total_orders,
        MAX(order_date) AS last_order_date

    FROM orders

    GROUP BY customer_id
),

refill_summary AS (
    SELECT
        customer_id,

        AVG(
            julianday(order_date) -
            julianday(previous_order_date)
        ) AS avg_days_between_refills

    FROM refill_history

    WHERE previous_order_date IS NOT NULL

    GROUP BY customer_id
)

SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    c.state,
    c.signup_date,

    s.status AS subscription_status,

    COALESCE(os.total_orders, 0) AS total_orders,

    ROUND(
        COALESCE(rs.avg_days_between_refills, 0),
        1
    ) AS avg_refill_gap,

    os.last_order_date,

    CASE
        WHEN COALESCE(os.total_orders, 0) <= 2
            THEN 'New / Low Activity'

        WHEN s.status = 'Cancelled'
            THEN 'At Risk'

        WHEN s.status = 'Paused'
            THEN 'Lapsing'

        ELSE 'Consistent'
    END AS lifecycle_segment

FROM customers AS c

LEFT JOIN subscriptions AS s
    ON c.customer_id = s.customer_id

LEFT JOIN order_summary AS os
    ON c.customer_id = os.customer_id

LEFT JOIN refill_summary AS rs
    ON c.customer_id = rs.customer_id;