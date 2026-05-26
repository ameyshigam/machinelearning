import pandas as pd
from sklearn.linear_model import LinearRegression
from nltk import word_tokenize
from nltk.corpus import stopwords
from string import punctuation
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

data = pd.read_csv("Code8.csv")

def clean_function(text):
    text = text.lower()
    text = text.replace("'","")
    text = word_tokenize(text)
    text = [x for x in text if x not in punctuation]
    text = [x for x in text if x not in stopwords.words("english")]
    text = ",".join(text)
    return text

data["clean_info"]=data["review"].apply(clean_function)
print(data)

cv = CountVectorizer()
vector = cv.fit_transform(data["clean_info"])
print(vector)

feature = pd.DataFrame(vector.toarray(),columns=cv.get_feature_names_out())
print(feature)
target = data["result"]

model = MultinomialNB()
model.fit(feature.values,target)

review = input("Enter review : ")
clean_review = clean_function(review)
vector_review = cv.transform([clean_review])
result = model.predict(vector_review)
print(result)
