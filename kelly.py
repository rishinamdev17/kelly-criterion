import numpy as np

def kelly_fraction(p, s, t):
    q = 1 - p
    return (p / s) - (q / t)

def simulate_path(p, s, t, f, n_rounds=500, initial=1.0):
    wealth = initial
    path = [wealth]

    for _ in range(n_rounds):
        if np.random.rand() < p:
            wealth *= (1 + f * t)
        else:
            wealth *= (1 - f * s)
        path.append(wealth)

    return np.array(path)

def monte_carlo(p, s, t, f, n_sims=5000, n_rounds=500):
    final_wealth = []

    for _ in range(n_sims):
        path = simulate_path(p, s, t, f, n_rounds)
        final_wealth.append(path[-1])

    return np.array(final_wealth)
