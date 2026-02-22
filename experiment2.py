from kelly import kelly_fraction , monte_carlo
import numpy as np

true_p = 0.55
estimated_p = 0.60

s = 0.2
t = 0.3

# Kelly based on wrong estimate
f_wrong = kelly_fraction(estimated_p, s, t)

# Correct Kelly
f_true = kelly_fraction(true_p, s, t)

results2 = {
    "Correct Kelly": monte_carlo(true_p, s, t, f_true),
    "Overconfident Kelly": monte_carlo(true_p, s, t, f_wrong),
    "Half Kelly (robust)": monte_carlo(true_p, s, t, f_wrong / 2),
}

for name, wealth in results2.items():
    print(f"\n{name}")
    print("Median log wealth:", np.median(np.log(wealth)))
    print("Ruin Prob (<0.2):", np.mean(wealth < 0.2))

print("\nFractions:")
print("True Kelly:", f_true)
print("Wrong Kelly:", f_wrong)