import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


def research_plus_proche(mot_cible):
    """
    Les mots utilisés pour décrire le nom des ingrédients ne sont pas forcément ceux utilisé dans
    la base de données Ciqual.
    Une recette demandera par exemple une pomme tandis que la base de données ne contiendra que
    pomme Gala, pomme Golden...
    Ainsi, on ne trouvera pas forcément le mot exact que l'on cherche dans la table. Ceci est
    problématique car cela laisserait croire qu'il n'est pas possible de calculer le nombre de
    calories. C'est portant possible en s'adaptant à la base de données.
    La fonction suivante permet de trouver dans la table le nom d'ingrédient qui correspond le
    mieux à celui donné par la recette.

    """
    # initialisation du modèle de transformation des ingredients
    model = SentenceTransformer('paraphrase-MiniLM-L6-v2')
    
    # Dataset
    data = pd.read_excel("Table Ciqual 2020_FR_2020 07 07.xls")
    
    # Embeddings pour le dataset
    data['embedding'] = data['alim_nom_fr'].apply(lambda x: model.encode(x))
    
    # encodage du mot cible pour le modèle
    embedding_cible = model.encode(mot_cible)
    
    # Calcul de similarite cosinus
    data['similarity'] = data['embedding'].apply(lambda x: cosine_similarity([embedding_cible], [x]).item())
    meilleur_match = data.loc[data['similarity'].idxmax()]
    
    print(meilleur_match['alim_nom_fr'], meilleur_match['similarity'])