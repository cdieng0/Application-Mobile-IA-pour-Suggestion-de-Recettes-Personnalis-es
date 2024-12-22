Python pour la Data Science
*Projet de programmation réalisé dans le cadre du cours Python pour la Data Science de 2e année*

Vous arrive-t-il d'ouvrir le frigo et de voir les quelques aliments qu'il serait temps d'utiliser mais, faute d'inspiration, vous n'arrivez pas à utiliser?  
Alors ce projet est fait pour vous!  
L'objectif est de vous proposer des recettes vous permettant d'utiliser les ingrédients qui traînent dans votre frigo plutôt que des les gâcher. Le programme vous renverra la recette vous permettant d'utiliser ces ingrédients la moins calorique!

# Etape 1 - Obtention des données

- **Données Ciqual de l'ANSES** obtenues sur data.gouv.
Nous avons importé la bases de données concernant la composition nutritionnelle de plus de 3000 aliments. Les informations apportées par cette base de données concernent par exemple l'apport calorique, en fibre, sucres, sel ou encore l'apport en différentes vitamines par 100 grammes d'aliment.





- **Scrapping sur Marmiton**.
Nous avons comparé les sites de recettes français les plus importants afin de choisir le mieux adapté à notre projet. 
Nous avons donc étudié la structure de Marmiton, Cuisine AZ et 750g.
    Cuisine AZ avait comme avantage de monter à la fois la note, le temps nécessaire, la difficulté, le niveau de prix et les ingrédients nécessaires sur la page de recherche - donc sans avoir à cliquer sur la recette. L'inconvénient de ce site est qu'il semble que lorsque l'on met deux ingrédients dans la barre de recherche, on ne nous propose que des recettes dont le nom contient les deux ingrédients. Cela limite les possibilités; si on cherche carottes+aubergines on ne verra pas la recette de lasagnes aux aubergines même si celle-ci contient des carottes...

Un des premiers obstacles a été les cookies. Le site propose des les accepter ou bien de s'abonner.



Dans le dossier scraper se trouvent deux fichiers:
    - installation_chrome.ipynb qu'il faut exécuter afin d'installer Chrome ainsi que le webdriver (Ce code est également dans le main où vous pourrez l'exécuter directement lors de l'utilisation du programme)
    - scraper_marmiton_selenium.py qui contient le scraper
        - Ce scraper prend en argument deux ingrédients proposés par l'utilisateur ainsi qu'un entier naturel n. Cet entier représente le nombre de recettes étudiées; ainsi plus n est grand, plus le programme étudiera de recettes et donc plus l'utilisateur aura de chance d'obtenir une recette peu caloriques, mais également plus l'exécution sera longue.

