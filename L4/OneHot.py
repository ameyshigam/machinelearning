import pandas as pd
from sklearn.linear_model import LinearRegression

data= pd.read_csv("Code2_OneHot.csv")
features = data[["state","city","area"]]
new_features = pd.get_dummies(features)
target = data["price"]

model = LinearRegression()
model.fit(new_features.values,target)

area = float(input("Enter Area"))
state = int(input("1.Maharashtra 2.Gujarat"))
if state ==1:
    city = int(input("1.Mumbai 2.Pune"))
    if city == 1:
        price= model.predict([[area,0,1,0,1,0,0]])
    elif city == 2:
        price = model.predict([[area, 0, 1, 0, 0, 1, 0]])
    else:
        print("Invalid City")
        exit(0)

elif state ==2:
    city = int(input("1.Ahmedabad 2.Surat"))
    if city == 1:
        price= model.predict([[area,1,0,1,0,0,0]])
    elif city == 2:
        price = model.predict([[area, 1, 0, 0, 0, 0, 1]])
    else:
        print("Invalid City")
        exit(0)

else:
    print("Invalid State")
    exit(0)


print("The price is ",price)