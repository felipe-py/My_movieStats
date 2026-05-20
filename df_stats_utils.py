import pandas as pd
from collections import Counter


# Calculate the total time wasted with movies (TESTADA)
def total_minutes_watched(newest_df):
    '''
    :param newest_df: The dataframe with information
    :return: The total time in hours
    '''
    runtimes = newest_df['Runtime'].dropna()
    runtimes = runtimes[runtimes != "N/A"]
    runtimes = runtimes.str.extract(r'(\d+)').astype(float)
    total_minutes = runtimes.sum().values[0]

    return total_minutes / 60


### A group of function to return basic information about rating, year and total movies in the dataframe ###  (TESTADA**)
### MODE METHOD HAS REMOVE UNTIL ADDEPTED TEST AREN'T READY
def rating_stats(newest_df):
    return newest_df["Rating"].mean(), newest_df["Rating"].std()


def year_stats(newest_df):
    return newest_df["Year"].mean(), newest_df["Year"].std()


def total_movies_watched(newest_df):
    return len(newest_df)


# Calculate the number of movies watched in a year   (TESTADA)
def movies_watched_per_year(newest_df):
    '''
    :param newest_df: The dataframe with information
    :return: The top years with more logged films
    '''
    aux = newest_df["Watched Date"].tolist()  # Put all watched date inside a list
    years = []

    for i in range(len(aux)):
        years.append(aux[i][:4])  # Put only the year int the date camp in the new list

    w_counter = Counter(years)  # Count the number of times that a year appears

    return w_counter.most_common(len(w_counter))


# Calculate the year with more watched movies    (TESTADA)
def year_more_watched(newest_df):
    '''
    :param newest_df: The dataframe with information
    :return: A dict with the number of movies and the mean rating of a determined year (key)
    '''
    years = newest_df["Year"].tolist()  # put all years on a list
    counter = Counter(years)

    geral_info = {}

    # Picking up the mean rating of the movie year
    for item in counter.most_common(len(counter)):
        geral_info[item[0]] = [item[1], newest_df[(newest_df["Year"] == item[0])]["Rating"].mean().round(2)]

    return geral_info


def count_topics(topic, newest_df):
    '''
    :param topic: The topic to count (Genre, Writer, Director, Actors, Country and Language)
    :param newest_df: The dataframe with information
    :return: A dict with the number of times that a topic appears
    '''
    contagem = newest_df[topic].dropna().str.split(', ').explode().value_counts().to_dict()
    
    return contagem


# Calculate the mean rating of a topic (Genre, Writer, Director, Actors, Country and Language)    (TESTADA)
def cal_mean(newest_df, topic):
    '''
    :param newest_df: The dataframe with information
    :param topic: The topic to calculate mean (Genre, Writer, Director, Actors, Country and Language)
    :return: A dict with the average rating by topic
    '''
    topic_rating_sum = {}
    topic_rating_count = {}

    for i in range(len(newest_df)):
        infos = newest_df.loc[i, topic]
        rating = newest_df.loc[i, "Rating"]

        if infos != "N/A" and pd.notna(infos):

            topic_list = infos.split(", ")
            for p in topic_list:

                if p not in topic_rating_sum:
                    topic_rating_sum[p] = 0
                    topic_rating_count[p] = 0
                topic_rating_sum[p] += rating
                topic_rating_count[p] += 1

    average_rating_by_topic = {
        elem: topic_rating_sum[elem] / topic_rating_count[elem]
        for elem in topic_rating_sum
    }

    return average_rating_by_topic


# Picking up the most common topics and the mean rating of them     (TESTADA)
def separate_topic_and_most_wathed(topic, newest_df):
    '''
    :param newest_df: The dataframe with information
    :param topic: The topic that's going to be calculated
    :return: A dict with the top five topics, the number of times that a topic appears and the mean rating
    '''

    topic_mean = cal_mean(newest_df, topic)
    return_dict = {}

    for i in count_topics(topic, newest_df).most_common(5):
        return_dict[i[0]] = [i[1], topic_mean[i[0]]]

    return return_dict


# Function to sort the dict of each topic (REVERSE=TRUE, to picking up top rating)
def sorted_dict_by_rating(dict_info):
    '''
    :param dict_info: A dict with topic and the mean ratings of them
    :return: The same dict sorted by rating, descending way
    '''
    return dict(sorted(dict_info.items(), key=lambda item: item[1][1], reverse=True))


# Function to create a dict with the topic and the mean rating, must be used with sorted_dict_by_rating function
def format_dict_by_rating(topic, newest_df):
    '''
    :param topic: The topic to formate
    :param newest_df: The dataframe with information
    :return: The dict with the topic, number of times that appears and the mean rating
    '''
    topic_mean = cal_mean(newest_df, topic)
    dict_topic = {}

    for i in count_topics(topic, newest_df).most_common():
        dict_topic[i[0]] = [i[1], topic_mean[i[0]]]

    return dict_topic


# Separate the years in the dataframe by decade
def separate_movie_by_decade(newest_df):
    '''
    :param newest_df: The dataframe with information
    :return: The decades of the movies
    '''
    decades = {}
    min_year = newest_df["Year"].min()
    max_year = newest_df["Year"].max()
    aux_min_year = min_year

    for i in range(min_year, max_year + 1):
        if i % 10 == 0:
            aux_max_year = i
            decades[f"{aux_min_year}-{aux_max_year}"] = None
            aux_min_year = i + 1

    decades[f"{aux_min_year}-{max_year}"] = None

    return decades


# VERSÃO CORRIGIDA da função para calcular a média da década (GEMINI PRO)
def decades_mean(newest_df):
    '''
    :param newest_df: The dataframe with information
    :return: A dict with the decade (Key) and the TRUE mean rating (Value)
    '''
    # 1. Pega os dicionários com as chaves de década.
    decades = separate_movie_by_decade(newest_df)

    for key in decades.keys():
        # 2. Extrai o ano de início e fim da chave do dicionário.
        start_year = int(key[:4])
        end_year = int(key[5:])

        # 3. Seleciona TODAS as linhas do DataFrame cujo ano esteja no intervalo da década.
        #    O método .between() é ideal e eficiente para isso.
        decade_df = newest_df[newest_df['Year'].between(start_year, end_year)]

        # 4. Calcula a média da coluna 'Rating' para o DataFrame da década inteira.
        #    Se o DataFrame da década estiver vazio, o resultado será NaN (Not a Number).
        mean_rating_of_decade = decade_df['Rating'].mean()
        
        # 5. Atribui o valor ao dicionário, tratando o caso de não haver filmes (NaN).
        if pd.notna(mean_rating_of_decade):
            decades[key] = mean_rating_of_decade
        else:
            decades[key] = 0 # Ou None, dependendo de como você quer tratar décadas vazias.

    return decades