import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data = pd.read_csv("Code_0_KM.csv")
features = data[["Annual_Income","Spending_Score"]]

model = KMeans(n_clusters=5,init="k-means++",random_state=0)
clusters = model.fit_predict(features.values)

data["Groups"] = clusters

income = int(input("Enter income : "))
spending = int(input("Enter spending : "))

result = model.predict([[income,spending]])

if result == 0:
    print("MI MS")
elif result == 1:
    print("HI HS")
elif result == 2:
    print("HI LS")
elif result == 3:
    print("LI LS")
else:
    print("lI HS")