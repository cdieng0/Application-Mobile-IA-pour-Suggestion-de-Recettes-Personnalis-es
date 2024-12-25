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
    "ananas": 2000,
    "mascarpone": 417,
    "ricotta": 174,
    "Sucre blanc": 387,
    "Sucre vanillé": 387,
    "Sucre roux": 387}

def conversion(ingredient, quantite, unite):
    """
    Permet de calculer la quantité en grammes d'un ingrédient dont la quantité est donnée dans une 
    autre unité

    """
    if unite.strip() == '':
        if ingredient in poids_moyens:
            unite = 'g'
            if quantite == '':
                quantite = 0
            else:
                quantite = float(quantite)
                quantite = poids_moyens[ingredient]*quantite
            
        else:
            unite = 'g'
            quantite = 0   # s'il n'y a pas d'unité et que l'ingrédient n'est pas un fruit ou un
            # légume, on peut supposer que c'est un ingrédient en quantité négligeable tel que du 
            # sel, du poivre ou quelques gouttes de vinaigre
            # On met alors sa quantité à 0g

    if unite in ["pincées", "pincée"]:
        quantite = float(quantite) * 0.4
        # on considère qu'une pincée correspond à 0,4g
        # les ingrédients mesurés en pincées sont souvent le sel ou le poivre dont la masse par pincée peut être estimée à 0,4g
        unite = 'g'

    if unite in ["tasse", "tasses"]:
        if ingredient == 'sucre':
            quantite = 200
            unite = 'g'            
        if ingredient == 'farine':
            quantite = 100
            unite = 'g'
        if ingredient == 'framboises':
            quantite = 120
            unite = 'g'
        if ingredient == 'amandes en poudre':
            quantite = 100
            unite = 'g'
        if ingredient == 'beurre':
            quantite = 225
            unite = 'g'
        if ingredient == 'cacao':
            quantite = 85
            unite = 'g'
        if ingredient == 'cassonade':
            quantite = 200
            unite = 'g'

    if unite in ["cl", "ml"]:
        if ingredient in ["crème", "crème liquide", "lait"]:
            unite = "g"  # on considère qu'un mL correspond à 1g
        if ingredient in ["huile", "huile d'olive", "huile végétale", "huile de colza", "huile de tournesol", "mayonnaise"]:
            if unite == "ml":
                quantite = float(quantite)*0.92
                unite = "g"
            if unite == "cl":
                quantite = float(quantite)*10*0.92
                unite = "g"
    
    if unite in ['cuillère à soupe', 'cuillères à soupe']:
        quantite = float(quantite)* 15  # Une cuillère à soupe contient en moyenne 15g
        unite = 'g'
    
    if unite in ['cuillère à café', 'cuillères à café']:
        quantite = float(quantite) * 5  # Une cuillère à café contient en moyenne 5g
        unite = 'g'
    
    if unite in ['gousse']:  # Ail
        quantite = float(quantite) * 6
        unite = 'g'

    if unite == 'kg':
        quantite = float(quantite)*1000
        unite = 'g'
    
    if unite == 'mg':
        quantite = float(quantite)/1000
        unite = 'g'

    return ingredient, quantite, unite        
