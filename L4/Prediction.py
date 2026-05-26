import pandas as pd
from scipy.stats import trim_mean
from sklearn.linear_model import LogisticRegression

data = pd.read_csv("Code4_LoR.csv")
features = data[["hours"]]
target = data["result"]

model = LogisticRegression()
model.fit(features.values,target)

temp1=float(input("Enter hours of study : "))
result = model.predict([[temp1]])
print("Result : ",result)