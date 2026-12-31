# Heart datasets (D1–D4) — Ensemble Learning & Intelligent Classification (Group 4)

Part of the group project reproducing and extending:
Mahajan, P., Uddin, S., Hajati, F., Moni, M. A., & Gide, E. (2024). *A comparative evaluation of machine
learning ensemble approaches for disease prediction using multiple datasets.* Health and Technology, 14, 597–613.
https://doi.org/10.1007/s12553-024-00835-w

## Contents

```
data/        D1.csv, D2.csv, D3.csv, D4.csv (heart datasets of the paper, Table 2)
notebooks/   Heart_D1_D4_week11.ipynb   reproduction of the paper (11 ensemble models + MLP), D3 leakage check
             Heart_D1_D4_week12.ipynb   ANN ablation (one-hot, wider search, early stopping), permutation importance
             Heart_D1_D4_week13.ipynb   repeated CV + Wilcoxon, hybrid ANN-stacking, D4 imbalance and time, SHAP
results/     tables (.csv) and figures (.png) written by the notebooks
figures/     report figures fig01–fig10 (numbered as in the report)
requirements.txt
```

| Dataset | Patients | Target | Notes |
|---|---|---|---|
| D1 | 1190 | `target` | 172 cholesterol = 0 treated as missing |
| D2 | 303 | `target` | Cleveland (UCI) |
| D3 | 1025 rows (302 unique) | `target` | D2 duplicated; used without duplicates after the reproduction |
| D4 | 299 | `DEATH_EVENT` | 32 % deaths; `time` = follow-up duration (leaks the outcome) |

## How to run

```bash
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
python -m pip install -r requirements.txt
cd notebooks
python -m jupyter lab                                # then Run All in each notebook, in order
```

On Google Colab: upload the notebook and the four CSV files to the same folder, then uncomment the
`!pip install ...` line in the first cell. The notebooks detect `../data` automatically and otherwise read the
CSV files from the current folder.

Approximate run times on a 2-core machine: week 11 ≈ 10 min, week 12 ≈ 5 min, week 13 ≈ 5 min.

## Reproducibility

- Seed 42 everywhere (`SEED = 42`), stratified 80/20 split identical for all models.
- Preprocessing (median imputation, standardization, one-hot encoding) inside scikit-learn `Pipeline` /
  `ColumnTransformer`, fitted on training data only.
- Tuning: `GridSearchCV`, stratified 5-fold CV, selection on accuracy (as in the paper); grids are written in the
  notebooks.
- Week 13: `RepeatedStratifiedKFold(n_splits=5, n_repeats=3, random_state=42)`, hyperparameters fixed to the
  values selected in weeks 11–12; Wilcoxon signed-rank test (`scipy.stats.wilcoxon`) on paired folds.
- XGBoost / LightGBM use `n_jobs=1` (CatBoost `thread_count=1`) to avoid nested parallelism with `GridSearchCV`.

## Main results

| Result | Value |
|---|---|
| D1 best model (paper / ours) | CatBoost 94 % / 94.5 % |
| D3 accuracy with / without duplicates | 98–100 % / 75–80 % (data leakage) |
| D4 stacking (paper / ours) | 99 % / 83.3 % (not reproducible) |
| ANN mean accuracy, 15 folds (week 11 / improved) | 82.8 % / 85.6 % (Random Forest 85.6 %) |
| Hybrid stacking, ANN as base learner vs classical | +0.86 points, Wilcoxon p = 0.017 |
| D4 recall, RF / + class weighting / + threshold 0.3 | 52.6 % / 68.4 % / 78.9 % |
| D4 accuracy with / without `time` (RF + class weighting) | 83.3 % / 68.3 % |
| Top features on D4 (permutation importance and SHAP) | time, serum creatinine, ejection fraction, age |

## Results files

| File | Content |
|---|---|
| `results_all_metrics.csv`, `comparison_paper.csv`, `comparison_paper.png` | reproduction: all metrics, ours vs paper |
| `D3_no_duplicates.csv` | 5 models on D3 without duplicates |
| `results_ann.csv`, `confusion_matrices.png` | week 11 MLP and stacking + MLP meta-learner; confusion matrices and PR-AUC |
| `w12_mlp_steps.csv`, `w12_mlp_steps.png` | ANN ablation |
| `w12_permutation_importance_D4.csv`, `.png` | permutation importance, Random Forest vs MLP |
| `w13_repeated_cv.csv` | 15-fold accuracy, MLP week 11 / week 12 / Random Forest |
| `w13_hybrid_stacking.csv` | stacking variants A, B, C |
| `w13_imbalance_D4.csv`, `w13_D4_without_time.csv` | D4 strategies and ablation of `time` |
| `w13_shap_summary_D4.png`, `w13_shap_missed_death.png` | SHAP global and local explanations |
