import scraper.scraper_marmiton_selenium as s
import calcul_calories

def proposition(ingredient1, ingredient2, n):
    """
    Cette fonction prend en argument les demandes de l'utilisateur et renvoie :
    - le nom de la recette proposée
    - le nombre de calories par personne
    - la note attribuée à la recette
    - le temps de préparation
    - le lien d'accès à la recette

    """
    nom_et_calories, infos = calcul_calories.proposition_recette(ingredient1, ingredient2, n)
    nom_et_cal_par_pers = {}
    print("Calcul des calories...")
    for nom, calories in nom_et_calories.items():
        cal_par_pers = calories/int(infos[nom]["nombre de personnes"])
        nom_et_cal_par_pers[nom] = round(cal_par_pers)
    print("Recherche de la recette la moins calorique...")
    m = min(nom_et_cal_par_pers.items(), key=lambda t: t[1])  # recette la moins calorique et le nombre de calories par personne
    recette_proposee, calories_prop = m
    temps = infos[recette_proposee]["temps"]
    note = infos[recette_proposee]["note"]
    lien = infos[recette_proposee]["lien"]

    print("La recette proposée est : ", recette_proposee)
    print("avec ", calories_prop, "calories par personne")
    print("Cette recette a une note de ", note)
    print("Le temps de préparation est estimé à ", temps)
    print("Voici le lien pour accéder à la recette :", lien)
    print("Bonne préparation!")

    


if __name__=="__main__":
    ingredient1 = input("Entrez le premier ingrédient que vous souhaitez utiliser : ")
    ingredient2 = input("Entrez le deuxième ingrédient que vous souhaitez utiliser : ")
    n = int(input("Parmi combien de recettes voulez-vous qu'on cherche? : "))

    resultat = proposition(ingredient1, ingredient2, n)
    print(resultat)







