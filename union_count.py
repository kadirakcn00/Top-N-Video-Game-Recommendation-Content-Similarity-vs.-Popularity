import pandas as pd 

likes = pd.read_pickle("likes.pkl")
games = pd.read_pickle("games.pkl")

# Oyunların idleri
games_ids = set(games["parent_asin"])

#Sadece oyunlara verilen beğeniler
likes_games = likes[likes["parent_asin"].isin(games_ids)]

print("Likes before:", len(likes))
print("Likes after:", len(likes_games))
print("Users:", likes_games["user_id"].nunique())
print("Games:", likes_games["parent_asin"].nunique())

#Kullanıcı başına beğeni 
per_user = likes_games.groupby("user_id").size()
print("Users with >= 5 likes:", (per_user >= 5).sum())

likes_games.to_pickle("likes_games.pkl")