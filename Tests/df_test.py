import unittest
import pandas as pd
from df_stats_utils import *
from pathlib import Path

script_dir = Path(__file__).parent 

p = script_dir / "Data_Test" / "DiaryTest.csv"

class MyTestCase(unittest.TestCase):
    def setUp(self):
        self.df = pd.read_csv(p)

    def test_total_minutes_watched(self):
        total_time = total_minutes_watched(self.df)
        self.assertEqual(total_time, 22.2)

    def test_rating_stats(self):
        r_stats = rating_stats(self.df)
        self.assertEqual("{:.2f} - {:.2f}".format(r_stats[0], r_stats[1]), "3.18 - 0.75")

    def test_year_stats(self):
        y_stats = year_stats(self.df)
        self.assertEqual("{:.2f} - {:.2f}".format(y_stats[0], y_stats[1]), "2020.64 - 4.34")

    def test_total_movies_watched(self):
        self.assertEqual(total_movies_watched(self.df), 11)

    def test_total_movies_watched_per_year(self):  # Most common
        info = movies_watched_per_year(self.df)
        self.assertEqual([info[0][0], info[0][1], info[1][0], info[1][1]], ['2023', 8, '2022', 3])

    def test_year_more_watched_KEYS(self):
        info = year_more_watched(self.df)
        respostas = [2022,2023,2009,2016]
        for i, chave in enumerate(info):
            self.assertEqual(chave, respostas[i])

    def test_year_more_watched_VALUES_QUANTITY(self):
        info = year_more_watched(self.df)
        respostas = [5,4,1,1]
        for i,chave in enumerate(info):
            self.assertEqual(info[chave][0], respostas[i])

    def test_year_more_watched_VALUES_GRADE(self):
        info = year_more_watched(self.df)
        respostas = [3.1,3.25,3.0,3.5]
        for i,chave in enumerate(info):
            self.assertEqual(info[chave][1], respostas[i])

    def test_count_topics_GENRE(self):
        count = count_topics('Genre', self.df)
        respostas = {'Action': 7,
                     'Adventure': 6,
                     'Comedy': 4,
                     'Fantasy': 3,
                     'Drama': 3,
                     'Thriller': 3,
                     'Horror': 2,
                     'Sci-Fi': 2,
                     'Animation': 1}

        for chave in count:
            self.assertEqual(respostas[chave], count[chave])

    def test_count_topics_DIRECTOR(self):
        count = count_topics('Director', self.df)
        respostas = {"Daniel Espinosa": 1,
                    "Jaume Collet-Serra": 1,
                    "Kevin Hooks": 1,
                    "Brad Turner": 1,
                    "Gerard Johnstone": 1,
                    "David F. Sandberg": 1,
                    "Andy Muschietti": 1,
                    "Matt Ross": 1,
                    "Joaquim Dos Santos": 1,
                    "Kemp Powers": 1,
                    "Justin K. Thompson": 1,
                    "Angel Manuel Soto": 1,
                    "David Leitch": 1,
                    "Marc Forster": 1}

        for chave in count:
            self.assertEqual(respostas[chave], count[chave])

    def test_cal_mean_GENRE(self):
        mean = cal_mean(self.df, "Genre")
        repostas = {'Action': 3.142857142857143,
                    'Adventure': 3.0,
                    'Horror': 2.0,
                    'Fantasy': 3.1666666666666665,
                    'Drama': 3.6666666666666665,
                    'Thriller': 3.0,
                    'Sci-Fi': 2.5,
                    'Comedy': 3.75,
                    'Animation': 3.5}

        for chave in mean:
            self.assertEqual(mean[chave], repostas[chave])

    def test_separate_topics_and_most_watched_GENRE(self):
        info = separate_topic_and_most_wathed("Genre", self.df)
        respostas = {'Action': [7, 3.142857142857143],
                     'Adventure': [6, 3.0],
                     'Comedy': [4, 3.75],
                     'Fantasy': [3, 3.1666666666666665],
                     'Drama': [3, 3.6666666666666665]
                     }

        for chave in info:
            self.assertEqual(respostas[chave], info[chave])

    def test_format_dict_by_rating_GENRE(self):
        info = format_dict_by_rating("Genre", self.df)
        respostas = {'Action': [7, 3.142857142857143],
                     'Adventure': [6, 3.0],
                     'Comedy': [4, 3.75],
                     'Fantasy': [3, 3.1666666666666665],
                     'Drama': [3, 3.6666666666666665],
                     'Thriller': [3, 3.0],
                     'Horror': [2, 2.0],
                     'Sci-Fi': [2, 2.5],
                     'Animation': [1, 3.5]
                     }

        for chave in info:
            self.assertEqual(respostas[chave], info[chave])

    def test_separate_movie_by_decade(self):
        info = separate_movie_by_decade(self.df)
        respostas = {'2009-2010': None,
                     '2011-2020': None,
                     '2021-2023': None}

        for chave in info:
            self.assertEqual(respostas[chave], info[chave])

    def test_decades_mean(self):
        info = decades_mean(self.df)
        respostas = {'2009-2010': 3.0,
                     '2011-2020': 3.5,
                     '2021-2023': 3.1666666666666665}

        for chave in info:
            self.assertEqual(respostas[chave], info[chave])

if __name__ == '__main__':
    unittest.main()
