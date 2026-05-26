import pandas as pd
from scipy.stats import trim_mean
from sklearn.linear_model import LogisticRegression

data = pd.read_csv("Code4_LoR.csv")
features = data[["hours"]]
target = data["result"]

model = LogisticRegression()
model.fit(features.values,target)
m= model.coef_
c=model.intercept_

temp1=float(input("Enter hours of study : "))
result = 1/(1+(2.71)**(-1 * (c + m * temp1)))
if (result > 0.5):
    print("Result : PASS ")
else:
    print("Result : FAIL ")