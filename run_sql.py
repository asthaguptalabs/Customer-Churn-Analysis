import sqlite3
import pandas as pd

conn = sqlite3.connect("data/customer_churn.db")

with open("sql/churn.sql", "r") as file:
    queries = file.read().split(";")

for i, query in enumerate(queries, 1):
    if query.strip():
        print(f"\nQUERY {i}")
        result = pd.read_sql_query(query, conn)
        print(result.to_string(index=False))

conn.close()