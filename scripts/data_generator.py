import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# -----------------------------
# Configuration
# -----------------------------
NUM_DAYS = 5 #no of days taken
FREQUENCY_MINUTES = 10 #the time-period in which sensor records a reading

SENSORS = {
    "S1": "Lab",
    "S2": "Office",
    "S3": "ServerRoom"
}
# taken 3 Sensors {S1,S2,S3} IN 3 Locations{lab,office,serverRoom}

START_TIME = datetime.now() - timedelta(days=NUM_DAYS)

# -----------------------------
# Generate timestamps
# -----------------------------
timestamps = []
current_time = START_TIME
end_time = START_TIME + timedelta(days=NUM_DAYS)

while current_time < end_time:
    timestamps.append(current_time)
    current_time += timedelta(minutes=FREQUENCY_MINUTES)

# -----------------------------
# Generate sensor data
# -----------------------------
data = []

for sensor_id, location in SENSORS.items():
    base_temp = np.random.uniform(20, 24)
    base_humidity = np.random.uniform(40, 55)

    for ts in timestamps:
        temperature = np.random.normal(base_temp, 1.5)
        humidity = np.random.normal(base_humidity, 5)

        data.append([
            ts,
            sensor_id,
            round(temperature, 2),
            round(humidity, 2),
            location
        ])

df = pd.DataFrame(
    data,
    columns=["timestamp", "sensor_id", "temperature", "humidity", "location"]
)

# -----------------------------
# Inject Missing Values
# -----------------------------
missing_indices = np.random.choice(df.index, size=50, replace=False)
df.loc[missing_indices, "temperature"] = np.nan

# -----------------------------
# Inject Outliers
# -----------------------------
outlier_indices = np.random.choice(df.index, size=20, replace=False)
df.loc[outlier_indices, "temperature"] = np.random.choice(
    [55, -5], size=len(outlier_indices)
)

# -----------------------------
# Inject Sensor Bias (Drift)
# -----------------------------
bias_mask = df["sensor_id"] == "S3"
df.loc[bias_mask, "temperature"] += np.linspace(0, 3, bias_mask.sum())

# -----------------------------
# Save Data
# -----------------------------
output_path = "data/raw_sensor_data.csv"
df.to_csv(output_path, index=False)

print(df.isnull())
print(df["temperature"].min())
print(df["temperature"].max())

print("Sensor data generated successfully!")
print(f"Total records: {len(df)}")
print(f"Saved to: {output_path}")


print("\nMissing values:")
print(df.isnull().sum())

print("\nTemperature range:")
print(df["temperature"].min(), df["temperature"].max())

print("\nAverage temperature by sensor:")
print(df.groupby("sensor_id")["temperature"].mean())
