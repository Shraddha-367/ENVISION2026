<div align="center">

<img src="docs/assets/envision-banner.svg" alt="ENVISION 2026 — Satellite telemetry intelligence" width="100%"/>

# ENVISION 2026 · Satellite Telemetry Analytics

**An interactive telemetry explorer and research-grade anomaly classification study built for the ENVISION Datathon.**

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Plotly](https://img.shields.io/badge/Visualization-Plotly-3F4F75?logo=plotly&logoColor=white)](https://plotly.com/python/)
[![Machine Learning](https://img.shields.io/badge/Study-XGBoost%20%2B%20CNN-0E7490)](OrbitMonitor/README.md)

[![Open the Telemetry Explorer](https://img.shields.io/badge/Live%20Demo-Open%20the%20Telemetry%20Explorer-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://shraddha-envision2026.streamlit.app/)

[Explore the dashboards](#-two-dashboard-experiences) · [Run locally](#-quick-start) · [Model results](#-model-evaluation) · [Repository map](#-repository-map)

</div>

---

## 🛰 Overview

Spacecraft telemetry consists of multichannel, timestamped sensor readings. The project combines exploratory data analysis, interactive visualizations and machine learning to investigate unusual patterns in recorded telemetry segments.

Two complementary dashboards support different workflows: **PS03 Telemetry Explorer** visualizes supplied labels and signal features, while **ORBIT Monitor** presents the saved model's official hold-out results and supports local inference on uploaded segments.

| Recorded segments | Telemetry readings | Channels | Abnormal segments |
| :---: | :---: | :---: | :---: |
| **2,123** | **303,493** | **9** | **434** |

Counts refer to the bundled dataset; abnormal labels are recorded dataset labels, not newly generated predictions.

**Data source:** [OPSSAT-AD, v2](https://zenodo.org/records/15108715), recorded telemetry from ESA's OPS-SAT CubeSat. Dataset curator: Bogdan Ruszczak; benchmark researchers: Bogdan Ruszczak, Krzysztof Kotowski, David Evans and Jakub Nalepa. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The two bundled CSV files match the archive's published checksums and were relocated without modifying their contents. See the [benchmark paper](https://doi.org/10.1038/s41597-025-05035-3).

## 🎛 Two dashboard experiences

| | **PS03 Telemetry Explorer** | **ORBIT Monitor** |
| --- | --- | --- |
| Purpose | Interactive analysis of recorded labels | Review model predictions and explanations |
| Features | Channel/date/sampling filters, anomaly overview, signal explorer, CSV export | Hold-out review, configurable threshold, segment inspection, feature contributions, local upload |
| Entry point | [streamlit_app.py](streamlit_app.py) | [OrbitMonitor/app.py](OrbitMonitor/app.py) |
| Requirements | Python, Streamlit, Plotly, pandas, NumPy | Trained artifacts plus the separate ML environment |
| Documentation | [Explorer guide](TelemetryExplorer/README.md) | [ORBIT technical guide](OrbitMonitor/README.md) |

### ORBIT monitor preview

<img src="OrbitMonitor/monitor_preview.png" alt="Screenshot of the ORBIT Streamlit review console" width="100%"/>

## ⚙️ Workflow

```mermaid
flowchart LR
 A[Recorded telemetry] --> B[Validate and match segments]
 B --> C[Exploratory analysis]
 B --> D[Feature extraction and model evaluation]
 C --> E[PS03 telemetry explorer]
 D --> F[Saved hold-out results]
 F --> G[ORBIT monitor]
```

## 📈 Model evaluation

The ORBIT experiment compares tabular and neural model configurations using development folds and a separate official hold-out set. The saved top-ranked configuration combines calibrated XGBoost and CNN probabilities.

| Official hold-out metric | Saved result |
| --- | ---: |
| Segments | 529 |
| Accuracy | 99.05% |
| Precision | 98.21% |
| Recall | 97.35% |
| F1 score | 0.9778 |
| Average precision (PR-AUC) | 0.9940 |
| ROC-AUC | 0.9978 |

[Evaluation table](OrbitMonitor/artifacts/holdout_metrics.csv) · [Full methodology and limitations](OrbitMonitor/README.md)

> These results describe the provided split, not a guarantee of performance on new spacecraft, unseen channels or future time periods. The system analyzes complete recorded segments; it does not provide real-time satellite telemetry or an operational alerting service.

## 🚀 Quick start

The main telemetry explorer runs without API keys or trained ML dependencies.

```bash
git clone https://github.com/Shraddha-367/ENVISION2026.git
cd ENVISION2026
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.\.venv\Scripts\Activate.ps1`
- Linux/macOS: `source .venv/bin/activate`

```bash
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Open the local URL shown by Streamlit (normally `http://localhost:8501`). The default data loads automatically. Use the sidebar filters and the two dashboard tabs to explore the records.

### ORBIT monitor

The ML application keeps its reproducible, self-contained research workflow in `OrbitMonitor/`. Follow the [ORBIT launch instructions](OrbitMonitor/README.md) in its own environment. Use only trusted model artifacts and allow sufficient memory for the ML dependencies.

### Public deployment

**[Open the Telemetry Explorer](https://shraddha-envision2026.streamlit.app/)** — publicly hosted on Streamlit Community Cloud. The separate ORBIT ML dashboard remains available for local use.

Current deployment configuration:

- Repository: `Shraddha-367/ENVISION2026`
- Branch: `portfolio-refresh` (keep this branch while the public app uses it)
- Main file: `streamlit_app.py`
- Python: 3.12

No application secrets are required for the bundled demo.

## 📁 Repository map

```text
ENVISION2026/
├── streamlit_app.py               # Main public-demo entry point
├── requirements.txt               # Lightweight dashboard dependencies
├── .streamlit/config.toml         # Dashboard theme
├── TelemetryExplorer/
│   ├── PS03_Telemetry_Dashboard.py # Interactive explorer
│   ├── data/                      # Bundled segment summaries and readings
│   ├── notebooks/                 # EDA and original dashboard notebooks
│   └── README.md
├── OrbitMonitor/                  # Independent ML study and review console
│   ├── app.py
│   ├── orbit.py
│   ├── training.py
│   ├── Orbit.ipynb
│   ├── artifacts/
│   ├── test_monitor.py
│   └── README.md
└── docs/assets/                   # Project presentation assets
```

The original ORBIT data, training notebook, caches and artifacts remain together
so its independent research workflow is not broken by the explorer reorganization.


