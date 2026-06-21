import random

def ai_policy(trace, size):
    cache = []
    hits = 0
    for i, addr in enumerate(trace):
        if addr in cache:
            hits += 1
        else:
            if len(cache) >= size:
                # AI: agla jo address sabse door hai woh nikalo
                future = trace[i+1:] if i+1 < len(trace) else []
                scores = {}
                for c in cache:
                    if c in future:
                        scores[c] = future.index(c)
                    else:
                        scores[c] = 9999
                evict = max(scores, key=scores.get)
                cache.remove(evict)
            cache.append(addr)
    return round(hits / len(trace) * 100, 2)