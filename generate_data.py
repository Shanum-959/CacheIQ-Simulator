import random
import csv
import numpy as np

def generate_trace(length=500, num_addresses=10, pattern='mixed'):
    addresses = [chr(65 + i) for i in range(num_addresses)]  # A-J
    trace = []
    
    if pattern == 'locality':
        # 80% same 3 addresses, 20% random (real programs jaisa)
        hot = addresses[:3]
        for _ in range(length):
            if random.random() < 0.8:
                trace.append(random.choice(hot))
            else:
                trace.append(random.choice(addresses))
    
    elif pattern == 'loop':
        # Loop pattern: A,B,C,D repeat
        loop = addresses[:4]
        base = loop * (length // len(loop) + 1)
        trace = base[:length]
    
    elif pattern == 'sequential':
        # Sequential with occasional repeat
        for i in range(length):
            if random.random() < 0.3:
                trace.append(addresses[i % num_addresses])
            else:
                trace.append(random.choice(addresses[:5]))
    
    else:  # mixed - sabse realistic
        for _ in range(length):
            r = random.random()
            if r < 0.4:
                trace.append(random.choice(addresses[:3]))   # hot
            elif r < 0.7:
                trace.append(random.choice(addresses[:6]))   # warm
            else:
                trace.append(random.choice(addresses))        # cold
    
    return trace


def extract_features(trace, idx, cache, cache_size):
    """
    Ek address ke baare mein features nikalo
    Model inhi features se seekhega
    """
    addr = trace[idx]
    
    # Feature 1: Frequency — kitni baar pehle aaya
    freq = trace[:idx].count(addr)
    
    # Feature 2: Recency — kitne steps pehle last aaya
    past = trace[:idx]
    if addr in past:
        last_pos = len(past) - 1 - past[::-1].index(addr)
        recency = idx - last_pos
    else:
        recency = idx + 1  # pehli baar aa raha hai
    
    # Feature 3: Future mein aayega? (training ke liye label bhi yahi)
    future = trace[idx+1:idx+20]  # agle 20 steps dekho
    will_return = 1 if addr in future else 0
    
    # Feature 4: Cache occupancy
    occupancy = len(cache) / cache_size if cache_size > 0 else 0
    
    # Feature 5: Cache mein hai ya nahi
    in_cache = 1 if addr in cache else 0
    
    # Feature 6: Address ka "rank" — kitna common hai overall
    total_freq = trace.count(addr)
    rank = total_freq / len(trace)
    
    # Feature 7: Last 5 mein kuch tha?
    recent_window = trace[max(0, idx-5):idx]
    recent_count = recent_window.count(addr)
    
    return {
        'frequency': freq,
        'recency': recency,
        'occupancy': occupancy,
        'in_cache': in_cache,
        'overall_rank': rank,
        'recent_count': recent_count,
        'will_return': will_return  # yeh label hai
    }


def generate_dataset(num_traces=50, trace_length=300, cache_size=4):
    """
    Multiple traces generate karo, features nikalo, CSV mein save karo
    """
    all_rows = []
    patterns = ['mixed', 'locality', 'loop', 'sequential']
    
    for i in range(num_traces):
        pattern = patterns[i % len(patterns)]
        trace = generate_trace(length=trace_length, pattern=pattern)
        cache = []
        
        for idx in range(len(trace)):
            features = extract_features(trace, idx, cache, cache_size)
            all_rows.append(features)
            
            # Cache update karo (LRU style for simulation)
            addr = trace[idx]
            if addr in cache:
                cache.remove(addr)
                cache.append(addr)
            else:
                if len(cache) >= cache_size:
                    cache.pop(0)
                cache.append(addr)
    
    # CSV save karo
    with open('cache_dataset.csv', 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=all_rows[0].keys())
        writer.writeheader()
        writer.writerows(all_rows)
    
    print(f"✅ Dataset generated: {len(all_rows)} rows")
    print(f"📁 Saved as cache_dataset.csv")
    return all_rows


if __name__ == "__main__":
    generate_dataset(num_traces=100, trace_length=300, cache_size=4)