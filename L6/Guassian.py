import pandas as pd
from sklearn.naive_bayes import GaussianNB

data = pd.read_csv("Code2_GB.csv")

features = data.drop(["User ID","Purchased"],axis=1)
new_features = pd.get_dummies(features)
target = data["Purchased"]

model = GaussianNB()
model.fit(new_features.values,target)

age = int(input("Enter age"))
salary = int(input("Enter salary "))
gender = int(input("1.Female 2.Male"))
if gender == 1:
    result = model.predict([[age,salary,1,0]])
else:
    result = model.predict([[age,salary,0,1]])
print(result)

