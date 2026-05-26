from  pickle import *

f = open("amey.pkl","rb")
model = load(f)
f.close()

temp1 = float(input("Enter Area"))
temp2 = float(input("Enter Bedrooms"))
price = model.predict([[temp1,temp2]])
print("Price is ",price)