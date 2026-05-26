import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

data = pd.read_csv("startup_data.csv")

features = data[["RD_Spend" , "Administration" , "Marketing Spend"]]
target = data["Profit"]

x_train , x_test , y_train , y_test = train_test_split(features.values , target , random_state=14)

model = LinearRegression()
model.fit(x_train , y_train)
print(model.coef_)
print(model.intercept_)

train_score = model.score(x_train , y_train)
test_score = model.score(x_test , y_test)

print("The trainig score is " ,train_score*100)
print("The testing score is ",test_score*100)

temp1 = float(input("Enter R&D: "))
temp2 = float(input("Enter Administration: "))
temp3 = float(input("Enter Marketing spend: "))

profit = model.predict([[temp1 , temp2 , temp3]])
print("The profit is " , profit)