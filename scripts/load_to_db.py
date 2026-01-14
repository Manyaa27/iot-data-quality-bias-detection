import sqlite3
import pandas as pd

# Paths
DB_PATH = "database/sensor_data.db"
CSV_PATH = "data/raw_sensor_data.csv"
SCHEMA_PATH = "database/schema.sql"

# Connect to SQLite database
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Create table
with open(SCHEMA_PATH, "r") as f:
    cursor.executescript(f.read())

# Load CSV
df = pd.read_csv(CSV_PATH)

# Insert data into table
df.to_sql(
    "sensor_readings",
    conn,
    if_exists="append",
    index=False
)

conn.commit()
conn.close()

print("Data successfully loaded into SQLite database.")
