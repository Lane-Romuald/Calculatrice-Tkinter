
# Utilisation des expression régulière pour évaluer nos calcul
import re 

def obtenir_chemin_logo(IMAGE):
    #Importation du module os pour assurer la portabilité de l'application
    import os
    #Définition de l'Icon de l'application 
    #Pour ne pas figer le chemin de l'image à OS particulier 
    #On recupère le  chemin absolu du répertoire du script

    script_dir = os.path.dirname(os.path.abspath(__file__)) 
    print(script_dir)
    
    # Ajustez le chemin pour qu'il pointe vers les assets depuis le répertoire racine du projet
    return os.path.join(script_dir, 'assets', 'images', IMAGE)

def preparer_expression(expression_chaine):
    """Remplace les symboles d'interface par les symboles Python et nettoie."""
    
    # Remplacement des symboles d'interface pour l'évaluation
    expression_python = expression_chaine.replace('×', '*')
    expression_python = expression_python.replace('÷', '/')
    
    return expression_python

# Pattern pour capturer soit des nombres (y compris décimaux), soit les opérateurs (+, -, *, /)
# Note : '\d+\.?\d*' capture des entiers (\d+) et des décimales (\.?\d*)
PATTERN = r'(\d+\.?\d*|[\+\-\*/])' 

def extraction(expression_chaine):
    """Extrait tous les nombres et opérateurs dans une liste."""
    expression_preparee = preparer_expression(expression_chaine)
    
    # Utilise re.findall pour trouver toutes les correspondances
    composants = re.findall(PATTERN, expression_preparee)
    
    # Le résultat est une liste des nombres (en tant que chaînes) et des opérateurs
    return composants

