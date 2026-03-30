# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this project is

A local data pipeline that loads Campus Bites order data from a CSV file into a PostgreSQL database running in Docker. The database is used for analysis — there is no application server or API.

## Commands

**Start the database:**
```bash
docker compose up -d
```

**Load (or reload) data into the database:**
```bash
python load_data.py
```
This truncates and reloads the `orders` table from `data/campus_bites_orders.csv` every run — safe to re-run.

**Connect via psql:**
```bash
docker exec -it campus_bites_db psql -U postgres -d campus_bites
```

**Stop the database (data preserved):**
```bash
docker compose down
```

**Destroy all data:**
```bash
docker compose down -v
```

## Architecture

The pipeline has two steps that must run in order:

1. `docker compose up -d` — starts the Postgres container (`campus_bites_db`) on `localhost:5432`
2. `python load_data.py` — connects via `psycopg2`, creates the `orders` table if missing, truncates it, then bulk-loads `data/campus_bites_orders.csv` using `COPY ... FROM STDIN`

Data is persisted in a Docker named volume (`postgres_data`), so it survives `docker compose down` but is wiped by `docker compose down -v`.

The only Python dependency is `psycopg2-binary` (installed in `.venv`). Activate with `source .venv/bin/activate` before running `load_data.py`.

## Database connection

| Setting  | Value         |
|----------|---------------|
| Host     | localhost     |
| Port     | 5432          |
| Database | campus_bites  |
| User     | postgres      |
| Password | postgres      |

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
