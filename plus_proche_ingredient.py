import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import lecture_ciqual as l
df_calories, df_svm = l.lecture_excel()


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
    
    # Embeddings pour le dataset
    df_calories['embedding'] = df_calories['Nom'].apply(lambda x: model.encode(x))
    
    # encodage du mot cible pour le modèle
    embedding_cible = model.encode(mot_cible)
    
    # Calcul de similarite cosinus
    df_calories['similarity'] = df_calories['embedding'].apply(lambda x: cosine_similarity([embedding_cible], [x]).item())
    meilleur_match = df_calories.loc[df_calories['similarity'].idxmax()]
    
    print(meilleur_match['Nom'], meilleur_match['similarity'])


# Pour s'en convaincre
if __name__=="__main__":
    ingredient = input("ingrédient : ")
    resultat = research_plus_proche(ingredient)
    print(resultat)