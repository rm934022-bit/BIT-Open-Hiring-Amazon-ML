# Week 2 • Cleaning T-shirt orders

This practice dataset contains 30 synthetic rows for T-shirt orders in and around Tiruppur. Each order ID represents one order. Prices are in rupees.

Run these commands from this folder with Python and pandas installed, or run the cells in `orders.ipynb` in order.

```sh
python clean_orders.py --inspect
python clean_orders.py
python check_orders.py
```

The script trims spaces and standardises city names and sizes. It keeps T09 with city marked Unknown. Cleaning before removing duplicates catches T10 even though its two rows use different capitalisation.

| File | Rows | Contents |
|---|---:|---|
| orders_raw.csv | 30 | Original sample |
| orders_clean.csv | 24 | Unique valid orders, including the order value |
| orders_review.csv | 4 | T25 has no quantity, T26 has zero units, T27 has an unknown price and T28 has a fractional quantity |

Two duplicate rows were removed. The 24 retained orders total 380 units worth ₹71,520. The totals exclude orders requiring review. The check script tests these sample files and their expected IDs.

AI-assisted practice exercise for BIT Open Hiring Challenges.
