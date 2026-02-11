import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class AnimeRecommender:

    def __init__(self, dataset_path: str):
        self.df = pd.read_csv(dataset_path)
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = self.vectorizer.fit_transform(self.df['genre'])
        self.similarity_matrix = cosine_similarity(self.tfidf_matrix)

    def recommend(self, anime_title: str, top_n: int = 5):
        idx = self.df[self.df['title'] == anime_title].index[0]
        scores = list(enumerate(self.similarity_matrix[idx]))
        scores = sorted(scores, key=lambda x: x[1], reverse=True)
        scores = scores[1: top_n + 1]
        anime_indices = [i[0] for i in scores]
        return self.df['title'].iloc[anime_indices].tolist()
