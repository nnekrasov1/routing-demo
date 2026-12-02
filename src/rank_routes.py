from typing import List, Dict

def rank_routes(candidates: List[Dict], max_weight: float, weights=None):
    weights = weights or {"distance": 0.4, "time": 0.35, "cost": 0.25}
    eligible, rejected = [], []
    for c in candidates:
        if c.get("weight", 0) > max_weight:
            rejected.append({"id": c["id"], "reason": "weight_limit"})
            continue
        eligible.append(c)
    if not eligible:
        return {"ranked": [], "rejected": rejected}
    keys = ["distance", "time", "cost"]
    maxima = {k: max(c[k] for c in eligible) or 1 for k in keys}
    ranked = []
    for c in eligible:
        score = sum(weights[k] * (c[k] / maxima[k]) for k in keys)
        ranked.append({"id": c["id"], "score": round(score, 4)})
    ranked.sort(key=lambda x: x["score"])
    return {"ranked": ranked, "rejected": rejected}

if __name__ == "__main__":
    sample = [
        {"id":"R1", "weight":8, "distance":120, "time":3.0, "cost":100},
        {"id":"R2", "weight":9, "distance":100, "time":3.5, "cost":110},
        {"id":"R3", "weight":15, "distance":90, "time":2.5, "cost":80},
    ]
    print(rank_routes(sample, max_weight=10))
