import pandas as pd
from sklearn.tree import DecisionTreeRegressor,plot_tree
import matplotlib.pyplot as plt

data = pd.read_csv("Code_1_DTR.csv")
features = data[["Level"]]
target = data["Salary"]

model = DecisionTreeRegressor()
history= model.fit(features.values,target)

level = int(input("Enter level : "))
result = model.predict([[level]])
print(result)

plt.figure(figsize=(11,6))
plot_tree(history,filled=True)
plt.show()