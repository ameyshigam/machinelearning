import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.pyplot import figimage
from wordcloud import WordCloud

data = pd.read_csv("Book2.csv")
data = data[data.result == "positive"]
text = " ".join(data["review"])

wc = WordCloud(background_color="white",
               width=600,height=400,
               colormap="coolwarm",
               max_words=45,
               random_state=1,
               mask="heart"

               ).generate(text)

plt.figure(figsize=(10,5),facecolor="white")
plt.imshow(wc)
plt.axis("off")
plt.savefig("moviecloud.pdf")
plt.show()

# viridis
# plasma
# magma
# inferno
# cividis
# coolwarm
# toylight