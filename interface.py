import scraper.scraper_marmiton_selenium as s
import calcul_calories
import conversions

def calories_par_personne(ingredient1, ingredient2, n):
    recettes, infos_suppl = s.scraper(ingredient1, ingredient2, n)
    calories_par_recette = []
    for recette in recettes:
        calories = calcul_calories.calcul_calories_recette(recette)
        nb_personnes = infos_suppl[recette]["nb_personnes"]
        calories_par_personne = calories/nb_personnes
        calories_par_recette.append(recette, calories_par_personne)
    
def proposition(ingredient1, ingredient2, n):
    recettes, infos_suppl = s.scraper(ingredient1, ingredient2, n)
    min = 10000
    recette = None
    #print ("Recherche de la recette la moins calorique")
    for (i,j) in calories_par_personne(ingredient1, ingredient2, n):
        if j < min:
            min = j
            recette = i
    return recette


if __name__=="__main__":
    resultat = proposition("carotte", "courgette", 2)
    print(resultat)


