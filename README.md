# Geospatial Tourism & Economic Impact Analyzer

**Project:** Tourism strategy for the Bow and Red Deer River Corridors, Central Alberta
**Tools:** Python · pandas · GeoPandas · Folium · Scikit-learn · SQL
**Built for:** Integrated Travel — Data Scientist role, June 2026

## What this project does

Analyzes publicly available tourism, demographic, and geospatial data to:
1. Identify under-serviced tourism zones along Alberta's river corridors
2. Estimate the economic impact of hypothetical destination hub development
3. Produce an interactive choropleth map for stakeholder communication

## Setup

```bash
# 1. Clone or unzip the project
cd tourism_analyzer

# 2. Create a virtual environment
python3 -m venv venv
source venv/bin/activate        # Mac/Linux
# venv\Scripts\activate         # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create the folder structure
python setup_project.py

# 5. Download data (see data_sources.md for URLs)

# 6. Launch Jupyter
jupyter notebook
```

## Project structure

```
tourism_analyzer/
├── data/
│   ├── raw/          # Downloaded datasets — never modified
│   ├── processed/    # Cleaned and merged data
│   └── shapefiles/   # Geographic boundary files
├── notebooks/        # One notebook per pipeline stage
├── scripts/          # Standalone Python scripts
├── outputs/
│   ├── maps/         # Folium HTML exports
│   └── reports/      # Final stakeholder report
├── requirements.txt
├── data_sources.md   # Where to download each dataset
└── README.md
```

## Notebooks (build in order)

| Notebook | Layer | What it does |
|---|---|---|
| `01_data_loading.ipynb` | Layer 2 | Load and inspect all raw datasets |
| `02_eda.ipynb` | Layer 3 | Clean, merge, explore distributions |
| `03_geospatial.ipynb` | Layer 4 | Spatial joins, find under-serviced zones |
| `04_modeling.ipynb` | Layer 5 | Regression model for economic impact |
| `05_visualization.ipynb` | Layer 6 | Folium map and stakeholder report |
