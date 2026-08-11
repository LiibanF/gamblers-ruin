# Gambler's Ruin Monte Carlo Simulation

A simulation engine modeling wealth trajectories in repeat bet scenarios with variable probability.

## What It Does
Simulates the classic "gambler's ruin" problem: starting with wealth k, betting repeatedly with probability p of winning $1 (or losing $1), until reaching target wealth N or ruin. Runs thousands of trials and validates empirical results against theoretical predictions.

## How to Run
```bash
python main.py
```

## Example Output
Win rate: 0.499
Average rounds: 98.8464

## Key Learnings
- Monte Carlo simulation validates probability theory through empirical testing
- Randomness requires high sample sizes (10,000 trials) to converge to theory
- Three file architecture (simulation, analysis, main) separates concerns cleanly