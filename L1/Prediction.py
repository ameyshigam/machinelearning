import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.read_csv("Code1.csv")

features = data[["area"]]
target = data["price"]

model = LinearRegression()
model.fit(features.values,target)

temp = float(input("Enter area "))
price = model.predict([[temp]])
print("The prize of area is",price)
