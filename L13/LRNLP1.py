import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.read_csv("Code1.csv")
data[["area","bedrooms"]] = data["info"].str.split(",",expand=True)
features = data[["area","bedrooms"]]
target = data["price"]

model = LinearRegression()
model.fit(features.values,target)

area = float(input("Enter area : "))
bedrooms = int(input("Enter no of bedrooms : "))
result = model.predict(([[area,bedrooms]]))
print(result)