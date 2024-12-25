import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from ttkbootstrap import Style
import webbrowser  # Import pour ouvrir le lien dans un navigateur
import scraper.scraper_marmiton_selenium as s
import calcul_calories

# Fonction pour afficher les resultats 
def affichage_resultats(result):

    """Cette fonction prend un dictionnnaire qui contient les donnnees dune recette et affiche chaque element de cette dictionnaire sur la page resultats trouves   
    - result (dict): la recette proposee par la fonction proposition"""
    
    # Effacer les anciens widgets
    for widget in result_frame.winfo_children():
        widget.destroy()

    # Labels d'affichage des element du recette trouve sur la page 
    recipe_name = tk.Label(result_frame, text=f"La recette proposée est : {result['recipe_name']}", font=('Helvetica', 20, 'bold'), background="#FFFFFF")
    recipe_name.pack(pady=5, anchor="center")

    calories = tk.Label(result_frame, text=f"Apport calorifique : {result['calories']} kcal par personne ", font=('Helvetica', 14), background="#FFFFFF")
    calories.pack(pady=5, anchor="w")

    notes = tk.Label(result_frame, text=f"La note du recette sur le site : {result['Notes']}", font=('Helvetica', 14), background="#FFFFFF")
    notes.pack(pady=5, anchor="w")
    
    prep_time = tk.Label(result_frame, text=f"Temps de préparation estimé : {result['prep_time']}", font=('Helvetica', 14), background="#FFFFFF")
    prep_time.pack(pady=5, anchor="w")

    # Créer un lien cliquable pour rediriger
    def ouvrir_lien_recette():
        "Cette fonction permet seulement detre dirige sur le site marmitton du lien de la recette proposee"
        webbrowser.open(result['lien'])

    link_label = tk.Label(result_frame, text="Voici le lien pour accéder à la recette", font=('Helvetica', 14, 'underline'), foreground="blue", background="#FFFFFF", cursor="hand2")
    link_label.pack(pady=5, anchor="w")
    link_label.bind("<Button-1>", lambda e: ouvrir_lien_recette())

    bonne_chance = tk.Label(result_frame, text="Bonne préparation!", font=('Helvetica', 15, 'bold'), background="#FFFFFF")
    bonne_chance.pack(pady=5, anchor="center")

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

    # Vérifier si des données valides ont été retournées
    if not nom_et_calories or not infos:
        raise ValueError("Aucune recette trouvée avec les ingrédients spécifiés.")

    nom_et_cal_par_pers = {}
    for nom, calories in nom_et_calories.items():
        cal_par_pers = calories / int(infos[nom]["nombre de personnes"])
        nom_et_cal_par_pers[nom] = round(cal_par_pers)

    m = min(nom_et_cal_par_pers.items(), key=lambda t: t[1])  # recette la moins calorique et le nombre de calories par personne
    recette_proposee, calories_prop = m
    temps = infos[recette_proposee]["temps"]
    note = infos[recette_proposee]["note"]
    lien = infos[recette_proposee]["lien"]

    return {
        "recipe_name": recette_proposee,
        "calories": calories_prop,
        "prep_time": temps,
        "Notes": note,
        "lien": lien
    }

def animation_barre_progression(user_ingredients, num_recipes):
    """
    Lance une animation de chargement, puis appelle la fonction `Traitement_donees` pour traiter les donnees.

    -user_ingredients (str): Chaine de caractere des ingredients fournis par l'utilisateur(separes par des virgules)
    -num_recipes (str): Nombre de recettes entres par l'utilisateur
    """
    progress_bar.start()
    root.after(2000, lambda: Traitement_donees(user_ingredients, num_recipes))  # Simuler un délai

def Traitement_donees(user_ingredients, num_recipes):
    """
    Traite les ingredients et le nombre de recettes fournis par l'utilisateur,
    Appelle la fonction `proposition` et affiche les resultats.

    user_ingredients (str): Chaine de caractere des ingredients fournis par l'utilisateur(separes par des virgules)
    num_recipes (str): Nombre de recettes entres par l'utilisateur
    """
    if not num_recipes.isdigit():
        num_recipes = 1
    else:
        num_recipes = int(num_recipes) # conversiont en int du nombbre de recette

    ingredients_list = [i.strip() for i in user_ingredients.split(",") if i.strip()]
    if len(ingredients_list) < 2:
        error_label = tk.Label(result_frame, text="Veuillez entrer au moins deux ingrédients.", font=('Helvetica', 16, 'bold'), background="#FFFFFF", foreground="red")
        error_label.pack(pady=10, anchor="center")
        progress_bar.stop()
        return

    try:
        result = proposition(ingredients_list[0], ingredients_list[1], num_recipes)
        result["num_recipes"] = num_recipes
        result["ingredients"] = ", ".join(ingredients_list[:2])
        affichage_resultats(result)
    except Exception as e:
        error_label = tk.Label(result_frame, text=f"Erreur : {e}", font=('Helvetica', 16, 'bold'), background="#FFFFFF", foreground="red")
        error_label.pack(pady=10, anchor="center")
    finally:
        progress_bar.stop()

# Fonction pour récupérer les ingrédients et lancer le traitement
def recupere_donnees_utilisateur():
    """
    Recupere les ingredients et le nombre de recettes depuis les entrees utilisateur,
    Appelle `animation_barre_progression` pour animation barre progression et traiteement des donnees utilisateurs.
    """
    user_ingredients = entry.get()  # Récupérer les ingrédients saisis par l'utilisateur
    num_recipes = count_entry.get()  # Récupérer le nombre de recettes spécifié

    # Appeler `process_data` avec les deux informations
    animation_barre_progression(user_ingredients, num_recipes)

# Création de la fenêtre principale
style = Style(theme="solar")  # Thème ttkbootstrap
root = style.master
root.title("Recherche de Recettes")
root.state('zoomed')  # Plein écran

# Ajouter l'image d'arrière-plan
canvas = tk.Canvas(root, highlightthickness=0)
canvas.pack(fill=tk.BOTH, expand=True)

# Charger et redimensionner l'image
background_image = Image.open("background.png")  # Remplacez par le chemin de votre image
background_image = background_image.resize((root.winfo_screenwidth(), root.winfo_screenheight()), Image.Resampling.LANCZOS)
bg_photo = ImageTk.PhotoImage(background_image)

# Afficher l'image dans le canvas
canvas.create_image(0, 0, image=bg_photo, anchor="nw")

# Ajouter un conteneur transparent pour les widgets
main_frame = ttk.Frame(canvas, padding="30", style="TFrame")
canvas.create_window(root.winfo_screenwidth() // 2, root.winfo_screenheight() // 2.3, window=main_frame, anchor="center")

# Titre
title_label = tk.Label(main_frame, text="Recherche de Recettes", font=('Helvetica', 30, 'bold'), background="#FFFFFF")
title_label.pack(pady=15)

# Champ d'entrée pour les ingrédients
entry_label = tk.Label(main_frame, text="Entrez les ingrédients (sans espaces et séparés par des virgules) :", font=('Helvetica', 14), background="#FFFFFF")
entry_label.pack(pady=5)

# Champ de saisie (Entry)
entry = tk.Entry(main_frame, font=('Helvetica', 14), width=50)
entry.pack(pady=5)

# Nouveau champ pour spécifier le nombre de recettes
count_label = tk.Label(main_frame, text="Parmi combien de recettes voulez-vous qu'on cherche ?", font=('Helvetica', 12), background="#FFFFFF")
count_label.pack(pady=5)

count_entry = tk.Entry(main_frame, font=('Helvetica', 12), width=20)
count_entry.pack(pady=5)

# Barre de progression
progress_bar = ttk.Progressbar(main_frame, mode="indeterminate")
progress_bar.pack(pady=5, fill="x")

# Bouton pour lancer la recherche
search_button = ttk.Button(main_frame, text="Rechercher", command=recupere_donnees_utilisateur)
search_button.pack(pady=10)

# Frame pour afficher les résultats dynamiquement
result_frame = tk.Frame(main_frame, background="#FFFFFF")
result_frame.pack(pady=10, fill="both", expand=True)

# Lancer la boucle principale
root.mainloop()
