import pandas as pd


data = pd.read_csv("Code1_Data_Preprocessing.csv")
# print(data.isnull().sum())
#data = data.dropna()
#print(data.isnull().sum())

#data = data.fillna({"price":8})
#print(data)

mean = data["price"].mean()
data = data.fillna({"price":mean})
print(data)

#similarly for median using median()
