# IBM Applied Data Science Capstone — SpaceX Falcon 9

This folder consolidates the existing SpaceX capstone deliverables:

- `SpaceX_Capstone_Presentation_Deck.pdf` — 18-slide presentation PDF.
- `SpaceX_Capstone_Presentation_Deck.pptx` — editable PowerPoint source.
- `SpaceX_Capstone_Full_Workflow.ipynb` — reproducible analysis notebook.
- `SpaceX_Dash_App.py` — Plotly Dash dashboard source.
- `SpaceX_Data_Science_Capstone_Final_Report.pdf` — report based on the previously reviewed executed results.
- `SpaceX_Data_Science_Capstone_Full_Report.pdf` — longer report draft/methodology reference.

## Important before submitting

The current 18-slide PDF is a strong starting point, but it is **not yet verified as a complete 15/15 submission** against the Mark rubric.

1. Replace the GitHub URL placeholder on the final slide with your real public repository URL. Do not invent a URL.
2. Add genuine screenshots of the interactive Folium maps (including launch-site markers, launch records, and proximity analysis) and the running Dash application.
3. Confirm that the PDF includes the required SQL result evidence for launch sites, payloads, success rates, rankings, and time analysis. The current deck summarizes site counts and payload totals but does not visibly document every requested ranking/time-analysis result.
4. Verify the EDA slides contain the actual scatter plots, bar charts, and yearly trends at readable resolution.
5. The notebook included here has code cells but no saved execution outputs (0 executed code cells). Run it top-to-bottom in Jupyter/Colab and preserve the outputs before treating it as execution evidence.
6. Confirm learner name/date and that every chart/metric matches the final executed notebook.

## Reproducibility

Open the notebook in Jupyter or Google Colab and run all cells from top to bottom. The Dash app can be run locally after installing its dependencies:

```bash
pip install pandas plotly dash
python SpaceX_Dash_App.py
```

Capture screenshots from the actual running app and actual Folium maps; do not use illustrative mockups as evidence.
