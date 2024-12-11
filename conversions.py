# Poids moyen et calories moyennes

poids_moyens = {
    "piment": 10,
    "jambon": 100,
    "yaourt nature": 100,
    "pain de mie": 20,
    "oeuf": 60,
    "carotte": 125,
    "tomate": 120,
    "tomate cerise": 10,
    "oignon": 100,
    "ail": 50,
    "gousse d'ail": 5,
    "avocat": 200,
    "champignon de paris": 50,
    "concombre": 200,
    "céleri-rave": 1000,
    "courgette": 200,
    "céleri branche": 30,
    "endive": 150,
    "fenouil": 300,
    "poireau": 150,
    "poivron rouge": 150,
    "poivron jaune": 150,
    "poivron vert": 150,
    "potiron": 1500,
    "aubergine": 240,
    "brocoli": 300,
    "chou-fleur": 1500,
    "chou-vert": 2000,
    "betterave rouge": 300,
    "échalotte": 25,
    "potimarron": 1800,
    "courge spaghetti": 1800,
    "panais": 250,
    "artichaut": 300,
    "navet": 200,
    "pomme de terre": 120,
    "patate douce": 200,
    "mangue": 400,
    "melon": 500,
    "orange": 200,
    "poire": 200,
    "pomme": 150,
    "pêche": 100,
    "figue": 50,
    "citron vert": 90,
    "rhubarbe": 80,
    "abricot": 55,
    "datte": 12,
    "pruneau": 15,
    "banane": 150,
    "ananas": 2000}

# Calories ne figurant pas dans la table ciqual
calories_moyennes = {
    "mayonnaise" : 700,
    "pain" : 265
}



def conversion(ingredient, quantite, unite):
    """
    Permet de calculer la quantité en grammes d'un ingrédient dont la quantité est donnée dans une autre unité

    """
    if unite.strip() == '':
        if ingredient in poids_moyens:
            quantite = quantite*poids_moyens[ingredient]
            unite = 'g'
    
    if unite in ["pincées", "pincée"]:
        quantite = quantite * 0.4
        unite = 'g'
        # on considère qu'une pincée correspond à 0,4g
        # les ingrédients mesurés en pincées sont souvent le sel ou le poivre dont la masse par pincée peut être estimée à 0,4g
        

    if unite in ["cl", "ml"]:
        facteur = 0 # Facteur de conversion de ml en g
        if ingredient in ["crème", "crème liquide", "lait"]:
            facteur = 1 
        if ingredient in ["huile", "huile d'olive", "huile végétale", "huile de colza", "huile de tournesol","mayonnaise"]:
            facteur = 0.92
        if facteur > 0:
            if unite == "ml":
                quantite = quantite*facteur
                unite = "g"
            if unite == "cl":
                quantite = quantite*10*facteur
                unite = "g"

    if unite in ['cuillère à soupe', 'cuillères à soupe']:
        quantite = quantite * 15 # Une cuillère à soupe contient en moyenne 15g
        unite = 'g'
    
    if unite in ['cuillère à café','cuillères à café']:
        quantite = quantite * 5 # Une cuillère à café contient en moyenne 5g
        unite = 'g'
    
    if unite in ['gousse']: # Ail
        quantite = quantite * 6
        unite = 'g'
    
    return ingredient,quantite,unite

ingredient = 'oeuf'
quantite = 3
unite = ' '
ingredient,quantite,unite = conversion(ingredient,quantite,unite)
print(ingredient)
print(quantite)
print(unite)