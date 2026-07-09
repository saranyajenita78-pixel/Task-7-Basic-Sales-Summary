# Task 7 - Basic Sales Summary using SQLite and Python

## Objective
Create a SQLite database, retrieve sales summary using SQL queries, and visualize the results with a bar chart.

## Tools Used
- Python
- SQLite3
- Matplotlib

## Files
- task7.py
- sales_data.db
- sales_chart.png

## SQL Query
```sql
SELECT product,
SUM(quantity) AS total_quantity,
SUM(quantity * price) AS revenue
FROM sales
GROUP BY product;
```

## Output
- Sales summary displayed in the Python Shell.
- Revenue bar chart saved as sales_chart.png.