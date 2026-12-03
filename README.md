# ISM2411 Lab 15 — Aggregate & Chart — Capstone Warm-up

**Name:** Declan Heuman  
**Run:** `python3 aggregate.py`

This lab uses the cleaned sales dataset from Lab 14 to practice aggregation with pandas and data visualization with Matplotlib and Seaborn.

## Business questions
1. Which region generated the most revenue?
2. Which month had the highest revenue, and how did it compare with the monthly average?
3. What does the distribution of order revenue look like?
4. Which products contribute the most revenue?

## Project structure
- `aggregate.py` — analysis, calculations, chart creation, and written reflections
- `data/clean_sales.csv` — cleaned Lab 14 sales dataset
- `charts/` — four generated PNG charts

## Run the project
Install the required packages if needed:

```bash
python3 -m pip install pandas matplotlib seaborn
```

Then run:

```bash
python3 aggregate.py
```

## Main findings
- South generated the most revenue: $625,298.36.
- May was the highest-revenue month, 11.5% above the monthly average.
- Order revenue is strongly right-skewed; the median is $189.50 and the mean is $384.87.
- Laptops generated the most revenue by product: $393,295.63.

The script also compares total revenue, order count, and average order value by region. Self-assessment responses are included as comments at the end of `aggregate.py`.
