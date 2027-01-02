# Beyond Ensemble Accuracy

**Intelligent Model Selection, Optimization and Explainable Classification for Disease Prediction on Sixteen Datasets**

Advanced Machine Learning, Project 2: Ensemble Learning and Intelligent Classification
Esprit · December 2026

A reproduction and extension of Mahajan et al. (2024), *A Comparative Evaluation of Machine Learning Ensemble Approaches for Disease Prediction Using Multiple Datasets*, Health and Technology. doi: [10.1007/s12553-024-00835-w](https://doi.org/10.1007/s12553-024-00835-w)

## Team

| Member | Disease | Datasets |
|---|---|---|
| Fatma Klibi | Heart | D1, D2, D3, D4 |
| Asma Trabelsi | Liver | D5, D6, D7 |
| Hanen Ben Naceur | Diabetes B (symptoms and lifestyle) | D8, D10 |
| Yosra Jendoubi | Diabetes A (Pima and retinopathy) | D9, D11 |
| Maissa Youssfi | Kidney | D12, D13, D14 |
| Mohammed Yassine Aouadi | Skin | D15, D16 |

**Supervisor:** Safwen Jbeli

Dataset numbers follow the reference paper. Each member reproduced the reference models on their datasets, then ran their own improvements.

## Project summary

The reference paper compares fifteen bagging, boosting and stacking variants on sixteen public disease datasets and ranks stacking first. It does not include neural networks, does not explain the predictions, and does not publish its splits or tuning grids. We reproduce the benchmark and extend it with:

- artificial neural networks (ANN), tuned with GridSearch and Optuna
- hybrid models (ANN as a base learner or as a meta-learner of a stacking model)
- explainable AI: permutation importance, SHAP and LIME
- an audit of the datasets (duplicates, leakage)
- robustness tests
- reinforcement learning (RL)

## Research questions

| | Question |
|---|---|
| RQ1 | Can the results of the paper be reproduced with a clean protocol? |
| RQ2 | Can a neural network compete with ensembles on small medical datasets? |
| RQ3 | Does an ANN help inside stacking? |
| RQ4 | How do leakage, duplicates and imbalance affect the scores? |
| RQ5 | Do ANN and ensembles rely on the same features? |
| RQ6 | How do models react to noisy or missing values? |
| RQ7 | Can RL find a good model without testing everything? |

## Main findings

- The published advantage of stacking is not confirmed: our stacking scores are below the published ones on 12 datasets.
- Several published scores that look perfect are linked to the data. D3 has 1,025 rows but only 302 unique patients. D7 has columns filled in for only one tumour type.
- The best ANN stays within 3 points of the ensemble comparator on 14 of 16 datasets.
- Adding an ANN as a base learner of a stacking model never lowered the mean score on the ten datasets where this was measured, but the gain is usually below 2 points.
- SHAP and permutation importance point to clinically plausible variables, and also reveal leakage.
- An RL agent that selects algorithms used 5 to 10% of the cost of a full grid search, but it did not significantly beat random search given the same budget.

## Repository structure

> Adapt this section to the real folders of the repository.

```
.
├── README.md
├── requirements.txt
├── report/                  scientific report (PDF)
├── presentation/            final presentation
├── data/                    datasets, one folder per member
├── notebooks/
│   ├── heart/               Fatma Klibi
│   ├── liver/               Asma Trabelsi
│   ├── diabetes_B/          Hanen Ben Naceur
│   ├── diabetes_A/          Yosra Jendoubi
│   ├── kidney/              Maissa Youssfi
│   └── skin/                Mohammed Yassine Aouadi
└── figures/
```

## Reproducing the results

- **Language and libraries:** Python 3.11 with scikit-learn, XGBoost, LightGBM, CatBoost, Optuna, SHAP and LIME. Install with `pip install -r requirements.txt`.
- **Random seed:** 42 for the splits and the models (2027 for the repeated folds of D8 and D10).
- **Pipelines:** imputation, scaling, encoding and the model are in one scikit-learn `Pipeline`, refitted in each fold, so no preprocessing uses test data.
- **Order of execution:** run the notebook of each member from top to bottom. The data file is read from the `data/` folder.

## Data sources

The sixteen datasets come from Kaggle and the UCI Machine Learning Repository. See Table 1 of the report for the name of each dataset.

## Reference

Mahajan, P., Uddin, S., Hajati, F., Moni, M. A., & Gide, E. (2024). A comparative evaluation of machine learning ensemble approaches for disease prediction using multiple datasets. *Health and Technology*.
