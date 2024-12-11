import pandas as pd
import lecture_ciqual as l
df_calories, df_svm = l.lecture_excel()
import scraper.scraper_marmiton_selenium as s
import conversions


# Calories ne figurant pas dans la table ciqual
calories_moyennes = {
    "mayonnaise" : 700,
    "pain" : 265
}


def calcul_calories(ingredient, poids):
    """Renvoie le nombre de calories associé en kcal"""
    selection = df_calories[df_calories['Nom'].str.contains(ingredient, case=False, na=False)]
    resultat = 0
    if selection.empty:
        for key in calories_moyennes:
            if key in ingredient.lower():
                resultat = calories_moyennes[key]
        if resultat == 0:
            print("Ingrédient introuvable : " + ingredient)
            return 0
    else:
        resultat = selection["Calories"].mean()
    calories = resultat*poids/100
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
        poids = float(infos['quantité'])
        # print("poids", poids)
        # print("efkjbf", calcul_calories(ingredient, poids))
        calories += calcul_calories(ingredient, poids)
    return calories


def proposition_recette(ingredient1, ingredient2, n):
    """"Retourne n recettes utilisant les ingrédients de la liste ingredient"""
   
    recettes = s.scraper(ingredient1, ingredient2, n)
    proposition = {}
    for nom, composition in recettes.items():
        print(composition)
        calories = calcul_calories_recette(composition)
        proposition[nom] = calories
    return proposition

print(proposition_recette('avocat','tomate',3))








if __name__=="__main__":
    recette = {'Batavia, crue': {'quantité': '100', 'unité': ''}, 'Figue, crue': {'quantité': '20', 'unité': ''}}
    resultat = calcul_calories_recette(recette)
    print(resultat)
