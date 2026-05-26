import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import MinMaxScaler

data = pd.read_csv("Code3_LC.csv")
features = data.drop(["LUNG_CANCER"] , axis=1)
new_features = pd.get_dummies(features)
target = data["LUNG_CANCER"]

k = int(len(data) ** 0.5)
if k%2==0:
    k=k+1

mms = MinMaxScaler()
scaled_features = mms.fit_transform(new_features.values)

model = KNeighborsClassifier(n_neighbors=k)
model.fit(scaled_features , target)

# df = pd.DataFrame(scaled_features)
# df.to_csv("Book.csv")


a1 = [[0.575757576,	0,	0,	0,	1,	0,	1,	0,	1,	0,	1,	1,	0,	1,	1,	0
]]
scaled_a1 = mms.transform(a1)
result = model.predict(scaled_a1)
print(result)