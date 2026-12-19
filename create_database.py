import pandas as pd
import sqlite3

df = pd.read_csv("data/processed/customer_churn_clean.csv")

conn = sqlite3.connect("data/customer_churn.db")

df.to_sql("customers", conn, if_exists="replace", index=False)

conn.close()

print("Database created successfully!")
print("Total Records:", len(df))