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


def run_simulations(num_trials, k, n, p):
    wins = 0
    total_rounds = 0
    for i in range(num_trials):
        outcome, rounds = run_trial(k, n, p)
        if outcome == 'win':
            wins += 1
        total_rounds += rounds
        win_rate = wins / num_trials
        average_rounds = total_rounds / num_trials
    return {'win_rate': win_rate, 'average_rounds_to_end': average_rounds}
    
results = run_simulations(1000, 10, 20, 0.5)
print(results)  