import random

def flip_coin(p=0.5):
    """Single coin flip with probability p of heads"""
    return random.random() < p

def thousand_flips(p=0.5):
    heads_count = 0
    for i in range(1000):
        if flip_coin(p):
            heads_count += 1
    return heads_count

# Run 100 experiments of 1000 flips each
final_results = []
for i in range(100):
    heads = thousand_flips(p=0.5)  # Fair coin
    final_results.append(heads)

print("Final 100 counts of heads:")
print(final_results)