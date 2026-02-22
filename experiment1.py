from kelly import kelly_fraction , monte_carlo
import numpy as np 
p = 0.55
s = 0.2
t = 0.3

f_star = kelly_fraction(p, s, t)
print("Kelly fraction:", f_star)

strategies = {
    "Full Kelly": f_star,
    "Half Kelly": f_star / 2,
    "Overbet 1.5x": 1.5 * f_star,
    "Fixed 10%": 0.10
}

results = {}

for name, f in strategies.items():
    results[name] = monte_carlo(p, s, t, f)

# analyze results
def summarize(results):
    for name, wealth in results.items():
        log_wealth = np.log(wealth)

        print(f"\n{name}")
        print("Median log wealth:", np.median(log_wealth))
        print("Mean log wealth:", np.mean(log_wealth))
        print("Std log wealth:", np.std(log_wealth))
        print("Ruin Prob (<0.2):", np.mean(wealth < 0.2))

if __name__ == "__main__":
    summarize(results)