import pandas as pd
from sklearn.naive_bayes import BernoulliNB

data = pd.read_csv("Code0_NB.csv")

features = data[["Weather","Car"]]
target = data["Result"]
new_features = pd.get_dummies(features)
print(new_features)

model = BernoulliNB()
model.fit(new_features.values,target)

weather = int(input("1.Rainy 2.Sunny"))
if weather==1 :
    a1 = [1,0]
else:
    a1 = [0,1]

car = int(input("1.Broken 2.Working"))
if car == 1:
    a2 = [1,0]
else:
    a2 = [0,1]

a3 = [a1 + a2]
result=model.predict(a3)
print("Result is ",result)