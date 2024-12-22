import subprocess
import sys
from importlib.metadata import distributions

required_packages = ["selenium==4.6.0", "webdriver-manager", "pandas", "xlrd", "rapidfuzz"]

def install_packages():
    """
    Vérifie si les packages requis sont installés.
    Si ce n'est pas le cas, ils seront installés automatiquement.
    """
    # Mise à jour de pip
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
    
    # Récupère les packages installés
    installed_packages = {pkg.metadata['Name'].lower() for pkg in distributions()}
    
    # Vérifie les packages manquants
    missing_packages = [pkg for pkg in required_packages if pkg.split('==')[0].lower() not in installed_packages]
    
    if missing_packages:
        print(f"Installation des dépendances manquantes : {', '.join(missing_packages)}")
        subprocess.check_call([sys.executable, "-m", "pip", "install", *missing_packages])
    else:
        print("Tous les packages nécessaires sont déjà installés.")

# Appel de la fonction pour installer les packages nécessaires
install_packages()

import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.chrome.service import Service

import time

path_to_web_driver=ChromeDriverManager().install()

chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

service = Service(executable_path=path_to_web_driver)
browser = webdriver.Chrome(service=service, options=chrome_options)
print("Chromedriver lancé avec succès !")


def scraper(ingredient1: str, ingredient2: str, n: int):
    """
    Cette fonction prend en argument deux ingrédients et un entier naturel qui représente le
    nombre de recettes étudiées pour déterminer quelle recette sera renvoyée à l'utilisateur

    Scraper renvoie deux dictionnaires:
    - le premier contenant les ingrédients, unités et quantités correspondantes pour chacune des n
    premières recettes trouvées sur le site Marmiton lors de la recherche ingredient1+ingredient2
    - le deuxième renvoie des informations supplémentaires sur chaque recette : le temps de préparation, 
    la note obtenue, le nombre de personnes ou encore le lien d'accès à la recette qui seront renvoyés à 
    l'utilisateur avec la recette choisie

    """

    browser.get("https://www.marmiton.org/")
    time.sleep(5)

    try:
        cookies = browser.find_element(By.ID, "didomi-notice-agree-button")
        cookies.click()
        time.sleep(2)
        print("cookies acceptés")
    except NoSuchElementException:
        pass
    # Si le pop-up des cookies apparaît on les accepte (sinon il faudrait s'abonner), sinon on ne 
    # fait rien
    # Le temps de 5 secondes donne le temps aux cookies d'apparaître

    print("Début de la recherche...")
    recherche = browser.find_element(By.ID, "mrtn-header-search-input")
    recherche.send_keys(ingredient1 + ingredient2)
    recherche.send_keys(Keys.RETURN)
    time.sleep(2)

    recettes = browser.find_elements(By.CSS_SELECTOR, ".recipe-card__title")  # Sélecteur pour les 
    # titres des recettes

    # Liste des titres des n premières recettes
    premieres_recettes = [recette.text for recette in recettes[:n]]

    liens = [lien.get_attribute("href") for lien in browser.find_elements(By.CSS_SELECTOR, ".recipe-card-link")]

    # Liste des n premiers liens correspondnat aux recettes proposées
    premiers_liens = [lien for lien in liens[:n]]

    dico_recettes = {}
    dico_infos = {}
    print("Obtention des informations...")
    for i in range(len(premiers_liens)):
        lien = premiers_liens[i]  # on prend le i ème lien de la liste de liens
        browser.get(lien)
        time.sleep(3)
        note = browser.find_element(By.CSS_SELECTOR, "span.recipe-header__rating-text")
        note = note.text
        nb_personnes = browser.find_element(By.CSS_SELECTOR, "input.recipe-ingredients__qt-counter__value.title-5")
        nb_personnes = nb_personnes.get_attribute("value")
        temps = browser.find_element(By.CSS_SELECTOR, "div.recipe-primary__item>span")
        temps = temps.text
        liste_ingredients = {}
        ingredients = browser.find_elements(By.CSS_SELECTOR, "div.card-ingredient")
        for ingredient in ingredients:
            ingr_nom = ingredient.get_attribute("data-name")
            try:
                quantite = ingredient.find_element(By.CSS_SELECTOR, "span.count").text
            
            except:
                quantite = None  #si la quantité n'est pas indiquée, par exemple pour le sel ou le poivre

            try:
                unite = ingredient.find_element(By.CSS_SELECTOR, "span.unit").text
            
            except:
                unite = None #s'il n'y a pas d'unité, pour les fruits ou légumes par exemple

            elements = {"quantité": quantite, "unité": unite}
            liste_ingredients[ingr_nom] = elements

            dico_recettes[premieres_recettes[i]] = liste_ingredients

        elements_bis = {"nombre de personnes": nb_personnes, "temps": temps, "lien": lien, "note": note}
        dico_infos[premieres_recettes[i]] = elements_bis
    print("Recettes trouvées!")
    return dico_recettes, dico_infos

if __name__=="__main__":
    resultat = scraper("carotte", "courgette", 1)
    print(resultat)
