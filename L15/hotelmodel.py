import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report
from pickle import dump



data = pd.read_csv("rest.tsv",sep="\t")


cv = CountVectorizer(ngram_range=(1,3))
vector = cv.fit_transform(data["Review"])

features = pd.DataFrame(vector.toarray(),columns=cv.get_feature_names_out())
target = data["Liked"]

x_train,x_test,y_train,y_test = train_test_split(features.values,target,random_state=6)

model = MultinomialNB()
model.fit(x_train,y_train)

cp = classification_report(y_test,model.predict(x_test))
print(cp)

f = open("HotelModel.pkl","wb")
dump(model,f)
f.close()

f = open("CVhotel.pkl","wb")
dump(cv,f)
f.close()

print("DONE")
