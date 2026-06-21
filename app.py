import matplotlib.pyplot as plt

policies = ['LRU', 'FIFO', 'LFU']
hit_rates = [40.0, 30.0, 30.0]

plt.bar(policies, hit_rates, color=['green', 'blue', 'orange'])
plt.title('Cache Policy Comparison')
plt.ylabel('Hit Rate %')
plt.ylim(0, 100)
plt.show()