import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data = pd.read_csv("Code1_KNN.csv")
features = data[["X","Y"]]

model = KMeans(n_clusters=2,random_state=0,init="k-means++")
clusters = model.fit_predict(features.values)

data["Groups"] = clusters
print(data)

cluster1 = data[data.Groups == 1]
cluster2 = data[data.Groups == 0]
c1 = model.cluster_centers_[1]
c2 = model.cluster_centers_[0]
print(c1,c2)

plt.figure(figsize=(11,6))
plt.scatter(cluster1["X"],cluster1["Y"],color="red",label="Red->cluster1")
plt.scatter(cluster2["X"],cluster2["Y"],color="blue",label="Blue->cluster2")
plt.scatter(c1[0],c1[1],marker="x")
plt.scatter(c2[0],c2[1],marker="x")
plt.legend()
plt.show()