import subprocess
import sys
import lecture_ciqual as l
df_calories, df_svm, df = l.lecture_excel()

import pandas as pd
from rapidfuzz import process


def ingredient_le_plus_proche(ingredient):
    """
    Cette fonction prend en argument le nom d'un ingrédient (dans notre cas :  tel qu'il est donné par 
    Marmiton)
   
    Elle renvoie le nom le plus proche dans la base de données Ciqual et un score entre 0 et 100.
    Plus le score est proche de 100, plus l'approximation trouvée est proche du nom de l'ingrédient

    """
    noms_ingredients = df_calories['Nom'].tolist()
    noms_ingredients = [nom for nom in df_calories['Nom'].tolist()]
    result = process.extractOne(ingredient, noms_ingredients)
    closest_match, score = result[:2]
    return closest_match, score

if __name__=="__main__":
    ingredient = input("ingrédient : ")
    resultat = find_closest_ingredient(ingredient)
    print(resultat)



