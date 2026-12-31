## Synthèse RL (D6)

**D6**

- **H-RL1, efficacité** : l'agent fait 4.8 essais en moyenne et dépense **10 %** du coût de la grille (17.0 s contre 193.4 s mesurées ici). AUC externe 73.5 contre 71.2 (écart +2.3 pt, IC 95 % [-1.8 ; +6.4]) → **confirmée**.
- **H-RL2, contre le hasard à budget égal** : écart de regret -0.36 pt (p = 0.40) → **non confirmée**.
- **H-RL3, contre le portefeuille fixe à budget égal** : écart de regret +0.39 pt (p = 0.41) → **non confirmée**.
- **Pourquoi le hasard suffit-il ici ?** La grille gagne 1.4 pt d'AUC **interne** sur la recherche aléatoire, mais rien en AUC **externe** (71.2 contre 72.5) : les modèles sont trop proches et ce gain interne ressemble à du sur-ajustement de la validation. Une stratégie plus intelligente n'a presque rien à gagner.

**Coût caché, à dire à la soutenance.** Entraîner l'agent a demandé d'évaluer 24 jeux synthétiques, soit 1608 unités de coût. L'économie est d'environ 61 unités par nouveau dataset : l'agent n'est rentable qu'à partir d'environ **27 datasets**.

**Limites** : agent entraîné sur des jeux synthétiques, qui ne ressemblent qu'en partie aux données médicales ; 9 algorithmes et 6 configurations au plus ; modèle Q linéaire ; 10 découpages qui se recouvrent (d'où le test corrigé), donc seuls les grands écarts sont détectables.