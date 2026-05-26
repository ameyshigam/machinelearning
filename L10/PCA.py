import pandas as pd
from numpy.ma.core import shape
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from  sklearn.decomposition import PCA

data = pd.read_csv("Code2_RF.csv",header=None)
data.columns = ["buying","maintenance","doors","persons","lg_boot","safety","class"]

features = data.drop(["class"],axis=1)
target = data["class"]

new_features = pd.get_dummies(features)

ss = StandardScaler()
scaled_features = ss.fit_transform(new_features.values)
pca = PCA(n_components=2)
p_features = pca.fit_transform(scaled_features)
x_train,x_test,y_train,y_test = train_test_split(p_features,target)

model = DecisionTreeClassifier(criterion="entropy")
history = model.fit(x_train,y_train)

print(new_features.shape)
print(scaled_features.shape)
print(p_features.shape)

cf = classification_report(y_test,model.predict(x_test))
print(cf)