Python pour la Data Science
*Projet de programmation réalisé dans le cadre du cours Python pour la Data Science de 2e année*

Vous arrive-t-il d'ouvrir le frigo et de voir les quelques aliments qu'il serait temps d'utiliser mais, faute d'inspiration, vous n'arrivez pas à utiliser?  
Alors ce projet est fait pour vous!  
L'objectif est de vous proposer des recettes vous permettant d'utiliser les ingrédients qui traînent dans votre frigo plutôt que des les gâcher. Le programme vous renverra la recette vous permettant d'utiliser ces ingrédients la moins calorique!

## Afin de faire fonctionner le programme il suffit d'exécuter le code contenu dans le fichier main.ipynb

# Etape 1 - Obtention des données sur les calories

- **Données Ciqual de l'ANSES** obtenues sur data.gouv.
Nous avons importé la bases de données concernant la composition nutritionnelle de plus de 3000 aliments. Les informations apportées par cette base de données concernent par exemple l'apport calorique, en fibre, sucres, sel ou encore l'apport en différentes vitamines par 100 grammes d'aliment.

L'import et le nettoyage de ces données se fait à l'aide du module lecture_ciqual.py. Ce module contient la fonction lecture_excel() renvoyant trois dataframes df_calories, df_svm et df :

- df : Contient les données des ingrédients uniquement : les plats composés tels que salades composées, crudités, soupes, pizzas, tartes et sandwichs ont été supprimés. Seules les variables quantitatives suivantes ont été conservées : Calories, Protéines et Glucides.

- df_svm : Obtenu après supression des valeurs manquantes et conversion des variables quantitatives en numérique. Ce dataframe permettra d'effectuer les statistiques descriptives.

- df_calories : Restriction de df aux deux colonnes Nom et Calories, ce dataframe permettra de calculer le nombre de calories d'une recette.

Le notebook données.ipynb présente des statistiques descriptives en faisant appel à la fonction lecture_excel du module lecture_ciqual.py. Les principaux résultats obtenus sont les suivants :

- Les groupes ayant le plus d'ingrédients sont 'Viandes, Œufs, Poissons Et Assimilés' et 'Fruits, Légumes, Légumineuses Et Oléagineux'.

- Dans chaque catégorie d'aliments, on observe une plage assez large de valeurs pour les calories.

- Les catégories qui sont en moyenne les plus caloriques sont, sans grande surprise, les matières grasses, huiles & graisses végétales, suivies par d'autres graisses, les graines et les chocolats. Les catégories les moins caloriques en moyenne sont les fruits, les légumes et les mollusques.

- Les produits céréaliers et les produits sucrés sont des catégories d'ingrédients riches en glucides.

- Les viandes, œufs et poissons ont davantage de protéines.


# Etape 2: Scraping 

- **Scraping sur Marmiton**.
Nous avons comparé les sites de recettes français les plus importants afin de choisir le mieux adapté à notre projet. 
Nous avons donc étudié la structure de Marmiton, Cuisine AZ et 750g.
    Cuisine AZ avait comme avantage de monter à la fois la note, le temps nécessaire, la difficulté, le niveau de prix et les ingrédients nécessaires sur la page de recherche - donc sans avoir à cliquer sur la recette. L'inconvénient de ce site est qu'il semble que lorsque l'on met deux ingrédients dans la barre de recherche, on ne nous propose que des recettes dont le nom contient les deux ingrédients. Cela limite les possibilités; si on cherche carottes+aubergines on ne verra pas la recette de lasagnes aux aubergines même si celle-ci contient des carottes...


Dans le dossier scraper se trouvent deux fichiers:
    - installation_chrome.ipynb qu'il faut exécuter afin d'installer Chrome ainsi que le webdriver (Ce code est également dans le main où vous pourrez l'exécuter directement lors de l'utilisation du programme)
    - scraper_marmiton_selenium.py qui contient le scraper
        - Ce scraper prend en argument deux ingrédients proposés par l'utilisateur ainsi qu'un entier naturel n. Cet entier représente le nombre de recettes étudiées; ainsi plus n est grand, plus le programme étudiera de recettes et donc plus l'utilisateur aura de chance d'obtenir une recette peu caloriques, mais également plus l'exécution sera longue.

Un des premiers obstacles a été les cookies. Le site propose des les accepter ou bien de s'abonner. Le programme que nous avons réalisé cherche les cookies et les accepte s'il les trouve. (Il se peut que le pop up des cookies n'apparaisse pas si l'utilisateur les a récemment acceptées sur son ordinateur)

Un deuxième problème a été l'utilisation de pkg_ressources. Ce package n'est, depuis peu de temps, plus d'actualité. Or c'est ce que nous utilisions à l'origine dans la fonction install_packages qui permet d'importer tous les packages nécessaires si ce n'est pas déjà fait, le code a donc cessé de fonctionner du jour au lendemain. Nous avons donc du trouver une solution et avons choisi d'utiliser subprocess, sys, et distributions de importlib.metdata.


# Etape 3: obtention de la recette

Une fois les ingrédients renseignés par l'utilisateur, il reste encore beaucoup de travail.

**Conversion des unités**

La fichier conversions contient les éléments nécessaires pour convertir les quantités données par Marmiton
en grammes. En effet certains ingrédients peuvent être donnés dans des unités telles que 'pincées' ou 'mL'. Ceci est problématique car dans la base de données Ciqual, les calories sont données pour 100g.

C'est la fonction conversion, qui prend en argument un ingrédient, son unité et la quantité correspondante qui se charge de la conversion et renvoie le nom de l'ingrédients, son unité qui devrait alors être 'g' et la quantité correspondante.

Ce fichier contient également un dictionnaire 'poids_moyens' contient le poids moyen de nombreux fruits et légumes. Pour ce type d'ingrédients, les recettes Marmiton n'ont souvent pas d'unité. En effet on verra plutôt une recette qui demande '1 aubergine' plutôt que 'x grammes d'aubergine'. Certes ce dictionnaire est très approximatif mais il reste nécessaire pour calculer le nombre de calories.

Nous avons rencontré beaucoup de difficultés dans cette partie car de nombreuses unités de mesure en volume existent (tasse, cuillère à soupe, pincée, mL) et la conversion en grammes dépend de la masse volumique de l'ingrédient en question.

**Recherche de l'ingrédient le plus proche**

Les noms des ingrédients données par Marmiton et ceux donnés par la table Ciqual ne sont pas forcément exactement les mêmes. On trouvera par exemple sur Marmiton 'figue' ou 'betterave' tandis que dans la table Ciqual on ne trouvera que 'figue, crue' ou 'betterave, cuite, épluchée'. IL ne suffit pas seulement de supprimer le texte qui se trouve après la virgule pour retrouver la dénomination de Marmiton puisque parfois le nom de l'ingrédient se trouve parfois au milieu du nom donné par la base de données.

Afin de pouvoir trouver le nombre de calories correspondant à un ingrédient, même s'il n'existe pas exactement sous la même forme que sur Marmiton, on utilise la fonction ingredient_le_plus_proche du fichier ingredient_fuzzy.py qui prend en argument le nom d'un ingrédient et qui renvoie le nom de plus proche dans la base de données ainsi qu'une note entre 0 et 100. Plus cette note est proche de 100, plus le nom de la base de données trouvé est proche du nom donné par Marmiton.

Le package utilisé est rapidfuzz. C'est pour nous la solutions la plus rapide et qui ne demande aucun téléchargement.

**Calcul des calories**

Le fichier calcul_calories.py contient plusieurs fonctions.

- calcul_calories prend en argument un ingrédient et son poids en grammes et renvoie e nombre de calories correspondant au poids donné.

Le seuil d'acceptation choisi pour l'approximation du nom de l'ingrédient donné par ingredient_le_plus_proche est un score de 7O. En effet un score supérieur à 80 est considéré comme une bonne correspondance (la différence entre les deux chaînes de caractère pouvant être une faute de frappe par exemple), et une note entre 60 et 80 est considéré comme étant une moins bonne approximation mais tout de même acceptable.
Plus le score est élevé, plus le nom proposé est fidèle au nom de l'ingrédient donné par Marmiton. Cependant nous voulons pouvoir calculer les calories pour un grand nombre de recettes. Nous choisissons donc 70 comme seuil afin de ne pas être trop limités par le nom des ingrédients tout en gardant un résultat cohérent.
Lors de tests effectués, certains noms renvoyés avaient un score entre 70 et 80 et correspondaient tout à fait à l'ingrédient donné par Marmiton, ce qui conforte notre choix d'accepter des scores inférieurs à 80.

Si le score est inférieur à 70, le nombre de calories est mis à 0 pour ne pas empêcher le calcul des calories pour la recette dans sa globalité. Un message est renvoyé à l'utilisateur pour le prévenir que l'ingrédient n'est pas dans la base de données.
Si ce message apparaît cela veut dire qu'une base de données plus importante serait nécessaire.

- calcul_calories_recette prend en argument une recette, i.e. un dictionnaire, et calcule le nombre de calories pour la recette en faisant appel à calcul_calories.

Malheureusement la base de données Ciqual n'est pas parfaite et pour certains ingrédients, tels que le mascarpone ou le sucre blanc, les calories ne sont pas renseignées. N'ayant pas trouvé de meilleure base de données ou d'une autre base de données fiable pour compléter, nous avons créé un dictionnaire calories_moyennes qui contient les calories trouvées en moyenne dans 100g de l'aliment en question. Ce dictionnaire a été rempli au fur et à mesure selon les besoins lors des tests que nous avons effectués. Nous savons donc bien qu'il manque des données mais il est difficile de renseigner les calories de tous les ingrédients vu la quantité d'ingrédients différents qui existent.
Une amélioration des données à disposition est donc une piste d'amélioration pour le projet.


# Etape 4: Proposition de recette

La fonction proposition contenue dans main.ipynb permet de mettre tous les éléments précédents ensemble afin de renvoyer la recette la moins calorique à l'utilisateur qui aura renseigné le nom de deux ingrédients et de n.

proposition renvoie à l'utilisateur la moins calorique des n premières recettes proposées par Marmiton lors de la recherche ingredient1+ingredient2, le nombre de calories par personnes, la note, le temps de préparation ou encore le lien d'accès à la page Marmiton de la recette.

Exemple de retour :

<div align="center">
  <img src="image.png"><br>
</div>

# Améliorations possibles

- Le résultat pourrait être amélioré en ayant une base de données encore plus large que celle créée par Ciqual, qui contiendrait les calories correspondant à tous les ingrédients possibles afin de ne pas rencontrer de problèmes lors du calcul des calories et pour obtenir le résultat le plus fiable possible.

- Une amélioration possible pourrait également être de laisser l'utilisateur choisir une fourchette de nombre de calories plutôt que de proposer le nombre de calories. Cela voudrait dire qu'il faudrait étudier un grand nombre de recettes afin d'améliorer les chances de trouver une recette dans cette fourchette. L'utilisateur pourrait aussi choisir d'autres critères tels que la note ou le temps de préparation.

- Notre travail peut être adapté à d'autres calculs; nous aurions pu calculer l'apport en protéines ou en glucides par exemple.

# Etape 5: (Modélisation) Comment expliquer la popularité d'une recette ?

La partie modélisation est résumée dans le notebook modelisation.ipynb. Le but est d'expliquer la popularité d'une recette, popularité donnée par le nombre de commentaires. Ainsi, nous avons effectué une régression linéaire avec la variable Commentaires pour variable dépendante. Pour inclure les variables catégorielles dans la régression, nous avons utilisé le One-hot encoding.

Pour choisir les variables explicatives, nous avons étudié la corrélation entre les variables : Commentaires, Prix, Difficulte, Nombre_ingr (Nombre d'ingrédients), Minutes (temps de préparation en minutes) et Succès (1 si la note est supérieure à la note médiane). 

Nous observons que la variable Commentaires est négativement corrélée à la difficulté et positivement corrélée au temps de préparation et au succès. Nous régressons Commentaires sur Difficulte, Minutes et Succes.

Les valeurs de Commentaires étant étendues, nous passons à un modèle Log-niveau afin de garantir l'homoscédasticité. La relation entre log(Commentaires) et Minutes semble plutôt quadratique ce qui nous a conduit à inclure un terme quadratique dans le modèle.

Finalement, seulement 14% de la variance est expliquée, le modèle a un faible pouvoir prédictif.

Interprétation des coefficients :

- La réussite d'une recette est associée, en moyenne, à une hausse de 62% des commentaires

- Une recette de difficulé moyenne est associée, en moyenne, à une baisse de 52% des commentaires par rapport à une recette facile

Les recettes plus faciles avec des notes plus élevées sont associées à des recettes plus populaires. Ainsi, une amélioration possible serait de tenir compte du niveau de difficulté et de la note de la recette lors de la sélection des recettes à proposer aux utilisateurs.


# Conclusion

Notre travail est améliorable sur plusieurs aspects, notamment quant aux données utilisées. AInsi le programme ne fonctionne pas avec tous les ingrédients, i.e. il n'est pas capable de calculer les calories venant de certains ingrédients.
Ainsi il faut être vigilant sur le nombre de calories renvoyées.

Cependant le code fonctionne pour de nombreux ingrédients, notamment les ingrédients les plus classiques que l'utilisateur est susceptible d'avoir à la maison. Malgré un manque de précision qui peut exister à cause de l'insuffisance de données, le résultat renvoyé reste une bonne approximation pour l'utilisateur.

Le code marche mieux avec des recettes salées que sucrées (celles-ci contenant davantage d'ingrédients non compris dans la table Ciqual, tels que la cassonade ou la gélatine en feuilles par exemple)
