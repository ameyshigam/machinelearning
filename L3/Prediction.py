import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.read_csv("Code3.csv")
features = data[["area","bedrooms"]]
target = data["price"]

model = LinearRegression()
model.fit(features.values,target)

temp1 = float(input("Enter Area"))
temp2 = float(input("Enter Bedrooms"))
price = model.predict([[temp1,temp2]])
print("Price is ",price)