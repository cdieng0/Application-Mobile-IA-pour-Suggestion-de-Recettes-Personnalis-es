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