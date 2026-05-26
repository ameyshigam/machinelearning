import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import CountVectorizer

data = pd.read_csv("faq.csv")
cv = CountVectorizer()
vectors_ques = cv.fit_transform(data["qts"])

while True:
    ques = input("Enter Sawal : ")

    if ques.lower() == "quit":
        exit()
    user_vector = cv.transform([ques])
    cs = cosine_similarity(vectors_ques,user_vector)
    cs = cs.flatten()

    index = cs.argmax()
    row = data.iloc[index]
    print(row["ans"])