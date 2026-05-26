from pickle import load
import pandas as pd

f = open("HotelModel.pkl","rb")
model = load(f)
f.close()

f = open("CVhotel.pkl","rb")
cv = load(f)
f.close()

data = pd.read_csv("test.tsv",sep="\t")
review = data["Review"]
vec_rev = cv.transform(review)
result = model.predict(vec_rev)
data["Prediction"] = result
print(data)
