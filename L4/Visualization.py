import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression

data = pd.read_csv("Code4_LoR.csv")

plt.figure(figsize=(10,5))
plt.scatter(data["hours"],data["result"])
plt.xlabel("Hours")
plt.ylabel("Result")
plt.title("Exam")
plt.show()