## Synthèse XAI (D6)

- **Modèles expliqués** : ANN = *ANN comité*, Ensemble = *XGBoost* (choisis par CV interne).
- **Variables les plus importantes (SHAP)** : ANN → alb, tp, sgpt ; Ensemble → db, sgpt, age.
- **Accord entre les deux modèles** : Spearman = 0.58 (SHAP) et 0.66 (permutation). Les deux modèles **n'utilisent pas les mêmes variables** : c'est un indice que l'ANN apprend un autre signal (ou du bruit).
- **Erreurs** : communes = 20, seulement ANN = 12, seulement Ensemble = 16 (McNemar p = 0.57). La différence entre les deux modèles n'est **pas significative**.

**Limites** : SHAP calculé sur un sous-ensemble du test avec un fond de 30 individus ; test de petite taille ; importances calculées sur les variables d'origine (pas sur les colonnes encodées) ; une importance élevée indique une association, pas une causalité.