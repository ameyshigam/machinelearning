import spacy
import pandas as pd


nlp = spacy.load("en_core_web_lg")

data = pd.read_csv("food.csv")

def clean_function(text):
    text = text.lower()
    text = text.strip()
    return text

data["clean_food"] = data["food_name"].apply(clean_function)
data["vector_food"] = data["clean_food"].apply(nlp)

user_food = input("Enter food u like : ")
clean_user_food = clean_function(user_food)
vector_user_food = nlp(clean_user_food)

score1 = []
for row in data["vector_food"]:
    s_score = row.similarity(vector_user_food)
    score1.append(s_score)

data["s1_score"] = score1
max_index = data["s1_score"].argmax()
print(max_index)

row = data.iloc[max_index]
print(row)

data["clean_matchers"] = data["matchers"].str.replace("|"," ").str.lower()
data["vector_matchers"] = data["clean_matchers"].apply(nlp)

user_matchers = row["matchers"]
clean_user_matcher = user_matchers.replace("|"," ").lower()
vector_user_matchers = nlp(clean_user_matcher)

score2 = []
for row in data["vector_matchers"]:
    s_score = row.similarity(vector_user_matchers)
    score2.append(s_score)

data["score2"] = score2
sorted_score = data["score2"].argsort()[::-1]
recomend_index = sorted_score[1:11]

recommend_food = data.iloc[recomend_index]
print(recommend_food["food_name"])











