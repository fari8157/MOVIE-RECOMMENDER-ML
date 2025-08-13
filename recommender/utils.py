import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset once when server starts
ratings = pd.read_csv("recommender/data/u.data", sep="\t", names=["userId", "movieId", "rating", "timestamp"])
movies = pd.read_csv("recommender/data/u.item", sep="|", encoding="latin-1", usecols=[0, 1], names=["movieId", "title"])

df = pd.merge(ratings, movies, on="movieId")
movie_matrix = df.pivot_table(index='userId', columns='title', values='rating').fillna(0)

cosine_sim = cosine_similarity(movie_matrix.T)
movie_index = pd.Series(range(len(movie_matrix.columns)), index=movie_matrix.columns)

def recommend(movie_name, top_n=5):
    if movie_name not in movie_index:
        return []
    idx = movie_index[movie_name]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    top_movies = [movie_matrix.columns[i[0]] for i in sim_scores[1:top_n+1]]
    return top_movies

def get_all_movies():
    return sorted(movie_matrix.columns.tolist())
