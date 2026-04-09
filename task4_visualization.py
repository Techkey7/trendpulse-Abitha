#Task4 - Visualizations

import pandas as pd
import matplotlib.pyplot as plt
import os
#Load data
df = pd.read_csv("trends_analysed.csv")

#----chart 1----
top10 = df.sort_values(by="score", ascending=False).head(10)

plt.figure()
plt.barh(top10["title"], top10["score"], color="green")
plt.xlabel("score")
plt.ylabel("stories")
plt.title("Top 10 Stories")
plt.savefig("chart1_top_stories.png")
plt.close()

#----chart 2----

cat = df["category"].value_counts()
plt.figure()
plt.bar(cat.index, cat.values, color=["blue", "red", "green", "purple", "pink", "yellow"])
plt.xlabel("category")
plt.ylabel("Count")
plt.title("Stories per Category")
plt.savefig("chart2_categories.png")
plt.close()

#----chart 3----
popular = df[df["is_popular"] == True]
not_popular = df[df["is_popular"] == False]
plt.figure()
plt.scatter(popular["score"], popular["num_comments"], label="popular", color="black")
plt.scatter(not_popular["score"], not_popular["num_comments"], label= "Not Popular", color="red" )
plt.xlabel("Score")
plt.ylabel("Comments")
plt.title("Score vs Comments")
plt.savefig("chart3_scatter.png")
plt.close()

#---Dash board---

fig,  ax =plt.subplots(1, 3,  figsize=(20, 8))
ax[0].barh(top10["title"], top10["score"], color="green")
ax[0].set_title("Top Stories")

ax[1].bar(cat.index, cat.values, color=["blue", "red", "green", "purple", "pink", "yellow"])
ax[1].set_title("Categories")

ax[2].scatter(popular["score"], popular["num_comments"], label="popular", color="black")
ax[2].scatter(not_popular["score"], not_popular["num_comments"], label= "Not Popular", color="red")
ax[2].set_title("Scatters")
ax[2].legend()

plt.suptitle("TrendPulse Dashboard")
plt.savefig("dashboard.png")
plt.close()

print("Done! Charts saved in outputs folder")