from simulation import run_simulations
from analysis import plot_win_rate_vs_p, plot_rounds_distribution

def main():
    # Test parameters
    k, N, p = 10, 20, 0.5
    
    # Run simulation
    results = run_simulations(10000, k, N, p)
    print(f"Win rate: {results['win_rate']}")
    print(f"Average rounds: {results['average_rounds_to_end']}")
    
    # Call plot functions (will be implemented later)
    # plot_win_rate_vs_p(k, N)
    # plot_rounds_distribution(k, N, p)

if __name__ == "__main__":
    main()