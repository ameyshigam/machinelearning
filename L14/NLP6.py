import pandas as pd
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from nltk import word_tokenize
from string import punctuation
from sklearn.naive_bayes import MultinomialNB

data = pd.read_csv("Code_6.csv")

wnl = WordNetLemmatizer()

def clean_function(text):
    text = text.lower()
    text = text.replace("."," ")
    text = word_tokenize(text)
    text = [t for t in text if t not in punctuation]
    text = [t for t in text if t not in stopwords.words("english")]
    text = [wnl.lemmatize(t) for t in text]
    text = ",".join(text)
    return text

data["clean_text"]=data["review"].apply(clean_function)
print(data)

tv = TfidfVectorizer()
vectors = tv.fit_transform(data["clean_text"])

features = pd.DataFrame(vectors.toarray(),columns=tv.get_feature_names_out())
print(features)

target = data["result"]

model = MultinomialNB()
model.fit(features.values,target)

review = input("Enter review : ")
clean_review = clean_function(review)
vector_review = tv.transform([clean_review])
result = model.predict(vector_review)
print(result)
