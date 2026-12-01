
# Sentinel SOC

## Machine Learning Based Network Intrusion Detection System

Sentinel SOC is a web-based Security Operations Centre dashboard designed to analyse network traffic and identify potentially suspicious activity using machine learning.

The project demonstrates how machine learning can support network security monitoring, traffic analysis, anomaly detection, and security alert management.

## Features

- Interactive cybersecurity dashboard
- Machine learning based anomaly detection
- Network traffic exploration
- Security alert monitoring
- CSV dataset upload
- Traffic visualisation and analysis
- Downloadable analysis reports
- Synthetic network traffic generator

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application |
| Scikit-learn | Machine learning |
| Pandas | Data processing |
| NumPy | Numerical computing |
| Plotly | Interactive visualisations |

## Machine Learning

The project uses the Isolation Forest algorithm for anomaly detection.

The model identifies traffic patterns that differ significantly from normal network behaviour and flags them for further investigation.

## Dataset

The project is intended to support network traffic datasets, including UNSW-NB15.

UNSW-NB15 includes network traffic features and labelled records that can be used for training and evaluating intrusion detection models.

**Dataset Source:** [UNSW-NB15 Dataset – UNSW Canberra](https://research.unsw.edu.au/projects/unsw-nb15-dataset)

## Project Structure

```text
sentinel-soc/
│
├── app.py
├── detector.py
├── train_model.py
├── requirements.txt
│
├── data/
│   └── sample_network_flows.csv
│
├── models/
│   └── .gitkeep
│
├── .streamlit/
│   └── config.toml
│
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/atharvaop689-afk/sentinel-soc.git
```

### 2. Move into the project directory

```bash
cd sentinel-soc
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

## Application

**Live Application:** [Sentinel SOC Dashboard](https://sentinel-soc689.streamlit.app/)

## Project Objectives

1. Analyse network traffic data.
2. Identify unusual network behaviour.
3. Apply machine learning for anomaly detection.
4. Visualise network activity.
5. Present suspicious events through a SOC dashboard.

## Future Enhancements

- UNSW-NB15 dataset preprocessing and model integration
- Improved attack classification
- Persistent alert storage
- Real-time network traffic ingestion
- Advanced security analytics
- Model performance evaluation

## Author

**Cybersecurity Project – Sentinel SOC**

Machine Learning | Network Security | Intrusion Detection
