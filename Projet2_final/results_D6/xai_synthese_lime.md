## Synthèse LIME (D6)

- **Variables dominantes selon LIME** : ANN → alb, sgpt, tp ; Ensemble → db, sgpt, age. (SHAP : ANN → alb, tp, sgpt ; Ensemble → db, sgpt, age.)
- **H-L1, accord LIME/SHAP** : ANN 0.92 ; Ensemble 0.95 (seuil 0,7) → **confirmée**.
- **H-L2, stabilité** : ANN 0.95 ; Ensemble 0.93 (seuil 0,7) → **confirmée**.
- **H-L3, fidélité** : ANN 0.23 ; Ensemble 0.23 (seuil 0,5) → **non confirmée**. Autour d'un individu, le modèle (ANN) n'est pas linéaire : LIME donne une tendance, pas une explication exacte, et SHAP reste la référence.
- **ANN contre Ensemble** : accord de rang selon LIME = 0.64, selon SHAP = 0.58.

**Limites** : les poids LIME dépendent de la taille du voisinage et du découpage en quartiles ; les individus fictifs sont tirés variable par variable, sans respecter les corrélations (ex. deux enzymes liées), donc certains sont peu réalistes ; association, pas causalité.