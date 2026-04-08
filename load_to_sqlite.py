import pandas as pd
import sqlite3
import os

# Paths
csv_path = '../data/raw/logistics_shipments.csv'
db_path  = '../data/logistics.db'

# Load CSV
df = pd.read_csv(csv_path)
print(f"✅ CSV loaded: {len(df):,} rows")

# Create SQLite database
conn = sqlite3.connect(db_path)
df.to_sql('shipments', conn, if_exists='replace', index=False)
conn.close()

print(f"✅ Database created!")
print(f"   Location: {os.path.abspath(db_path)}")
print(f"   Table: shipments")
print(f"   Rows: {len(df):,}")