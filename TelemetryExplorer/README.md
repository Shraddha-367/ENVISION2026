# Telemetry Explorer

Interactive Streamlit analysis of the public, recorded PS03 telemetry dataset.
This dashboard displays the dataset's existing labels, not inferred predictions
from ORBIT. It is not a live satellite feed.

## Launch
From the repository root:

```bash
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Use the sidebar to select channels, segment start dates, and sampling intervals.
Open **Anomaly overview** to compare recorded segments and **Signal explorer**
to inspect a recorded signal and the available statistical features. To use a
different dataset, upload the matched readings and segment summaries together.

## Contents

- `PS03_Telemetry_Dashboard.py` — Streamlit application.
- `data/segments.csv` — timestamped telemetry readings.
- `data/dataset.csv` — segment-level features and labels.
- `notebooks/Final_EDA_PS03.ipynb` — exploratory analysis.
- `notebooks/PS03_Telemetry_Dashboard.ipynb` — original notebook-based dashboard workflow.

The original notebook can use uploaded CSVs in Colab. For local EDA, the notebook
also resolves the bundled data directory.
