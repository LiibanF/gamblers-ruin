import random

def run_trial(k, n, p):
    """
    simulate one trial of gambler's ruin
    k: starting wealth
    n: target wealth
    p: probability of winning each round
    Returns: (outcome, rounds) where outcome is 'win' or 'ruin'
    """
    rounds = 0
    wealth = k
    while wealth > 0 and wealth < n:
        # Each round: win $1 (prob p) or lose $1 (prob 1-p)
        rounds += 1
        if random.random() < p:
            wealth += 1
        else:
            wealth -= 1
    if wealth == 0:
        outcome = 'ruin'
    else:
        outcome = 'win'
        
    return outcome, rounds
    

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
