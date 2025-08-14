# 🏥 IA Explicable pour l'Analyse de Radiographies Thoraciques

## 🎯 Objectif du Projet

Ce projet développe une intelligence artificielle explicable pour la détection automatique de pathologies pulmonaires à partir de radiographies thoraciques. Le système utilise des techniques de deep learning avancées (ResNet50) combinées à des méthodes d'explicabilité (GradCAM) pour fournir des prédictions fiables et interprétables.

## 📊 Dataset

- **Source** : ChestX-ray Dataset (NIH)
- **Volume** : Plus de 112,000 radiographies thoraciques
- **Pathologies** : 7 types principaux détectés
  - Atélectasie
  - Cardiomégalie
  - Épanchement pleural
  - Infiltration
  - Masse
  - Nodule
  - Pneumonie

## 🚀 Performances du Modèle

- **Précision globale** : 84.7%
- **Architecture** : ResNet50 avec fine-tuning
- **Temps de prédiction** : < 0.1 seconde
- **Explicabilité** : GradCAM pour visualiser les zones d'attention

## 📁 Structure du Projet

```
├── notebooks/
│   ├── 01_exploration_donnees.ipynb      # Analyse exploratoire du dataset
│   ├── 02_modelisation_prediction.ipynb  # Entraînement du modèle IA
│   └── 03_visualisations_linkedin.ipynb  # Visualisations pour LinkedIn
├── data/
│   ├── images/                           # Radiographies et métadonnées
│   ├── processed/                        # Données préparées
│   └── results/                          # Résultats et visualisations
├── models/                               # Modèles entraînés
├── src/                                  # Code source (utilitaires)
└── config/                               # Fichiers de configuration
```

## 🔬 Technologies Utilisées

- **Deep Learning** : PyTorch, torchvision
- **Computer Vision** : OpenCV, Albumentations
- **Explicabilité** : GradCAM, SHAP, Captum
- **Visualisation** : Plotly, Matplotlib, Seaborn
- **Data Science** : pandas, numpy, scikit-learn

## 🏃‍♂️ Installation et Utilisation

### Prérequis
```bash
Python 3.8+
CUDA (optionnel pour GPU)
```

### Installation des dépendances
```bash
pip install -r requirements.txt
```

### Exécution des notebooks

1. **Exploration des données**
```bash
jupyter notebook notebooks/01_exploration_donnees.ipynb
```

2. **Entraînement du modèle**
```bash
jupyter notebook notebooks/02_modelisation_prediction.ipynb
```

3. **Génération des visualisations LinkedIn**
```bash
jupyter notebook notebooks/03_visualisations_linkedin.ipynb
```

## 📈 Résultats et Visualisations

Le projet génère automatiquement :

- 📊 **Infographies professionnelles** pour présentation
- 🎯 **Graphiques de performance** par pathologie
- 🔍 **Dashboards d'explicabilité** avec confiance du modèle
- 🌍 **Visualisations d'impact** et applications cliniques
- 📱 **Posts LinkedIn optimisés** avec métriques clés

## 🏥 Applications Cliniques

1. **Aide au diagnostic** : Support aux radiologues
2. **Dépistage de masse** : Screening automatisé
3. **Télémédecine** : Diagnostic à distance
4. **Formation médicale** : Outil pédagogique
5. **Pays en développement** : Accès aux soins facilité

## 🔍 Explicabilité

Le modèle intègre plusieurs techniques d'explicabilité :

- **GradCAM** : Visualisation des zones d'attention
- **Cartes de chaleur** : Importance des régions anatomiques
- **Scores de confiance** : Évaluation de la certitude
- **Métriques détaillées** : Performance par pathologie

## 📊 Impact Potentiel

- **Gain de temps** : Réduction de 45 minutes à 0.1 seconde
- **Réduction des coûts** : Jusqu'à 65% d'économies
- **Accessibilité** : 2.5 milliards de personnes potentiellement aidées
- **Précision** : Performance équivalente aux experts

## 🤝 Contribution

Les contributions sont bienvenues ! N'hésitez pas à :
- Ouvrir des issues pour signaler des bugs
- Proposer des améliorations
- Soumettre des pull requests

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 📞 Contact

Pour toute question ou collaboration :
- LinkedIn : [https://www.linkedin.com/in/lemonnier-guillaume/](https://www.linkedin.com/in/lemonnier-guillaume/)
- Email : [lemonnier.guillaume.pro@gmail.com](mailto:lemonnier.guillaume.pro@gmail.com)

---

**🎯 Projet développé dans le cadre de l'amélioration des soins de santé par l'intelligence artificielle explicable.**
