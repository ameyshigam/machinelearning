import pandas as pd
from sklearn.tree import DecisionTreeClassifier

data = pd.read_csv("Code_0_DTC.csv")
features = data[["hr"]]
target = data["result"]

model = DecisionTreeClassifier()
model.fit(features.values,target)

hr = float(input("Enter hrs : "))
result = model.predict([[hr]])
print(result)