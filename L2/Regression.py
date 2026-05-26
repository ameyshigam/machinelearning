import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

data = pd.read_csv("Code2 - Copy.csv")
print(data.isnull().sum())
data = data.dropna()
print(data.isnull().sum())

features = data[["years"]]
target = data["salary"]

model = LinearRegression()
model.fit(features.values,target)

plt.figure(figsize=(10,5))
plt.scatter(data["years"],data["salary"])
plt.plot(data["years"],model.predict(features.values),color="red")
plt.xlabel("Years")
plt.ylabel("Salary")
plt.title("Google SDE Packages")
plt.show()