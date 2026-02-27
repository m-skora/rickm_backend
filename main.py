from fastapi import FastAPI, Query
import httpx
from itertools import combinations
from collections import defaultdict

app = FastAPI(title="Rick and Morty Backend")
BASE_URL = "https://rickandmortyapi.com/api"

def fetch_all(url):
    results = []

    while url:
        try:
            r = httpx.get(url, timeout=10)
            if r.status_code != 200:
                break
            data = r.json()
            results.extend(data.get("results", []))
            url = data.get("info", {}).get("next")
        except Exception:
            break
    
    return results

@app.get("/search")
def search(term: str = Query(..., description="Search term"),
           limit: int = Query(None, description="Max results")):
    term = term.strip()
    urls = [
        f"{BASE_URL}/character/?name={term}",
        f"{BASE_URL}/location/?name={term}",
        f"{BASE_URL}/episode/?name={term}"
    ]
    results = []

    for url, type_ in zip(urls, ['character', 'location', 'episode']):
        try:
            r = httpx.get(url, timeout=10)
            if r.status_code == 200:
                for item in r.json().get("results", []):
                    results.append({
                        "name": item["name"],
                        "type": type_,
                        "url": item["url"]
                    })
        except Exception:
            continue

    if limit:
        results = results[:limit]
    return results

@app.get("/top-pairs")
def top_pairs(min: int = Query(0, description="Minimum shared episodes"),
              max: int = Query(9999, description="Maximum shared episodes"),
              limit: int = Query(20, description="Max pairs to return")):
    episodes = fetch_all(f"{BASE_URL}/episode")
    pair_counts = defaultdict(int)

    for ep in episodes:
        chars = ep.get('characters', [])
        for c1, c2 in combinations(sorted(chars), 2):
            pair_counts[(c1, c2)] += 1

    sorted_pairs = sorted(pair_counts.items(), key=lambda x: x[1], reverse=True)

    top_pairs_list = sorted_pairs[:limit]

    char_cache = {}
    results = []

    for (c1, c2), count in top_pairs_list:
        if min <= count <= max:
            for c in [c1, c2]:
                if c not in char_cache:
                    try:
                        r = httpx.get(c, timeout=10)
                        if r.status_code == 200:
                            char_cache[c] = {"name": r.json()["name"], "url": c}
                    except Exception:
                        continue

            if c1 in char_cache and c2 in char_cache:
                results.append({
                    "character1": char_cache[c1],
                    "character2": char_cache[c2],
                    "episodes": count
                })

    return results