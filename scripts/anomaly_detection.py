import pandas as pd
import sqlite3
import numpy as np

DB_PATH = "database/sensor_data.db"
REPORT_PATH = "results/anomaly_report.txt"

# -----------------------------
# Load data
# -----------------------------
conn = sqlite3.connect(DB_PATH)
df = pd.read_sql("SELECT * FROM sensor_readings", conn)
conn.close()

# Remove rows with missing temperature
df_clean = df.dropna(subset=["temperature"])

anomalies = []

# -----------------------------
# Z-score anomaly detection per sensor
# -----------------------------
for sensor_id, group in df_clean.groupby("sensor_id"):
    mean_temp = group["temperature"].mean()
    std_temp = group["temperature"].std()

    if std_temp == 0:
        continue

    z_scores = (group["temperature"] - mean_temp) / std_temp

    sensor_anomalies = group[np.abs(z_scores) > 3]
    anomalies.append(sensor_anomalies)

# Combine anomalies
anomaly_df = pd.concat(anomalies) if anomalies else pd.DataFrame()

# -----------------------------
# Save report
# -----------------------------
with open(REPORT_PATH, "w") as f:
    f.write("=== ANOMALY DETECTION REPORT ===\n")
    f.write(f"Total anomalous readings: {len(anomaly_df)}\n\n")

    if not anomaly_df.empty:
        f.write(anomaly_df[
            ["timestamp", "sensor_id", "temperature", "location"]
        ].to_string(index=False))

print("Anomaly detection completed.")
print(f"Report saved to: {REPORT_PATH}")
