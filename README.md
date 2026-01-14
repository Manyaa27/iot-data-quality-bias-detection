# Smart Sensor Data Monitoring & Bias Detection System

##  Project Overview

This project simulates a **real-world IoT sensor data pipeline** with a strong focus on **data quality, anomaly detection, and bias detection** before data is used for analytics or AI systems.

The core idea behind this project is:

> **AI systems are only as trustworthy as the data they are trained on.**

Rather than jumping directly to modeling, this project demonstrates how to **detect, diagnose, and govern data issues** that commonly occur in sensor-based systems.

---

##  Objectives

* Simulate realistic IoT sensor data over multiple days
* Introduce real-world data problems intentionally:

  * Missing values
  * Outliers
  * Sensor drift (bias)
* Store data in a structured database
* Perform:

  * Data quality checks
  * Statistical anomaly detection
  * Bias detection with governance-aware design
* Generate audit-friendly reports

---

##  System Architecture

```
Data Generator → SQLite Database → Quality Checks → Anomaly Detection → Bias Detection → Reports
```

Each stage is modular and independently testable.

---

##  Repository Structure

```
iot-data-quality-bias-detection/
├── data/
│   └── raw_sensor_data.csv
├── scripts/
│   ├── data_generator.py
│   ├── load_to_db.py
│   ├── data_quality_checks.py
│   ├── anomaly_detection.py
│   └── bias_detection.py
├── database/
│   ├── schema.sql
│   └── sensor_data.db
├── results/
│   ├── quality_report.txt
│   ├── anomaly_report.txt
│   └── bias_report.txt
├── README.md
└── requirements.txt
```

---

##  Data Simulation

### Sensors

* 3 temperature sensors (S1, S2, S3)
* Fixed locations (Lab, Office, Server Room)
* Readings every 10 minutes over 5 days

### Injected Data Issues

| Issue          | Description                                |
| -------------- | ------------------------------------------ |
| Missing Values | Simulates network drops or sensor downtime |
| Outliers       | Extreme readings due to faulty hardware    |
| Sensor Drift   | Gradual temperature increase in sensor S3  |

This makes the dataset **realistic and suitable for governance analysis**.

---

##  Data Quality Checks (Day 3)

The following checks are performed:

* Missing value detection
* Invalid temperature range checks
* Duplicate timestamp detection

Output:

* `results/quality_report.txt`

These checks ensure **data integrity before downstream use**.

---

##  Anomaly Detection (Day 4)

Anomalies are detected using **Z-score based statistical methods**:

* Flags unusually high or low temperature readings
* Detects short-term abnormal behavior

Output:

* `results/anomaly_report.txt`

This prevents corrupted data from silently entering AI pipelines.

---

##  Bias Detection & Governance (Day 5)

### Initial Problem

A naive bias detection approach using the **global mean** caused stable sensors to appear biased when one sensor drifted.

### Final Solution

Bias detection was redesigned using **historical per-sensor baselines**:

* The first 20% of each sensor’s data is treated as a stable baseline
* Each sensor is compared only to its own baseline
* Prevents cross-sensor contamination

This correctly identifies **true sensor drift (S3)** while keeping stable sensors neutral.

Output:

* `results/bias_report.txt`

---

##  Key Engineering Lessons

* Global references can become contaminated
* Bias is different from anomalies
* Temporal context is essential for fairness
* Data governance must happen **before** AI modeling

These lessons are documented and explained clearly for audit and interview discussions.

---

##  How to Run the Project

### 1️ Install Dependencies

```bash
pip install -r requirements.txt
```

### 2️ Generate Sensor Data

```bash
python scripts/data_generator.py
```

### 3️ Load Data into Database

```bash
python scripts/load_to_db.py
```

### 4️ Run Data Quality Checks

```bash
python scripts/data_quality_checks.py
```

### 5️ Run Anomaly Detection

```bash
python scripts/anomaly_detection.py
```

### 6️ Run Bias Detection

```bash
python scripts/bias_detection.py
```

All reports will be generated in the `results/` folder.

---

##  Limitations & Future Work

* Bias detection is univariate (temperature only)
* Assumes early data is stable
* No visualization layer yet

Planned improvements:

* Multivariate bias detection
* Trend-based regression drift detection
* Visualization dashboards
* ML-based anomaly detection

---

##  Why This Project Matters

This project demonstrates:

* End-to-end data engineering
* Realistic IoT data challenges
* Responsible AI & data governance thinking
* Clear documentation and explainability

It is designed as an **portfolio project**, not a tutorial.

---

##  Author

**Manya**
Final-year CSE (IoT) student | Data & AI Systems Enthusiast

---

 If you find this project insightful, feel free to star the repository.
