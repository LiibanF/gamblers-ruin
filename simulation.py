# What does this file do?
# k = your starting wealth (dollars you have at the beginning)
# N = your target wealth (the goal you're trying to reach)
# p = probability of winning each individual round


import random

def run_trial(k, n, p):
    rounds = 0
    wealth = k
    while wealth > 0 and wealth < n:
        # Each round: win $1 (prob p) or lose $1 (prob 1-p)
        rounds += 1
        if random.random() > p:
            wealth += 1
        else:
            wealth -= 1
    if wealth == 0:
        outcome = 'ruin'
    else:
        outcome = 'win'
        
    return outcome, rounds
    

result = run_trial(10, 20, 0.5)
print(result)
result = run_trial(10, 20, 0.5)
print(result)
result = run_trial(10, 20, 0.5)
print(result)