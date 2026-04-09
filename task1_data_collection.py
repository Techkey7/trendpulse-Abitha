
#task 1 Make the API Calls
import requests
import time
import os
import json
from datetime import datetime
headers = {"User-Agent": "TrendPulse/1.0"}


#fetch stories ID
url_1 = 'https://hacker-news.firebaseio.com/v0/topstories.json'

try:
  response = requests.get(url_1, headers=headers, timeout=5)
  story = response.json()
  ids = story[:300] # find top 200 IDS

except Exception as Error:
  print ("Failed to fetch stories: ", Error)
  ids = []

# Categories by keywords
categories = {
    "technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": 	["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
    "science": 	["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
    "entertainment":	["movie", "film", "music", "Netflix", "game", "book", "show", "award", "streaming"]
}

#strore results
all_stories = []


#fetch stories details
for category,  keywords in categories.items():

  count = 0

  for id in ids:
    if count >= 25:
      break

    try:
      url_2 = f"https://hacker-news.firebaseio.com/v0/item/{id}.json"
      response = requests.get(url_2, headers=headers, timeout=5)
      story = response.json()

      if story is None or "title"  not in story:
        continue

      title = story["title"].lower()

      for k in  keywords:
        if k in title:
          data = {
              "id": story.get("id"),
              "title": story.get("title"),
              "category": category,
              "score": story.get("score", 0),
              "num_comments": story.get("descendants", 0),
              "author": story.get("by"),
              "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
          }
          all_stories.append(data)
          count +=1
          break


    except Exception as Error:
      print (f"Failed for ID{id}: {Error}")
      continue
time.sleep(2)

#save file
file_path = "data/trends_20260408.json"

with open("trends_20260408.json", "w", encoding="utf-8") as f:
  json.dump(all_stories, f, indent=4)

print(f"collected{len(all_stories)} stories")
print(f"Saved to: {file_path}")




