import pandas as pd
import lecture_ciqual as l
df_calories, df_svm = l.lecture_excel()
import scraper.scraper_marmiton_selenium as s
import conversions
import ingredients_fuzzy

# Calories ne figurant pas dans la table ciqual
calories_moyennes = {
    "mayonnaise" : 700,
    "pain" : 265
}

def calcul_calories(ingredient, poids):
    """Renvoie le nombre de calories associé en kcal"""
    ingredient, note = ingredients_fuzzy.ingredient_le_plus_proche(ingredient)
    if note > 80:
        calories_100g = df_calories[df_calories['Nom'] == ingredient]
    #selection = df_calories[df_calories['Nom'].str.contains(ingredient, case=False, na=False)]
    #selection = df_calories[df_calories['Nom'] == ingredient]
    if ingredient in calories_moyennes:
        calories_100g = calories_moyennes[ingredient]
    else:
        print("Attention, un des ingrédients n'est pas dans la base de données")
        calories_100g == 0  # on met à 0 pour pouvoir quand même faire le calcul avec les ingrédients qu'on a
    print("poids", poids)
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
        # print (ingredient)
        print(infos)
        ingredient, poids, unite = conversions.conversion(ingredient, infos['quantité'], infos['unité'])
        print("ingredient", ingredient)
        print("poids", poids)
        print("unite", unite)
        # poids = float(infos['quantité'])
        # print("poids", poids)
        # print("efkjbf", calcul_calories(ingredient, poids))
        calories += calcul_calories(ingredient, poids)
    return calories

def proposition_recette(ingredient1, ingredient2, n):
    """"Retourne n recettes utilisant les ingrédients de la liste ingredient"""
   
    recettes, infos = s.scraper(ingredient1, ingredient2, n)
    print (recettes)
    proposition = {}
    for nom, composition in recettes.items():
        print(composition)
        calories = calcul_calories_recette(composition)
        proposition[nom] = calories
    return proposition



if __name__=="__main__":
    resultat = proposition_recette("carotte", "courgette", 1)
    print(resultat)



if __name__=="__main__":
    recette = {'Batavia, crue': {'quantité': '100', 'unité': ''}, 'Figue, crue': {'quantité': '20', 'unité': ''}}
    resultat = calcul_calories_recette(recette)
    print(resultat)




