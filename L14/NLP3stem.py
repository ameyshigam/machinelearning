import pandas as pd
from nltk.stem import PorterStemmer
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import CountVectorizer
from nltk import word_tokenize

data = pd.read_csv("Code_3.csv")

ps = PorterStemmer()

def clean_function(text):
    text = text.lower()
    text = word_tokenize(text)
    text = [t for t in text if t not in stopwords.words("english")]
    text = [ps.stem(t) for t in text]
    text = ",".join(text)
    return text

data["clean_text"]=data["text"].apply(clean_function)
print(data)

cv = CountVectorizer()
vectors = cv.fit_transform(data["clean_text"])

features = pd.DataFrame(vectors.toarray(),columns=cv.get_feature_names_out())
print(features)