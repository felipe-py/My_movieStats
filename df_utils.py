import pandas as pd
import traceback
import requests


# Create the file that going to be store the complete info about the watched movies
def create_newest_df(path, columns):
    '''
    :param path: The path of the csv file imported from letterboxd (with basic information)
    :param columns: The basic columns of the csv file imported from letterboxd
    :return: The dataframe containing the newer csv file or the new file if none exists
    '''
    if not path.exists():
        file = pd.DataFrame(columns=columns)
        file.to_csv(path, index=False)
        print("File created")
        return file
    else:
        return pd.read_csv(path)


# Access and read the data in the dataframes
def read_dataframes(letterboxd_data, updated_letterboxd_data):
    '''
    :param letterboxd_data: The path of the csv file imported from letterboxd (with basic information)
    :param updated_letterboxd_data: The path of the csv with the full updated letterboxd data
    :return: The basic and updated letterboxd dataframes
    '''
    df = pd.read_csv(letterboxd_data, sep=",")
    newest_df = create_newest_df(updated_letterboxd_data, df.columns)
    return df, newest_df


# Save new information to the dataframe
def save_dataframe(dataframe, path_file):
    '''
    :param dataframe: The dataframe to save
    :param path_file: The path of the file to save the dataframe to save
    :return: None
    '''
    dataframe.to_csv(path_file, index=False)


# Change the incompatible movie names between the letterboxd data and the omdbAPI
def rectify_movie_names(dataframe, path_file, movie_names):
    '''
    :param dataframe: The dataframe to edit
    :param path_file: The path file of the dataframe to edit
    :param movie_names: A dict with the indices (key) and movie names (values), that going to be post on df
    :return: None
    '''
    for indice in movie_names:
        dataframe.at[indice, "Name"] = movie_names[indice]

    save_dataframe(dataframe, path_file)


# Responsible to find the new movies in the df from letterboxd that don't are present in the full info dataframe
def filter_new_movies(new_df, full_df):
    '''
    :param new_df: The last dataframe downloaded from letterboxd
    :param full_df: The dataframe that already exists, with the full information
    :return: The new movies to put in the full dataframe
    '''
    df_to_process = new_df[~new_df['Name'].isin(full_df['Name'])]
    return df_to_process


# Make a verification if the movie name in dataframe is going to be found in the omdb api correctly
def verify_movies_to_search(BASE_URL, df_to_process):
    '''
    :param BASE_URL: The URL of omdb API
    :param df_to_process: The movies that have been downloaded
    :return: NaN
    '''
    if df_to_process.empty:
        print("There are no new movies to process. Exiting.")

    else:
        for i, row in df_to_process.iterrows():
            params = {"apikey": "77055a01", "t": row["Name"], "y": row["Year"]}
            try:
                response = requests.get(BASE_URL, params=params)
                data = response.json()

                if "Title" in data and row["Name"].lower() == data["Title"].lower():
                    print(f"Filme encontrado {i}: {row['Name']}")
                else:
                    print(f"\n ******* Título não corresponde ou não encontrado: {row['Name']} != {data.get('Title', 'N/A')} ******* \n")
            except Exception as e:
                print(f"Erro no índice {i}: {e}")
                print("Traceback:")
                traceback.print_exc()


# Add new lines to the full dataframe
def add_new_info_df(newest_df, new_info, row):
    '''
    :param newest_df: The dataframe with all information
    :param new_info: The new information that has to be add on the dataframe (item)
    :param row: To indicate the movie name on the success message
    :return: NaN
    '''
    newest_df = pd.concat([newest_df, pd.DataFrame([new_info])], ignore_index=False)
    print(f"Informações adicionadas com sucesso para o filme: {row['Name']}")


# Search the information of the new watched movies, and add this info in the full dataframe
def search_movie_information(df_to_process, BASE_URL, newest_df, path_newest_df):
    '''
    :param df_to_process: The new movies downloaded from letterboxd
    :param BASE_URL: The URL of omdb API
    :param newest_df: The dataframe with all information
    :param path_newest_df: The path of the dataframe with all information
    :return: NaN
    '''
    if df_to_process.empty:
        print("There are no new movies to process. Exiting.")
    else:
        for i, row in df_to_process.iterrows():
            params = {"apikey": "77055a01", "t": row["Name"], "y": row["Year"]}
            try:
                response = requests.get(BASE_URL, params=params)
                data = response.json()

                print(f"Processando filme {i}: {row['Name']}")

                # Verificando se o título retornado pela API corresponde
                if "Title" in data and row["Name"].lower() == data["Title"].lower():
                    new_info = {
                        "Name": row.get("Name", ""),
                        "Year": row.get("Year", ""),
                        "Letterboxd URI": row.get("Letterboxd URI", ""),
                        "Rating": row.get("Rating", ""),
                        "Watched Date": row.get("Watched Date", ""),
                        "Runtime": data.get("Runtime", ""),
                        "Genre": data.get("Genre", ""),
                        "Director": data.get("Director", ""),
                        "Writer": data.get("Writer", ""),
                        "Actors": data.get("Actors", ""),
                        "Language": data.get("Language", ""),
                        "Country": data.get("Country", ""),
                        "Poster": data.get("Poster", "")
                    }
                    add_new_info_df(newest_df, new_info, row)
                else:
                    print(
                        f"\n ******* Título não corresponde ou não encontrado: {row['Name']} != {data.get('Title', 'N/A')} ******* \n")
            except Exception as e:
                print(f"Erro no índice {i}: {e}")
                print("Traceback:")
                traceback.print_exc()
    save_dataframe(newest_df, path_newest_df)

