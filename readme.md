**KELLY CRITERION UNDER ESTIMATION  ERROR**

A Monte Carlo Study of Growth, Variance, and Robust Position Sizing.....

⸻

**Overview**

This project explores the behavior of the Kelly Criterion under realistic conditions — specifically, when the true edge is unknown and must be estimated.

While full Kelly maximizes expected log growth under perfect information, this project demonstrates that:

Estimation error can make full Kelly suboptimal in practice.

Using Monte Carlo simulations, I analyze:
	•	Full Kelly
	•	Fractional Kelly
	•	Overbetting
	•	Fixed-fraction strategies
	•	Kelly under probability misestimation

The results illustrate how overconfidence in edge estimation leads to increased variance, fat left tails, and reduced median growth.

⸻

**Key Concepts Demonstrated**

1️⃣ Log-Optimal Growth

Kelly maximizes:

E[log(Wʈ]

not expected wealth.

This distinction explains why median growth is more relevant than mean wealth in multiplicative systems.

⸻

2️⃣ Concavity of Log Growth

Expected log growth is concave in bet size.
	•	Slight underbetting → small reduction in growth
	•	Slight overbetting → disproportionately large reduction growth

This asymmetry explains why fractional Kelly often outperforms full Kelly when edge is uncertain.

⸻

3️⃣ Estimation Error Sensitivity

Small errors in probability estimation produce amplified errors in bet sizing:

ƒ* = (p/s)-(q/t)

Because Kelly is linear in p, even small misestimation significantly changes position size.

Monte Carlo results show:
	•	Increased left-tail risk
	•	Higher ruin probability
	•	Reduced median log wealth

⸻

 **EXPERIMENTS**

Experiment 1 — Strategy Comparison

Simulated 500 rounds across 5000 paths for:
	•	Full Kelly
	•	Half Kelly
	•	Overbet (1.5× Kelly)
	•	Fixed 10%

Observed:
	•	Variance scales approximately with ƒ^2
	•	Overbetting creates fat left tails
	•	Log wealth distribution approximates normal (CLT effect)

⸻

Experiment 2 — Estimation Error Impact

True probability: p = 0.55
Estimated probability: p̂ = 0.60

Results:
	•	Overconfident Kelly (based on p̂) underperforms correct Kelly
	•	Fractional Kelly improves robustness
	•	Ruin probability increases under overbetting
    •	Overbetting widens left-tail mass significantly
    
This demonstrates that full Kelly is optimal only under perfect knowledge- a condition that rarely exists in markets.

⸻

**Visualization**

The project visualizes:
	•	Log final wealth distributions
	•	Mean vs median separation
	•	Left-tail expansion under overbetting
	•	Variance compression under fractional Kelly

Key insight:

Extremely large positive outcomes do not compensate for multiplicative left-tail losses.

🏗 **Project Structure**

       kelly.py         → Kelly formula + Monte Carlo engine
       experiment1.py    → Strategy comparison
       experiment2.py    → Estimation error analysis
       plot.py           → Visualization

**Technical Details**
	•	Language: Python
	•	Libraries: NumPy, Matplotlib
	•	Simulations: 5000 paths × 500 rounds
	•	Wealth modeled multiplicatively
	•	Results evaluated in log space