from setuptools import setup, find_packages

setup(
    # --- METADONNÉES ESSENTIELLES ---
    name='ma_calculatrice',           # Nom du paquet sur PyPI
    version='0.1.0',                   # Version actuelle du projet
    author='LANE Romuald',
    description='Une application de calculatrice simplifiée avec Tkinter.',
    
    # --- CONTENU DU PAQUET ---
    # Liste tous les répertoires contenant un __init__.py (vos modules) MMB Cal20_9
    packages=find_packages(),
    
    
    # --- FICHIERS NON-PYTHON (data, images, etc.) ---
    include_package_data=True,
    
    # --- CONFIGURATION (Optionnel) ---
    license='MIT',
    python_requires='>=3.8',
)