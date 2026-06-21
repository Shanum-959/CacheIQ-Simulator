from collections import OrderedDict, deque, Counter
import matplotlib.pyplot as plt

def lru(trace, size):
    cache = OrderedDict()
    hits = 0
    for addr in trace:
        if addr in cache:
            cache.move_to_end(addr)
            hits += 1
        else:
            if len(cache) >= size:
                cache.popitem(last=False)
            cache[addr] = 1
    return round(hits / len(trace) * 100, 2)

def fifo(trace, size):
    cache = []
    queue = deque()
    hits = 0
    for addr in trace:
        if addr in cache:
            hits += 1
        else:
            if len(cache) >= size:
                old = queue.popleft()
                cache.remove(old)
            cache.append(addr)
            queue.append(addr)
    return round(hits / len(trace) * 100, 2)

def lfu(trace, size):
    cache = []
    freq = Counter()
    hits = 0
    for addr in trace:
        freq[addr] += 1
        if addr in cache:
            hits += 1
        else:
            if len(cache) >= size:
                lf = min(cache, key=lambda x: freq[x])
                cache.remove(lf)
            cache.append(addr)
    return round(hits / len(trace) * 100, 2)

def ai_policy(trace, size):
    cache = []
    hits = 0
    for i, addr in enumerate(trace):
        if addr in cache:
            hits += 1
        else:
            if len(cache) >= size:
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

trace = ["A","B","C","A","D","B","E","A","C","B"]
size = 3

lru_rate = lru(trace, size)
fifo_rate = fifo(trace, size)
lfu_rate = lfu(trace, size)
ai_rate = ai_policy(trace, size)

print(f"LRU  : {lru_rate}%")
print(f"FIFO : {fifo_rate}%")
print(f"LFU  : {lfu_rate}%")
print(f"AI   : {ai_rate}%")

policies = ['LRU', 'FIFO', 'LFU', 'AI']
rates = [lru_rate, fifo_rate, lfu_rate, ai_rate]
colors = ['#1D9E75', '#378ADD', '#D85A30', '#7F77DD']

plt.figure(figsize=(8, 5))
bars = plt.bar(policies, rates, color=colors, width=0.5)
plt.title('Cache Replacement Policy Comparison', fontsize=14)
plt.ylabel('Hit Rate %')
plt.ylim(0, 100)
for bar, rate in zip(bars, rates):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
             f'{rate}%', ha='center', fontsize=11, fontweight='bold')
plt.tight_layout()
plt.show()