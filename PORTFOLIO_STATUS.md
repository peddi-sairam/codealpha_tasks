# Portfolio Status

Last updated: 14 December 2026

## Unified repository
- Repository: https://github.com/peddi-sairam/codealpha_tasks
- Public, with all three tasks organized as ordinary tracked folders (not submodules).

## Task status
- Task 1 — EDA: Notebook, README, requirements, report, KPI/output CSVs and dataset retrieval instructions included.
- Task 2 — Data Visualization: Notebook, README and requirements included; charts are visible in notebook outputs; original large CSV is not duplicated.
- Task 3 — Sentiment Analysis: Python source scripts, README, requirements, project status, metrics/reports, SVG charts, Power BI summary tables, DAX, dashboard guide and preview included.
- Standalone Project 3 repository: https://github.com/peddi-sairam/CodeAlpha_Sentiment_Analysis

## Deliberate exclusions / remaining verification
- Raw Flipkart dataset and other source datasets are not redistributed because their licensing/redistribution terms have not been confirmed.
- Large generated row-level CSV exports are omitted from Git; regenerate them locally from the project scripts/workflow.
- Project 3 model training script saves `models/final_sentiment_pipeline.joblib` locally after evaluation. The trained binary is not committed in this unified portfolio; run `python src/evaluate_model.py` to generate it before `python src/predict.py`.
- Power BI supporting summaries, DAX, guide and preview are included; a finished `.pbix` is not.
- Final local execution and internship form/rubric verification remain before submission.
