import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.read_csv("Code1.csv")

features = data[["area"]]
target = data["price"]

model = LinearRegression()
model.fit(features.values,target)

temp = float(input("Enter area "))
m = model.coef_
c = model.intercept_
print("m is",m)
print("c is ",c)
price = m * temp + c
print("The prize of area is",price)
