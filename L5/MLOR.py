import pandas as pd
from sklearn.linear_model import LogisticRegression


data = pd.read_csv("Code1_MLoR.csv")

features = data[["Age"]]
target = data["Vehicle"]

model = LogisticRegression()
model.fit(features.values,target)

temp = int(input("Enter age : "))
result= model.predict([[temp]])
print("Your vehicle is, ",result)

print(model.predict_proba([[temp]]).round(2)*100)

