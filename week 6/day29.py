#creating a NumPy array 
import numpy as np

# From a Python list
steps = np.array([9200, 10500, 8800, 11000, 7600, 9400, 10200])
print("steps array:", steps)
print("type:", type(steps))
print("dtype:", steps.dtype)
print("shape:", steps.shape)

# Zeros and ones
print("\nnp.zeros(5):", np.zeros(5))
print("np.ones(5):", np.ones(5))

# Range of numbers
print("np.arange(1, 8):", np.arange(1, 8))

# Evenly spaced
print("np.linspace(0, 1, 5):", np.linspace(0, 1, 5))
print()
print("np.linspace(0, 10, 5):", np.linspace(0, 10, 5))
print()
print()

#vectorized operations
import numpy as np

steps = np.array([9200, 10500, 8800, 11000, 7600, 9400, 10200])
goal  = 10000

# All at once, no loop needed
deficit = steps - goal
print("Steps vs 10k goal:", deficit)

# Percentage of goal achieved
pct = (steps / goal * 100).round(1)
print(f"Percent of goal:, {pct} ")

# Boolean mask: which days hit the goal?
hit = steps >= goal
print("Hit goal:", hit)
print("Days hitting goal:", steps[hit])
print("Days missing goal:", steps[~hit])
print()
print()


# 28-day  statistical analysis
import numpy as np

# 4 weeks of daily steps (28 days)
steps_28 = np.array([
    9200, 10500, 8800, 11000, 7600, 9400, 10200,
    8900, 10800, 9100, 11200, 7900, 10000, 9700,
    9500, 10300, 8600, 11500, 8200, 9800, 10600,
    9000, 10100, 8400, 10900, 7500, 9600, 10400
])

print(f"28-day step analysis")
print(f"  Mean:        {np.mean(steps_28):,.0f}")
print(f"  Median:      {np.median(steps_28):,.0f}")
print(f"  Std dev:     {np.std(steps_28):,.0f}")
print(f"  Min:         {np.min(steps_28):,}")
print(f"  Max:         {np.max(steps_28):,}")
print(f"  Total:       {np.sum(steps_28):,}")
print(f"  75th pctile: {np.percentile(steps_28, 75):,.0f}")
print(f"  Days 10k+:   {np.sum(steps_28 >= 10000)}/28")
print()
print()


#array slicing and indexing
import numpy as np

steps = np.array([9200, 10500, 8800, 11000, 7600, 9400, 10200])
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

print("First 3 days:", steps[:3])
print("Last 2 days:", steps[-2:])
print("Weekdays (Mon-Fri):", steps[:5])
print("Weekend:", steps[5:])

print()
# Best week start: first day above 10k
first_10k = np.argmax(steps >= 10000)   # index of first True
print(f"First 10k+ day: {days[first_10k]} with {steps[first_10k]:,} steps")

# Sort and show progression
sorted_steps = np.sort(steps)
print("Steps sorted low to high:", sorted_steps)
print()
print()

#NumPy with pandas
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "day":      ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "steps":    [9200, 10500, 8800, 11000, 7600, 9400, 10200],
    "sleep_hr": [7.5, 8.0, 6.5, 7.0, 9.0, 7.5, 8.0],
    "bench_press_kg": [80, 82, 78, 85, 75, 80, 83],
})

# Pull a column as a NumPy array
steps_arr = df["steps"].to_numpy()
print("NumPy array from pandas column:", steps_arr)
print("Type:", type(steps_arr))

# Use NumPy on it
print(f"\nMean:    {np.mean(steps_arr):,.0f}")
print(f"Std dev: {np.std(steps_arr):,.0f}")

# Add a normalized column back to the DataFrame
# Normalize to 0-1 range (min-max scaling)
df["steps_norm"] = (df["steps"] - df["steps"].min()) / (df["steps"].max() - df["steps"].min())
df["steps_norm"] = df["steps_norm"].round(3)
print("\nWith normalized steps:")
print(df[["day", "steps", "steps_norm"]].to_string())

#compute the correlation between steps and bench press weight
correlation = np.corrcoef(df["steps"], df["bench_press_kg"])[0, 1]
print(f"\nCorrelation between steps and bench press weight: {correlation:.3f}")