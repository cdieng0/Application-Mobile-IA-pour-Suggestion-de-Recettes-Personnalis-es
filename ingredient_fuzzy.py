import subprocess
import sys
import lecture_ciqual as l
df_calories, df_svm, df = l.lecture_excel()

#try:
 #   subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
  #  print("packages installés!\n")
#except Exception as e:
#    print(f"Erreur: {e}\n")

import pandas as pd
from rapidfuzz import process

def ingredient_le_plus_proche(ingredient):
    """
    Trouve l'ingrédient le plus proche du mot donné par l'utilisateur.
    Args:
        user_input (str): Le nom de l'ingrédient que l'utilisateur cherche.
        ingredient_list (list): Liste des noms d'ingrédients.
    Returns:
        str: Le nom de l'ingrédient le plus proche.
        float: Le score de similarité entre 0 et 100.
    """
    noms_ingredients = df_calories['Nom'].tolist()
    #noms_ingredients = [nom.lower() for nom in df_calories['Nom'].tolist()]
    noms_ingredients = [nom for nom in df_calories['Nom'].tolist()]
    result = process.extractOne(ingredient, noms_ingredients)
    #result = process.extractOne(ingredient.lower(), noms_ingredients)
    closest_match, score = result[:2]
    return closest_match, score

if __name__=="__main__":
    ingredient = input("ingrédient : ")
    resultat = find_closest_ingredient(ingredient)
    print(resultat)



