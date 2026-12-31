# Projet 2 : Ensemble Learning & Intelligent Classification

Article de référence : Mahajan et al. (2024), https://doi.org/10.1007/s12553-024-00835-w

| Notebook | Dataset | Individus (sans doublons) |
|---|---|---|
| `Notebook_D5_..._FINAL.ipynb` | BUPA Liver Disorders | 341 |
| `Notebook_D6_..._FINAL.ipynb` | Indian Liver Patient Dataset (ILPD) | 570 |
| `Notebook_D7_..._FINAL.ipynb` | COVID-19 Effect on Liver Cancer | 450 |

## Lancer

1. `pip install -r requirements.txt`
2. Ouvrir un notebook **depuis ce dossier** (il lit `data/`), puis « Run All ».

Les sorties (tableaux, figures, synthèses) vont dans `results_D5/`, `results_D6/` et `results_D7/`.

## Plan commun des notebooks

| Sections | Contenu |
|---|---|
| 0 à 3 | configuration, données, exploration, prétraitement |
| 4 à 7 | 15 modèles du papier, résultats, comparaison au papier |
| 8 | ANN et ANN + Optuna |
| 9 à 13 | limites, observations, plan, diagnostic |
| 14.1 à 14.6 | XAI : permutation, SHAP, analyse des erreurs |
| 14.7 à 14.9 | XAI : **LIME** |
| 15 | **robustesse, coût de calcul, tests statistiques** |
| 16 | **agent RL de sélection d'algorithme** |
| 17 | **conclusion finale**, bilan des hypothèses, configuration exportée |

## Reproductibilité

- Graine 42 partout. Les ANN (`lbfgs`) peuvent varier légèrement d'une machine à l'autre ; les textes de synthèse se recalculent.
- `results_*/rl_table_synthetique_*.csv` contient les scores des jeux synthétiques qui entraînent l'agent RL. Ce calcul est long : le fichier est relu s'il correspond à la configuration. Pour tout recalculer, mettre `RL_CACHE = False` en 16.1.
