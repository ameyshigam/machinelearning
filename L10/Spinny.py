import pandas as pd
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

data = pd.read_csv("Code2_RF.csv",header=None)
data.columns = ["buying","maintenance","doors","persons","lg_boot","safety","class"]
data = data.drop(["doors","lg_boot"],axis=1)
features = data.drop(["class"],axis=1)
target = data["class"]

new_features = pd.get_dummies(features)
x_train,x_test,y_train,y_test = train_test_split(new_features.values,target)

model = DecisionTreeClassifier(criterion="entropy")

history = model.fit(x_train,y_train)

# df= pd.DataFrame(new_features)
# df.to_csv("Book1.csv")

# result = model.predict([[0,0,0,1,0,0,0,1,1,0,0,0,1,0,0,0,0,1,0,1,0]])
# print(result)

plt.figure(figsize=(11,6))
# plot_tree(history,
#           filled=True)
plt.barh(new_features.columns,model.feature_importances_)
plt.show()

cf = classification_report(y_test,model.predict(x_test))
print(cf)