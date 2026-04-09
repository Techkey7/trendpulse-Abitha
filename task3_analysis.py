#task 3- Analysis with Pandas & NumPy

import pandas as pd
import numpy as np
import os

# load data and explore
df = pd.read_csv("trends_clean.csv")
print(f"Load data:, {df.shape}\n")


print(" First 5rows:")
print(df.head(), "\n")

#Calculating average
avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()
print("Average score:", df["score"].mean())
print("Average comments:", df["num_comments"].mean())

# Analysis with Numpy
scores =  df["score"].values
print("\n---Numpy stats---")

print(f"Mean score             : {np.mean(scores):,.0f}")
print(f"Median score           : {np.median(scores):,.0f}")
print(f"Standard deviation     : {np.std(scores):,.0f}")
print(f"Max score              : {np.max(scores):,.0f}")
print(f"Min score              : {np.min(scores):,.0f}")


# find most common category
top_category = df["category"].value_counts().idxmax()
top_count = df["category"].value_counts().max()
print(f'\nMost stories in: {top_category} ({top_count} stories)')

row =  df.loc[df["num_comments"].idxmax()]
print(f'\nMost Commented storey: "{row["title"]}" - {row["num_comments"]:,.0f} comments')

#Add new columns
df["engagement"] = df["num_comments"] / (df["score"] + 1)
df["is_popular"] = df["score"] > avg_score


#save
df.to_csv("trends_analysed.csv", index=False)

  