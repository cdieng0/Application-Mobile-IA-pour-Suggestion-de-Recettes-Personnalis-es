import pandas as pd
import lecture_ciqual as l
df_calories, df_svm, df = l.lecture_excel()
import scraper.scraper_marmiton_selenium as s
import conversions
import ingredient_fuzzy
import pandas as pd

# Calories ne figurant pas dans la table Ciqual
calories_moyennes = {
    "mayonnaise" : 700,
    "pain" : 265
}

def calcul_calories(ingredient, poids):
    """
    Renvoie le nombre de calories associé en kcal
    """
    ingredient2, note = ingredient_fuzzy.ingredient_le_plus_proche(ingredient)
    if note > 70:
        calories_100g = df.loc[df['Nom'] == ingredient2, 'Calories'].iloc[0]
        print("cal100g:", calories_100g)
        if calories_100g == None:
            print("!")
            calories_100g = 0
    elif ingredient == 'sucre vanillé':
        ingredient = 'sucre'
        calories_100g = df.loc[df['Nom'] == ingredient, 'Calories'].iloc[0]
    elif ingredient in calories_moyennes:
        calories_100g = calories_moyennes[ingredient]
    else:
        print("Attention,", ingredient, "n'est pas dans la base de données")
        calories_100g = 0  # on met à 0 pour pouvoir quand même faire le calcul avec les ingrédients qu'on a
    calories_100g = float(calories_100g)
    poids = float(poids)
    calories = (calories_100g * poids)/100
    return (calories)

# Certains ingrédients ne sont pas pris en compte lors du calcul, notamment ceux 
# pour lesquels la quantite et l'unite ne sont pas spécifiées

def calcul_calories_recette(recette):
    """
    Prend en argument une recette du dictionnaire renvoyé par le scraper contenenant les
    ingrédients, leur quantité et unité.

    """
    calories = 0
    for ingredient, infos in recette.items():
        ingredient, poids, unite = conversions.conversion(ingredient, infos['quantité'], infos['unité'])
        if poids != 0:
            calories += calcul_calories(ingredient, poids)
    return calories

def proposition_recette(ingredient1, ingredient2, n):
    """"Retourne n recettes utilisant les ingrédients de la liste ingredient"""
   
    recettes, infos = s.scraper(ingredient1, ingredient2, n)
    proposition = {}
    for nom, composition in recettes.items():
        #print(composition)
        calories = calcul_calories_recette(composition)
        proposition[nom] = calories
    return proposition, infos


if __name__=="__main__":
    resultat = proposition_recette("carotte", "courgette", 2)
    print(resultat)
