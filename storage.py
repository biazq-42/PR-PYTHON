import json
import os
from models import Article

def load_articles(path: str):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [Article.from_dict(d) for d in data]

def save_articles(path: str, articles):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(
            [a.to_dict() for a in articles],
            f,
            ensure_ascii=False,
            indent=2
        )

def merge_unique(old, new):
    seen = {a.url for a in old}
    merged = old[:]
    for a in new:
        if a.url not in seen:
            merged.append(a)
            seen.add(a.url)
    return merged
