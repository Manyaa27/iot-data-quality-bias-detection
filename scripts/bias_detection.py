import pandas as pd
import sqlite3

DB_PATH = "database/sensor_data.db"
REPORT_PATH = "results/bias_report.txt"
BASELINE_RATIO = 0.2   # first 20% of data as baseline
BIAS_THRESHOLD = 1.0   # °C threshold for bias flag

# -----------------------------
# Load data
# -----------------------------
conn = sqlite3.connect(DB_PATH)
df = pd.read_sql("SELECT * FROM sensor_readings", conn)
conn.close()

df["timestamp"] = pd.to_datetime(df["timestamp"])
df = df.dropna(subset=["temperature"])

# -----------------------------
# Bias detection using historical baseline
# -----------------------------
report_rows = []

for sensor_id, sensor_df in df.groupby("sensor_id"):
    sensor_df = sensor_df.sort_values("timestamp")

    baseline_size = int(len(sensor_df) * BASELINE_RATIO)
    baseline_df = sensor_df.iloc[:baseline_size]

    baseline_mean = baseline_df["temperature"].mean()
    overall_mean = sensor_df["temperature"].mean()

    bias = overall_mean - baseline_mean
    biased = abs(bias) > BIAS_THRESHOLD

    report_rows.append({
        "sensor_id": sensor_id,
        "baseline_mean": round(baseline_mean, 2),
        "overall_mean": round(overall_mean, 2),
        "bias_from_baseline": round(bias, 2),
        "bias_flag": "YES" if biased else "NO"
    })

report_df = pd.DataFrame(report_rows)

# -----------------------------
# Save report
# -----------------------------
with open(REPORT_PATH, "w") as f:
    f.write("=== SENSOR BIAS REPORT (HISTORICAL BASELINE) ===\n\n")
    f.write(f"Baseline window: First {int(BASELINE_RATIO * 100)}% of data\n")
    f.write(f"Bias threshold: ±{BIAS_THRESHOLD} °C\n\n")
    f.write(report_df.to_string(index=False))

print("Bias detection completed using historical baselines.")
print(f"Report saved to: {REPORT_PATH}")
