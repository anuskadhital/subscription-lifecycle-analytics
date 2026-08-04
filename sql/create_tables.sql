PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS subscriptions;
DROP TABLE IF EXISTS marketing_channels;
DROP TABLE IF EXISTS plans;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    age INTEGER,
    gender TEXT,
    state TEXT,
    signup_date TEXT
);

CREATE TABLE plans (
    plan_id INTEGER PRIMARY KEY,
    plan_name TEXT NOT NULL,
    monthly_price REAL NOT NULL
);

CREATE TABLE marketing_channels (
    channel_id INTEGER PRIMARY KEY,
    channel_name TEXT NOT NULL
);

CREATE TABLE subscriptions (
    subscription_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    plan_id INTEGER NOT NULL,
    channel_id INTEGER NOT NULL,
    status TEXT NOT NULL,
    start_date TEXT NOT NULL,
    cancel_date TEXT,

    FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),

    FOREIGN KEY (plan_id)
        REFERENCES plans(plan_id),

    FOREIGN KEY (channel_id)
        REFERENCES marketing_channels(channel_id)
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    subscription_id INTEGER NOT NULL,
    customer_id INTEGER NOT NULL,
    order_date TEXT NOT NULL,
    order_amount REAL,
    quantity INTEGER,
    shipment_status TEXT,
    refill_delay_days INTEGER,

    FOREIGN KEY (subscription_id)
        REFERENCES subscriptions(subscription_id),

    FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id)
);