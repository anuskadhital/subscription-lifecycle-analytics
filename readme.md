# End-to-End Customer Subscription Analytics

## Project Overview

This project simulates a subscription-based business and builds an end-to-end analytics pipeline to generate, store, analyze, and visualize customer subscription data.

Synthetic datasets were generated using Python, transformed into a normalized SQLite database, analyzed with SQL, and visualized in Power BI. The project demonstrates ETL processing, relational data modeling, business analytics, and dashboard development.

---

## Business Problem

Subscription businesses rely on recurring revenue and customer retention. Understanding customer behavior, refill activity, subscription status, and purchasing patterns can help identify customers who may be at risk of churn.

This project analyzes customer subscription data to answer business questions such as:

- Which subscription plans generate the most revenue?
- Which marketing channels acquire the most customers?
- Which customers have the highest lifetime spending?
- Which plans have the highest churn rates?
- How are customers distributed across lifecycle segments?
- How do refill delays differ across plans and customer groups?

---

## Technologies Used

- Python
- pandas
- NumPy
- Faker
- SQLite
- SQL
- Power BI

---

## Dataset

The synthetic dataset contains five related tables.

### Customers

- Customer ID
- First Name
- Last Name
- Age
- Gender
- State
- Signup Date

### Plans

- Plan ID
- Plan Name
- Monthly Price

### Marketing Channels

- Channel ID
- Channel Name

### Subscriptions

- Subscription ID
- Customer ID
- Plan ID
- Channel ID
- Status
- Start Date
- Cancel Date

### Orders

- Order ID
- Subscription ID
- Customer ID
- Order Date
- Order Amount
- Quantity
- Shipment Status
- Refill Delay Days

### Dataset Size

- Customers: 5,000
- Plans: 3
- Marketing Channels: 6
- Subscriptions: 5,000
- Orders: 82,016

---

## Database Schema

The project uses a normalized SQLite database with five related tables.

```mermaid
erDiagram

    CUSTOMERS ||--|| SUBSCRIPTIONS : has
    PLANS ||--o{ SUBSCRIPTIONS : selected_by
    MARKETING_CHANNELS ||--o{ SUBSCRIPTIONS : acquired_through
    SUBSCRIPTIONS ||--o{ ORDERS : generates

    CUSTOMERS {
        int customer_id PK
        string first_name
        string last_name
        int age
        string gender
        string state
        date signup_date
    }

    PLANS {
        int plan_id PK
        string plan_name
        decimal monthly_price
    }

    MARKETING_CHANNELS {
        int channel_id PK
        string channel_name
    }

    SUBSCRIPTIONS {
        int subscription_id PK
        int customer_id FK
        int plan_id FK
        int channel_id FK
        string status
        date start_date
        date cancel_date
    }

    ORDERS {
        int order_id PK
        int subscription_id FK
        int customer_id FK
        date order_date
        decimal order_amount
        int quantity
        string shipment_status
        int refill_delay_days
    }