#!/usr/bin/env python3
"""
Script utilitaire pour le projet d'IA médicale
Facilite l'exécution des différentes étapes du pipeline
"""

import os
import sys
import subprocess
import argparse
from pathlib import Path

def run_notebook(notebook_path):
    """Exécute un notebook Jupyter"""
    try:
        cmd = f"jupyter nbconvert --execute --to notebook --inplace {notebook_path}"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Notebook {notebook_path} exécuté avec succès")
        else:
            print(f"❌ Erreur lors de l'exécution de {notebook_path}")
            print(result.stderr)
    except Exception as e:
        print(f"❌ Erreur: {e}")

def setup_environment():
    """Configure l'environnement de développement"""
    print("🔧 Configuration de l'environnement...")
    
    # Vérification des dépendances
    required_packages = [
        'torch', 'torchvision', 'pandas', 'numpy', 'matplotlib', 
        'seaborn', 'plotly', 'opencv-python', 'pillow', 'scikit-learn'
    ]
    
    print("📦 Vérification des packages requis...")
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package} (manquant)")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Packages manquants: {', '.join(missing_packages)}")
        print("💡 Installez-les avec: pip install " + " ".join(missing_packages))
        return False
    
    print("✅ Tous les packages requis sont installés")
    return True

def run_full_pipeline():
    """Exécute le pipeline complet"""
    print("🚀 Exécution du pipeline complet...")
    
    notebooks = [
        "notebooks/01_exploration_donnees.ipynb",
        "notebooks/02_modelisation_prediction.ipynb", 
        "notebooks/03_visualisations_linkedin.ipynb"
    ]
    
    for notebook in notebooks:
        if os.path.exists(notebook):
            print(f"\n📊 Exécution de {notebook}...")
            run_notebook(notebook)
        else:
            print(f"⚠️  Notebook non trouvé: {notebook}")

def create_results_summary():
    """Crée un résumé des résultats"""
    print("📋 Création du résumé des résultats...")
    
    results_dir = Path("results")
    if not results_dir.exists():
        results_dir.mkdir()
        print("📁 Dossier results créé")
    
    # Liste des fichiers de résultats attendus
    expected_files = [
        "linkedin_overview.png",
        "model_performance_radar.png", 
        "explainability_dashboard.png",
        "impact_applications.png",
        "linkedin_post_square.png",
        "linkedin_posts.json",
        "project_summary.json"
    ]
    
    print("\n📊 Fichiers de résultats:")
    for file in expected_files:
        file_path = results_dir / file
        if file_path.exists():
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file} (non généré)")

def main():
    parser = argparse.ArgumentParser(description="Utilitaire pour le projet d'IA médicale")
    parser.add_argument('--setup', action='store_true', help='Configure l\'environnement')
    parser.add_argument('--run-pipeline', action='store_true', help='Exécute le pipeline complet')
    parser.add_argument('--notebook', type=str, help='Exécute un notebook spécifique')
    parser.add_argument('--summary', action='store_true', help='Affiche le résumé des résultats')
    
    args = parser.parse_args()
    
    if args.setup:
        setup_environment()
    elif args.run_pipeline:
        if setup_environment():
            run_full_pipeline()
            create_results_summary()
        else:
            print("❌ Configuration de l'environnement échouée")
    elif args.notebook:
        run_notebook(args.notebook)
    elif args.summary:
        create_results_summary()
    else:
        print("🏥 Projet d'IA Médicale - Utilitaire")
        print("\nCommandes disponibles:")
        print("  --setup          Configure l'environnement")
        print("  --run-pipeline   Exécute le pipeline complet")
        print("  --notebook FILE  Exécute un notebook spécifique")
        print("  --summary        Affiche le résumé des résultats")
        print("\nExemple:")
        print("  python run_project.py --setup")
        print("  python run_project.py --run-pipeline")

if __name__ == "__main__":
    main()
