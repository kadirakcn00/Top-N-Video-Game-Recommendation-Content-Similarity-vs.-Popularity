import gzip, json
import pandas as pd
from collections import Counter

games = {
    "parent_asin": [],
    "title": [],
    "description": [],
    "features": [],
    "categories": []
}

non_title = []            # tipi olmayan ürünlerden sadece 10 başlık
type_counter = Counter()
total = 0

with gzip.open("meta_Video_Games.jsonl.gz", "rt", encoding="utf-8") as f:
    for line in f:
        item = json.loads(line)
        total += 1

        # type_item her satırda önce belirlenir
        if isinstance(item["details"], dict):
            type_item = item["details"].get("Type of item")
        else:
            type_item = None

        type_counter[type_item] += 1

        if type_item == "Video Game":
            games["parent_asin"].append(item["parent_asin"])
            games["title"].append(item["title"])
            games["description"].append(item["description"])
            games["features"].append(item["features"])
            games["categories"].append(item["categories"])
        elif type_item is None and len(non_title) < 10:
            non_title.append(item["title"])

df = pd.DataFrame(games)
df.to_pickle("games.pkl")

print(total)
print(type_counter.most_common(10))
print(len(df))
print(games["title"][:5])
print(non_title)