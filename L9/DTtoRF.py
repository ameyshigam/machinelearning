import pandas as pd
from sklearn.tree import DecisionTreeClassifier,plot_tree
from sklearn.ensemble import RandomForestClassifier
import matplotlib.pyplot as plt

data = pd.read_csv("Code0_DT.csv")
features = data.drop(["Default"],axis=1)
target = data["Default"]

new_features = pd.get_dummies(features)

model= RandomForestClassifier(n_estimators=10)
history = model.fit(new_features.values,target)

gender = int(input("1.Female 2.Male"))
if gender == 1:
    a1 = [1,0]
else:
    a1 = [0,1]

occ = int(input("1.Business 2.Salary"))
if occ == 1:
    a2 = [1,0]
else:
    a2 = [0,1]

a3 = [a1+a2]

# plt.figure(figsize=(11,6))
# plot_tree(history,
#           fontsize=14,
#           feature_names=new_features.columns,
#           class_names=["No","Yes"],
#           filled=True)
# plt.show()

result = model.predict(a3)
print(result)