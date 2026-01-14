import pandas as pd
import sqlite3

DB_PATH = "database/sensor_data.db"
REPORT_PATH = "results/quality_report.txt"

# -----------------------------
# Load data from database
# -----------------------------
conn = sqlite3.connect(DB_PATH)
df = pd.read_sql("SELECT * FROM sensor_readings", conn)
conn.close()

report_lines = []

# -----------------------------
# 1. Missing Value Check
# -----------------------------
missing_values = df.isnull().sum()

report_lines.append("=== MISSING VALUE CHECK ===")
for column, count in missing_values.items():
    report_lines.append(f"{column}: {count} missing values")

# -----------------------------
# 2. Valid Range Check
# -----------------------------
invalid_temp = df[
    (df["temperature"] < -10) | (df["temperature"] > 50)
]

report_lines.append("\n=== INVALID TEMPERATURE VALUES ===")
report_lines.append(f"Invalid temperature records: {len(invalid_temp)}")

# -----------------------------
# 3. Duplicate Record Check
# -----------------------------
duplicate_records = df.duplicated(
    subset=["timestamp", "sensor_id"]
)

report_lines.append("\n=== DUPLICATE RECORD CHECK ===")
report_lines.append(
    f"Duplicate timestamp-sensor pairs: {duplicate_records.sum()}"
)

# -----------------------------
# Save report
# -----------------------------
with open(REPORT_PATH, "w") as f:
    f.write("\n".join(report_lines))

print("Data quality report generated successfully.")
print(f"Report saved to: {REPORT_PATH}")
