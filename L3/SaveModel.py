from pickle import *
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

data = pd.read_csv("Code3.csv")
features = data[["area","bedrooms"]]
target = data["price"]

x_train,x_test,y_train,y_test = train_test_split(features.values,target,random_state=5)
print(x_test)
print(y_test)

model = LinearRegression()
model.fit(x_train,y_train)

training_score = model.score(x_train,y_train)
testing_score = model.score(x_test,y_test)
print("Training score is ",training_score * 100)
print("Testing score is ",testing_score * 100)

f = open("amey.pkl","wb")
dump(model,f)
f.close()