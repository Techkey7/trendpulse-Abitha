
#Task 2 — Clean the Data & Save as CSV

import pandas as pd

#load json file
df = pd.read_json("trends_20260408.json")
print("Rows loaded:", len(df))

#clean data
#remove duplicates based on post_id
df = df.drop_duplicates(subset="id")
print(f"After removing duplicates:", len(df))
#drop rows with missing values in important columnss
df = df.dropna(subset=["id", "title", "score"])
print(f"After removing nulls:", len(df))
#convert data types
df["score"] = df["score"].astype(int)
df["num_comments"]= df["num_comments"].astype(int)
 # remove low quality stories (score < 5)
df = df[df["score"] >= 5]
print(f"After removing low scores:", len(df))
#Remove extra white spes in title
df["title"] = df["title"].str.strip()

#save as CSV
output_path = "trends_clean.csv"
df.to_csv(output_path, index=False)
#summary: stories per category
print(f"Saved {len(df)} rows to {output_path }")
print("\n Stories per category:")
print(df["category"].value_counts())
