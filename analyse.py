
import pandas as pd
import matplotlib.pyplot as plt


#Done (comment à faire)
def extraire_top_k_hashtags(k, df):
    tous_les_hashtags = [hashtag for liste_hashtags in df['hashtags'] for hashtag in liste_hashtags]

    # Utiliser value_counts pour compter le nombre d'occurrences de chaque hashtag
    top_hashtags = pd.Series(tous_les_hashtags).value_counts()

    top_k_hashtags = top_hashtags.head(k)

    
    plt.pie(top_k_hashtags, labels=top_k_hashtags.index, autopct='%1.1f%%', startangle=90)
    plt.axis('equal')  # Assurer que le diagramme est un cercle

    # Afficher le titre
    plt.title(f"Top {k} Hashtags")

    # Sauvegarder le diagramme comme une image
    plt.savefig("images/topkhashtag.png")

    return "images/topkhashtag.png"
   

#Done (comment à faire)
def top_k_max_indices(k, df):
    top_users = df.groupby('tweet_id')['retweet_count'].sum()

    # Utiliser sort_values pour trier les utilisateurs en fonction du total des retweets
    top_users_sorted = top_users.sort_values(ascending=False)

    top_k_users = top_users_sorted.head(k)
    plt.pie(top_k_users, labels=top_k_users.index, autopct='%1.1f%%', startangle=90)
    plt.axis('equal')  # Assurer que le diagramme est un cercle

    # Afficher le titre
    plt.title(f"Top {k} users")

    # Sauvegarder le diagramme comme une image
    plt.savefig("images/topkusers.png")

    return "images/topkusers.png"

    


def top_k_utilisateur_mentionnes(k, df):
    df_exploded_mentions = df.explode('mentions')

    # Utiliser value_counts pour compter le nombre d'occurrences de chaque utilisateur mentionné
    top_mentions = df_exploded_mentions['mentions'].value_counts()

    # Spécifier le Top K des utilisateurs mentionnés que vous souhaitez obtenir (par exemple, les 5 premiers)
    top_k_mentions = top_mentions.head(k)
    if top_k_mentions.empty:
        return "Pas de résultats (pensez à vérifier vos inputs)"

    # Créer un histogramme pour les utilisateurs mentionnés
    plt.figure(figsize=(10, 6))
    top_k_mentions.plot(kind='bar', color='skyblue')
    plt.xlabel('Utilisateurs')
    plt.ylabel('Nombre de mentions')
    plt.title(f"Top {k} Mentions")

    # Sauvegarder le diagramme comme une image
    plt.tight_layout()
    plt.savefig("images/topkmentions_histogram.png")

    return "images/topkmentions_histogram.png"

#Done (comment à faire)
def top_k_topics(k, df):
    df_exploded_topics = df.explode('liste_des_sujets')

    # Utiliser value_counts pour compter le nombre d'occurrences de chaque sujet
    top_topics = df_exploded_topics['liste_des_sujets'].value_counts()

    # Spécifier le Top K des sujets que vous souhaitez obtenir (par exemple, les 5 premiers)
    top_k_topics = top_topics.head(k)
    if top_k_topics.empty:
        return "Pas de résultats (pensez à vérifier vos inputs)"

    # Créer un diagramme en secteurs (pie chart) pour les sujets
    plt.figure(figsize=(8, 8))
    plt.pie(top_k_topics, labels=top_k_topics.index, autopct='%1.1f%%', startangle=90)
    plt.axis('equal')  # Assurer que le diagramme est un cercle
    plt.title(f"Top {k} Topics")

    # Sauvegarder le diagramme comme une image
    plt.savefig("images/topktopics_pie.png")

    return "images/topktopics_pie.png"

#Done (comment à faire)
def nb_publi_utilisateur(df):
    # Compter le nombre de tweets par utilisateur
    tweets_par_utilisateur = df.groupby('tweet_id')['tweet_text'].count()
    tweets_par_utilisateur = tweets_par_utilisateur.head(25)
    table_data = [[index, value] for index, value in tweets_par_utilisateur.items()]


    table = plt.table(cellText=table_data, colLabels=['Utilisateur', 'Nombre de Tweets'], loc='center')

    plt.axis("off")
    plt.savefig('images/tableau_dataframe_en_image.png')


    return 'images/tableau_dataframe_en_image.png'

#Done (comment à faire)
def nb_publi_hashtags(df):
    df_exploded_hashtags = df.explode('hashtags')
    publications_par_hashtag = df_exploded_hashtags['hashtags'].value_counts()
    publi_hash = publications_par_hashtag.head(25)  # Update to match the number of top hashtags you want

    if publi_hash.empty:
        return "Pas de résultats (pensez à vérifier vos inputs)"
    
    plt.figure(figsize=(8, 6))  # Define figure size
    plt.bar(publi_hash.index, publi_hash.values)  # Create a bar chart for hashtags and their counts
    plt.xlabel('Hashtags')
    plt.ylabel('Nombre de Publications')
    plt.title('Nombre de Publications par Hashtags')
    plt.xticks(rotation=90)  # Rotate x-axis labels for better readability
    plt.tight_layout()

    plt.savefig('images/bar_chart_hashtags.png')  # Save the bar chart as an image

    return 'images/bar_chart_hashtags.png'


#Done (comment à faire)
def nb_publi_topics(df):

    df_exploded_topics = df.explode('liste_des_sujets')

    # Utiliser value_counts pour compter le nombre d'occurrences de chaque hashtag
    publications_par_topic = df_exploded_topics['liste_des_sujets'].value_counts()
    publi_topic = publications_par_topic.head()
    if publi_topic.empty:
        return "Pas de resultats (pensez à vérifier vos inputs)"
    result_string = f"Nombre de publications par topic :\n{publi_topic.to_string()}"
    return result_string

#Done (comment à faire)
def liste_tweets_utilisateur(df, utilisateur_id):
    tweets_utilisateur_specifique = df[df['tweet_id'] == utilisateur_id]
    if tweets_utilisateur_specifique.empty:
        return "Pas de resultats (pensez à vérifier vos inputs)"
    return tweets_utilisateur_specifique

#Done (comment à faire)
def liste_tweets_mention_utilisateur(df, pseudo_utilisateur):
    tweets_mentionnant_utilisateur = df[df["mentions"].apply(lambda mentions: pseudo_utilisateur in mentions)]
    if tweets_mentionnant_utilisateur.empty:
        return "Pas de resultats (pensez à vérifier vos inputs)"
    return tweets_mentionnant_utilisateur

#Done (comment à faire)
def utilisateur_with_hash(df, hashtag):
    user = df[df["hashtags"].apply(lambda hashtags: hashtag in hashtags)]
    if user.empty:
        return "Pas de resultats (pensez à vérifier vos inputs)"
    return user["tweet_id"]

#Done (comment à faire)
def utilisateur_with_mention(df, mention):
    user = df[df["mentions"].apply(lambda mentions: mention in mentions)]
    if user.empty:
        return "Pas de resultats (pensez à vérifier vos inputs)"
    return user["tweet_id"]
