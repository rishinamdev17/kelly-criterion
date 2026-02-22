import matplotlib.pyplot as plt
import numpy as np
from experiment1 import results
from experiment2 import results2
# ==============================
# Experiment 1 - Separate Plots
# ==============================

for name, wealth in results.items():
    plt.figure(figsize=(8,5))

    log_wealth = np.log(wealth)

    plt.hist(log_wealth, bins=100, density=True)
    plt.axvline(np.mean(log_wealth), linestyle='--', label="Mean")
    plt.axvline(np.median(log_wealth), linestyle='-', label="Median")

    plt.title(f"{name} - Log Final Wealth")
    plt.xlabel("Log Final Wealth")
    plt.ylabel("Density")
    plt.legend()
    plt.show()
# =======================================
# Experiment 2 - All Strategies Together
# =======================================

plt.figure(figsize=(10,6))

for name, wealth in results2.items():
    log_wealth = np.log(wealth)

    plt.hist(log_wealth, bins=100, alpha=0.4, density=True, label=name)
    plt.axvline(np.mean(log_wealth), linestyle='--')
    plt.axvline(np.median(log_wealth), linestyle='-')

plt.title("Experiment 2: Estimation Error Impact")
plt.xlabel("Log Final Wealth")
plt.ylabel("Density")
plt.legend()
plt.show()