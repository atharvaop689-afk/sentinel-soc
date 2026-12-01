# 🛡️ Sentinel SOC
### Machine Learning-Based Network Intrusion Detection System

Sentinel SOC is a machine learning-based cybersecurity project designed to monitor network traffic, identify unusual activities, and visualise potential security threats through an interactive dashboard.

---

## 🚀 Features

- 📊 Interactive SOC Dashboard
- 🤖 Machine Learning-Based Anomaly Detection
- 🌐 Network Traffic Analysis
- 🚨 Security Alert Monitoring
- 📁 CSV Dataset Upload
- 📈 Interactive Traffic Visualisation
- 📥 Downloadable Analysis Reports
- 🧪 Synthetic Network Traffic Generator

---

## 🧠 Machine Learning

Sentinel SOC uses the **Isolation Forest** algorithm to identify unusual network traffic patterns.

The model analyses network traffic features and identifies records that differ from expected patterns.

Suspicious records are flagged for further investigation.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core Programming |
| Streamlit | Web Dashboard |
| Scikit-learn | Machine Learning |
| Pandas | Data Processing |
| NumPy | Numerical Computing |
| Plotly | Data Visualisation |

---

## 📂 Project Structure

```text
sentinel-soc/
│
├── app.py
├── detector.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── data/
│   └── sample_network_flows.csv
│
├── models/
│   └── .gitkeep
│
└── .streamlit/
    └── config.toml