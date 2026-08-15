> # 🚗 Weather Impact on Urban Traffic Analysis
**Note:** This project was fully designed, engineered, and implemented **individually by me** as a comprehensive Big Data & Predictive Analytics solution.

---

## 📌 Project Overview

Urban traffic congestion is heavily influenced by dynamic weather conditions (rain, temperature extremes, visibility, wind)[cite: 5]. This project implements an end-to-end **Predictive Data Lake System** to analyze, process, and simulate the impact of weather conditions on traffic flow and congestion patterns in **London**[cite: 5].

The pipeline handles raw, messy sensor data and transforms it through a **3-Layer Medallion Architecture (Bronze $\rightarrow$ Silver $\rightarrow$ Gold)** using object storage, distributed systems, Monte Carlo risk simulations, and statistical Factor Analysis[cite: 5].

---

## 🏗️ System Architecture & Workflow

The pipeline follows a modern Data Lake architecture built with Docker containers[cite: 5]:

[ Raw Synthetic Data ]
│
▼
🟤 MinIO Bronze Bucket  ──► Raw CSV Datasets (Weather & Traffic)
│
▼ (Data Cleaning & Validation via Python)
⚪ MinIO Silver Bucket  ──► Structured Parquet Files
│
├──► 🐘 HDFS Storage (Distributed File System Storage Layer)
│
▼ (Monte Carlo Simulation & Factor Analysis)
🟡 MinIO Gold Bucket    ──► Risk Distributions, Factor Loadings & Final Insights


---

## 🛠️ Key Implementation Steps

1. **Infrastructure & Data Ingestion (Bronze Layer):**
   * Configured **MinIO** object storage inside Docker containers[cite: 5].
   * Created `bronze`, `silver`, and `gold` data buckets[cite: 5].
   * Ingested messy raw weather and traffic sensor datasets into the Bronze layer[cite: 5].

2. **Data Processing & Cleaning (Bronze $\rightarrow$ Silver):**
   * Cleaned synthetic records (handled missing values, extreme outliers, invalid dates, and negative speeds)[cite: 5].
   * Converted raw CSV files into optimized, columnar **Parquet** formats stored in the Silver layer[cite: 5].
   * Synchronized clean datasets with **HDFS (Hadoop Distributed File System)** for distributed storage[cite: 5].

3. **Predictive Analytics & Statistical Modeling (Gold Layer):**
   * **Monte Carlo Simulation:** Ran thousands of simulation iterations under severe weather scenarios (heavy rain, strong winds, low visibility) to predict the probability of traffic jams and accident risks[cite: 5].
   * **Factor Analysis:** Identified key latent drivers (e.g., *Weather Severity Factor*, *Traffic Flow Stress Factor*) influencing urban traffic behavior[cite: 5].

---

## 💻 Tech Stack

* **Infrastructure & Storage:** Docker, MinIO (Object Storage), HDFS (Distributed Storage)[cite: 5]
* **Programming & Processing:** Python, Pandas, NumPy[cite: 5]
* **Analytics & Methods:** Monte Carlo Simulation, Factor Analysis (Scikit-Learn / Statsmodels)[cite: 5]
* **Data Formats:** CSV (Raw), Parquet (Cleaned)[cite: 5]

---

## 📈 Key Outputs & Deliverables

* **Data Quality Report:** Summary of handled missing values, corrected formats, and removed duplicates[cite: 5].
* **HDFS & MinIO Bucket Architecture:** Fully structured multi-layer cloud storage setup[cite: 5].
* **Simulation Results:** Congestion probability distributions under extreme weather scenarios[cite: 5].
* **Factor Analysis Report:** Identified top weather variables impacting traffic flow[cite: 5].

---

## 👤 Author

* **yassin mahmoud** Built entirely from scratch by me, covering infrastructure setup, data processing pipelines, and analytical modeling.
