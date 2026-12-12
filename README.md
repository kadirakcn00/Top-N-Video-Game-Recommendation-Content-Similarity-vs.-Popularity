# Top-N Video Game Recommendation: Content Similarity vs. Popularity

Individual project for **BIS351 Large Language Models** (Topic 10: Top-N product recommendation).

**Status:** proposal stage. Data preparation is done; baseline, embedding method and evaluation are in progress.

## Research question

Does recommending video games by text-embedding similarity to a user's previously liked games achieve higher Recall@10 and NDCG@10 than a popularity baseline?

**Task.** Given the video games a user has liked in the past, recommend a ranked list of 10 games that are similar to the user's liked games and that the user has never interacted with before.

## Dataset

[Amazon Reviews 2023](https://amazon-reviews-2023.github.io/), `Video_Games` category (reviews and item metadata).

| Source | Fields used |
|---|---|
| Reviews | `user_id`, `parent_asin`, `rating`, `timestamp` |
| Metadata | `parent_asin`, `title`, `description`, `features`, `categories`, `details["Type of item"]` |

**Preprocessing**

- A review counts as a "like" if `rating >= 4.0`.
- Only items whose metadata field `Type of item` is `Video Game` are kept. This removes accessories and items without a type. Different platform versions of a game share one `parent_asin`, so each game is one item.
- Users with at least 5 liked games are used for evaluation.

| Step | Count |
|---|---|
| Reviews | 4,624,615 |
| Likes (rating >= 4) | 3,445,132 |
| Likes on `Video Game` items | 1,587,676 |
| Users / games after filtering | 1,005,054 / 46,641 |
| Users with >= 5 liked games | 36,052 |

Known limitation: items in other categories such as `Software Download` may include digital games, and some `Video Game` records are not games. Both are left as noise.

## Methods

- **Baseline (popularity).** Rank games by the number of users who liked them and recommend the 10 most popular games the user has not interacted with.
- **Content similarity.** Encode each game's metadata text with a pretrained sentence embedding model (`all-MiniLM-L6-v2`). The user profile is the average embedding of the user's liked games. Recommend the 10 unseen games with the highest cosine similarity to the profile.

## Evaluation

For each user, the most recently liked game is held out and earlier interactions are the history. Popularity counts use only interactions dated before the held-out game. Both methods are tested on the same users, candidates and held-out games; previously seen games are excluded for both.

- **Recall@10:** whether the held-out game is in the top 10 (equals hit rate with one held-out game per user).
- **NDCG@10:** also rewards ranking the held-out game higher.

## Work plan

| Dates | Work |
|---|---|
| 16-19 December 2026 | Download and filter data, create train/test split |
| 20-23 December 2026 | Implement popularity baseline and embedding method |
| 24 December 2026 - 27 January 2027 | Run experiments and compute metrics |
| 28-31 January 2027 | Analyze results and write the report |

## Repository structure

```
.
├── README.md
├── requirements.txt
├── .gitignore
├── search.py         # reviews -> likes.pkl
├── search_meta.py    # metadata -> games.pkl
└── union_count.py    # likes_games.pkl and user counts
```

## Reproducing the data preparation

1. Download `Video_Games.jsonl.gz` (reviews) and `meta_Video_Games.jsonl.gz` (metadata) from the dataset page and place them in the project folder. They are not stored in this repository.
2. `pip install -r requirements.txt`
3. Run `search.py`, then `search_meta.py`, then `union_count.py`.

## References

- Cremonesi, P., Koren, Y., & Turrin, R. (2010). Performance of recommender algorithms on top-N recommendation tasks. *RecSys 2010*.
- Hou, Y., Li, J., He, Z., Yan, A., Chen, X., & McAuley, J. (2024). Bridging language and items for retrieval and recommendation. arXiv:2403.03952.
- Krichene, W., & Rendle, S. (2020). On sampled metrics for item recommendation. *KDD 2020*.
- Reimers, N., & Gurevych, I. (2019). Sentence-BERT: Sentence embeddings using Siamese BERT-networks. *EMNLP-IJCNLP 2019*.
