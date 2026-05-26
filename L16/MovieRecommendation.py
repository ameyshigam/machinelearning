import pandas as pd
import re
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


data = pd.read_csv("movies.csv")

def clean_function(text):
    text = text.lower()
    text = text.replace("(", "").replace(")", "")
    text = re.sub(r'\d+', '', text)
    return text.strip()

data["clean_title"] = data["title"].apply(clean_function)
cv1 = CountVectorizer()
vector_user_title = cv1.fit_transform(data["clean_title"])

us_title = input("Enter title : ")
cl_title = clean_function(us_title)
vector_us_title = cv1.transform([cl_title])

cs1 = cosine_similarity(vector_user_title,vector_us_title)
cs1 = cs1.flatten()

movie_index = cs1.argmax()
chose_movie = data.iloc[movie_index]
# print(chose_movie)

genre_chosen = chose_movie["genres"]
# print(genre_chosen)

cv2 = CountVectorizer()
data["clean_genres"] = data["genres"].str.replace("|","").str.lower()
vector_genres = cv2.fit_transform(data["clean_genres"])

clean_user_genres = genre_chosen.replace("|","").lower()
vector_us_genres = cv2.transform([clean_user_genres])

cs2 = cosine_similarity(vector_genres,vector_us_genres)
cs2 = cs2.flatten()

sorted_score = cs2.argsort()[::-1]
recomend_movies = sorted_score[1:11]
movies = data.iloc[recomend_movies]
print(movies["title"])


