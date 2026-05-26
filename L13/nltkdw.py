from nltk import word_tokenize

s1 = "I love@coding and=ML=mern@Cloud"
s2 = word_tokenize(s1)
print(s2)

s3= "I love@coding and=ML=mern@Cloud"
s4 = s3.split(" ")
print(s4)