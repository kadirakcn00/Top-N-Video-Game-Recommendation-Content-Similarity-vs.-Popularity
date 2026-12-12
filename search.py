import gzip, json
import pandas as pd

records = {
    "user_id" : [] , "parent_asin" : []  , "rating" : []  , "timestamp" : [] 
} 

sayac = 0 
with gzip.open("Video_Games.jsonl.gz", "rt", encoding="utf-8") as f:
    for line in f:
        item = json.loads(line)
        sayac += 1 
        if item["rating"] >= 4.0 :
            # Buraya records kaydedilecek 
            records["user_id"].append(item["user_id"])
            records["parent_asin"].append(item["parent_asin"])
            records["rating"].append(item["rating"])
            records["timestamp"].append(item["timestamp"])

df = pd.DataFrame(records)           
print("Lines: ",sayac)
print(" Like count: ",len(df)) 
print(df.head())
df.to_pickle("likes.pkl")
