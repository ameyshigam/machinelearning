from pickle import load

f = open("NewsModel.pkl","rb")
model = load(f)
f.close()

f = open("CV20.pkl","rb")
cv = load(f)
f.close()

news = input("Enter text : ")
vector_lang = cv.transform([news])
result = model.predict(vector_lang)
print(result)

