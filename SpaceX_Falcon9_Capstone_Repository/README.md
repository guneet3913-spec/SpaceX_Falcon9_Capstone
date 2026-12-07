# IBM Applied Data Science Capstone: SpaceX Falcon 9 Landing Prediction

An end-to-end data science capstone exploring historical SpaceX Falcon 9 first-stage landing outcomes. The project covers data acquisition, data preparation, exploratory data analysis (EDA), SQL analysis, geospatial visualization with Folium, Plotly/Dash dashboarding, and supervised machine-learning classification.

## Repository contents

| File | Description |
|---|---|
| `SpaceX_Capstone_Full_Workflow.ipynb` | Reproducible Jupyter notebook for the analysis workflow |
| `SpaceX_Dash_App.py` | Interactive Plotly Dash dashboard source |
| `SpaceX_Capstone_Presentation_Deck.pdf` | 18-slide capstone presentation |
| `SpaceX_Capstone_Presentation_Deck.pptx` | Editable PowerPoint presentation |
| `SpaceX_Data_Science_Capstone_Final_Report.pdf` | Report reflecting the previously reviewed run's results |
| `SpaceX_Data_Science_Capstone_Full_Report.pdf` | Extended methodology/report draft |
| `MARK_RUBRIC_AUDIT.md` | Checklist against the visible Mark assessment criteria |
| `README_FIRST.md` | Notes on remaining submission checks |

## Dataset

The notebook retrieves the IBM Skills Network teaching dataset `dataset_part_2.csv` from the course data host. A public mirror is configured as a fallback in the notebook. Check the course's current instructions and data-use terms before redistributing any dataset file. The dataset is not bundled here.

## Methods

1. Load and inspect the launch dataset.
2. Assess missing values and prepare model predictors.
3. Explore landing outcomes by launch site, payload, orbit, and year.
4. Use SQLite for SQL queries and grouped summaries.
5. Create interactive launch-site and launch-outcome maps with Folium.
6. Visualize results with Plotly and a Dash dashboard.
7. Tune Logistic Regression, SVM, Decision Tree, and K-Nearest Neighbours classifiers using cross-validation; evaluate on a held-out test set.

## Previously reviewed results

The previously reviewed notebook run used 90 launch records (60 successful, 30 unsuccessful) and an 80/20 stratified split. In that run, K-Nearest Neighbours achieved 90.29% mean cross-validation accuracy and 83.33% test accuracy. These values are reported as historical run results, not as a guarantee that a fresh execution will reproduce them under every environment or data version.

**Reproducibility note:** The notebook file currently included in this repository package has code cells without saved execution outputs. Run it from top to bottom and save the executed notebook before presenting it as execution evidence. Reconcile the report and presentation with the outputs from that final run.

## Setup

Python 3.10+ is recommended.

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter notebook SpaceX_Capstone_Full_Workflow.ipynb
```

macOS/Linux:

```bash
source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook SpaceX_Capstone_Full_Workflow.ipynb
```

## Run the dashboard

```bash
python SpaceX_Dash_App.py
```

Open the local URL printed by Dash in your browser. The dashboard loads the teaching dataset from its configured online source.

## Before academic submission

- Replace any GitHub URL placeholder in the presentation with the actual repository URL.
- Run and save the notebook with outputs.
- Add genuine screenshots of the interactive Folium maps, including the required proximity analysis, and the running Dash dashboard.
- Check that every required EDA and SQL result in the rubric is visible in the final PDF.
- Confirm all metrics match the final executed notebook.

## Disclaimer

This repository is an educational analysis of historical launch data. It is not an operational launch-safety or mission-planning system.
