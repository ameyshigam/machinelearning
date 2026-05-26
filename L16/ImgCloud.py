import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.pyplot import figimage
from wordcloud import WordCloud

data = pd.read_csv("Code_6.csv")

text = " ".join(data["fruit"])

wc = WordCloud(background_color="white",
               width=600,height=400,
               colormap="coolwarm",
               random_state=1

               ).generate(text)

plt.figure(figsize=(10,5),facecolor="white")
plt.imshow(wc)
plt.axis("off")
plt.savefig("fruitcloud.pdf")
plt.show()

# viridis
# plasma
# magma
# inferno
# cividis