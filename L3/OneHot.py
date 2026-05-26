import pandas as pd
from numpy.random import choice
from sklearn.linear_model import LinearRegression

data = pd.read_csv("flat_price.csv")

features = data[["place" , "area"]]
new_features = pd.get_dummies(features)
target = data["price"]

# print(features)
# print(new_features)

model = LinearRegression()
model.fit(new_features.values , target)
temp1 = float(input("Enter area: "))
choice = int(input("1. Karjat 2.Khandala 3.Lonavala"))

if choice==1:
    price = model.predict([[temp1 , 1,0,0]])
elif choice==2:
    price = model.predict([[temp1, 0, 1, 0]])
elif choice==3:
    price = model.predict([[temp1, 0, 0, 1]])
else:
    print("Invalid input")
    exit(0)

print("The price is " , price)