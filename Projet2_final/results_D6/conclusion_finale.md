## Conclusion finale (D6)

**Question de recherche.** Pourquoi les méthodes d'ensemble et les réseaux de neurones donnent-ils des performances différentes selon les données, et peut-on choisir le bon modèle intelligemment plutôt que de tout tester ?

**Réponse en six points**

1. **Ensembles et ANN.** En CV répétée, le meilleur ensemble (*Extra Tree*, AUC 73.7) et la meilleure ANN (*ANN réglée*, AUC 74.2) sont séparés de 0.5 pt, pour un écart-type de 4.1. Aucune famille n'est démontrée supérieure.
2. **Le papier.** Écart d'accuracy entre le meilleur stacking et la meilleure autre variante : -4 pt publié, +0.2 pt dans notre protocole (écart-type 0.5). Le papier ne lui donne pas d'avantage net sur ce dataset, et nous n'en trouvons pas non plus.
3. **Explications (XAI).** SHAP met en tête alb, tp, sgpt pour l'ANN et db, sgpt, age pour l'ensemble. LIME a le même signe que SHAP dans 93 % des cas ou plus, mais son modèle linéaire local décrit mal les vrais modèles (R² médian aussi bas que 0.23) : LIME sert à illustrer un cas, SHAP reste la référence.
4. **Robustesse.** Sous un bruit fort, les pertes sont comparables ; avec 40 % de valeurs effacées, l'ANN perd davantage. La recherche d'hyperparamètres de l'ANN retenue prend 52.1 fois le temps de celle du meilleur ensemble.
5. **Pourquoi ces différences ?** Un arbre seul atteint 69.2 d'AUC, une forêt 72.7 (+3.5 pt) : moyenner beaucoup d'arbres instables réduit la variance, ce qui est cohérent avec un petit jeu au signal faible. Une fois cette variance réduite, les ensembles se valent, car c'est le signal des données qui limite le score, pas l'algorithme.
6. **Contribution RL (D6).** L'agent dépense 10 % du coût de la grille complète pour une AUC externe de 73.5 contre 71.2. À budget égal, une simple recherche aléatoire obtient 72.5 et le portefeuille fixe 73.0. **L'économie vient donc surtout du fait de s'arrêter tôt, pas de l'intelligence du choix.**

**Propre à ce dataset.** Prédire toujours la classe majoritaire donne déjà 71.2 % d'accuracy : il faut lire l'AUC, le F1 et l'AUPRC, pas l'accuracy. Attention au sens : dans la convention du papier, la classe positive est **non-patient**.

**Contribution originale.** (a) Un agent RL qui choisit l'algorithme, décide d'insister ou de changer, et décide quand s'arrêter, entraîné sans jamais voir ce dataset ; (b) une évaluation exigeante, avec budget égal, portefeuille fixe comme contrôle et coût d'entraînement compté ; (c) un contrôle de fiabilité de LIME (fidélité, stabilité, accord avec SHAP) au lieu d'un simple graphique.

**Limites**

- Petit échantillon (570 individus) : « pas de différence démontrée » ne veut pas dire « modèles égaux ».
- Hyperparamètres des sections 6 et 8 choisis sur l'accuracy, comme dans le papier ; la partie RL utilise l'AUC.
- La CV répétée et la section 15.3 réutilisent des hyperparamètres choisis sur une partie des mêmes données (léger optimisme).
- Les ANN (`lbfgs`) varient légèrement d'une machine à l'autre, même à graine fixée.
- Agent entraîné sur 18 jeux synthétiques seulement ; il devient rentable à partir d'environ 27 datasets.

**Perspectives**

1. Entraîner l'agent sur les autres datasets du papier (apprentissage sur 15, test sur le 16e) plutôt que sur des jeux synthétiques.
2. Donner à l'agent les caractéristiques du dataset (taille, déséquilibre, asymétrie) pour adapter son premier choix.
3. Valider sur des données externes, avec un seuil de décision choisi selon le coût clinique des erreurs.
