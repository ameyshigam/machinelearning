import pandas as pd
from sklearn.naive_bayes import BernoulliNB

data = pd.read_csv("Code1_NB.csv")

features = data.drop(["Index","Result"],axis=1)
target = data["Result"]
new_features = pd.get_dummies(features)

model = BernoulliNB()
model.fit(new_features.values,target)

dear = int(input("dear 1.yes 2.no"))
if dear == 1:
    a1 = [0,1]
else:
    a1 = [1,0]

friend = int(input("friend 1.yes 2.no"))
if friend == 1:
    a2 = [0,1]
else:
    a2 = [1,0]

lunch = int(input("lunch 1.yes 2.no"))
if lunch == 1:
    a3 = [0,1]
else:
    a3 = [1,0]

money = int(input("money 1.yes 2.no"))
if money == 1:
    a4 = [0,1]
else:
    a4 = [1,0]

a5 = [a1+a2+a3+a4]
result = model.predict(a5)
print(result)
1

