# Campus Bites Pipeline

Local PostgreSQL database for analyzing Campus Bites order data.

## Requirements

- [Docker](https://www.docker.com/products/docker-desktop) installed and running

## Setup

```bash
docker compose up -d
```

This will:
1. Pull the PostgreSQL 16 image (first run only)
2. Start the database on port `5432`
3. Create the `campus_bites` database
4. Create the `orders` table and load all rows from `data/campus_bites_orders.csv`

## Connect

**psql (terminal):**
```bash
docker exec -it campus_bites_db psql -U postgres -d campus_bites
```

**Any SQL client** (TablePlus, DBeaver, etc.):
| Setting  | Value       |
|----------|-------------|
| Host     | localhost   |
| Port     | 5432        |
| Database | campus_bites |
| User     | postgres    |
| Password | postgres    |

## Stop / Restart

```bash
# Stop (data is preserved)
docker compose down

# Start again
docker compose up -d

# Stop and delete all data
docker compose down -v
```

## Schema

**Table: `orders`**

| Column             | Type           |
|--------------------|----------------|
| order_id           | INTEGER (PK)   |
| order_date         | DATE           |
| order_time         | TIME           |
| customer_segment   | TEXT           |
| order_value        | NUMERIC(8,2)   |
| cuisine_type       | TEXT           |
| delivery_time_mins | INTEGER        |
| promo_code_used    | BOOLEAN        |
| is_reorder         | BOOLEAN        |
