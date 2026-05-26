import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import  train_test_split

data = pd.read_csv("Code2 - Copy.csv")
print(data.isnull().sum())
data = data.dropna()
print(data.isnull().sum())

features = data[["years"]]
target = data["salary"]

x_train,x_test,y_train,y_test = train_test_split(features.values,target)

model = LinearRegression()
model.fit(x_train,y_train)

training_score = model.score(x_train,y_train)
testing_score = model.score(x_test,y_test)
print("training score is",training_score*100)
print("testing score is",testing_score*100)

