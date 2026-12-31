import pandas as pd
# Paste the jobs list above and calculate total boxes and revenue
jobs = [
    {"client": "Kamau", "boxes_used": 30, "price_per_box": 1800},
    {"client": "Mutua", "boxes_used": 48, "price_per_box": 2100},
    {"client": "Odhiambo", "boxes_used": 20, "price_per_box": 1600},
    {"client": "Wanjiru", "boxes_used": 60, "price_per_box": 2200},
]
Total = 0
Revenue = 0

for j in jobs:
   Total += j["boxes_used"]
   revenue = j["boxes_used"] * j["price_per_box"]
   Revenue += revenue

print("Total:" ,Total)
print(f"Revenue: KES {Revenue}")