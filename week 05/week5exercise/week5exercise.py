#Exercise 1: HTTP requests
import urllib.request, json
# Fetch a public API and print the response
url = "https://httpbin.org/json"
with urllib.request.urlopen(url) as response:
    data = json.loads(response.read())
print(json.dumps(data, indent=2))
print()

import json
# Parse this nested JSON and print the author and title
response = '{"book": {"title": "Clean Code", "author": "Robert Martin", "year": 2008}}'
data = json.loads(response)
book = data["book"]
print(f"Title:  {book['title']}")
print(f"Author: {book['author']}")
print(f"Year:   {book['year']}")
print()

import urllib.request, json
# Make a request with a custom header
req = urllib.request.Request(
    "https://httpbin.org/headers",
    headers={"X-Custom-Header": "AmerixMasterclass"}
)
with urllib.request.urlopen(req) as r:
    data = json.loads(r.read())
print(data["headers"])
print()

import urllib.request, json
# Fetch a joke from a public API and print it
url = "https://official-joke-api.appspot.com/random_joke"
try:
    with urllib.request.urlopen(url, timeout=5) as r:
        joke = json.loads(r.read())
    print(joke['setup'])
    print(joke['punchline'])
except Exception as e:
    print(f"Could not fetch joke: {e}")
print()

#Welding job quote
import json

# Simulated API response from a steel supplier
response_text = '''
{
    "supplier": "Nairobi Steel Ltd",
    "date": "2026-07-27",
    "prices": {
        "mild_steel_sheet": 4500,
        "angle_iron": 2800,
        "square_tube": 3200
    },
    "currency": "KES",
    "unit": "per metre"
}
'''

data = json.loads(response_text)

print("*" * 40)
print(f"Supplier:  {data['supplier']}")
print(f"Date:      {data['date']}")
print("-" * 40)
print(f"\nSteel prices ({data['currency']} {data['unit']}):")
for item, price in data["prices"].items():
    print(f"  {item.replace('_', ' ').title():>6}: KES {price:,}")


# One steel door frame: 3 pieces of angle iron (2m each) + 1 mild steel sheet
angle_cost = data["prices"]["angle_iron"] * 2 * 3
sheet_cost = data["prices"]["mild_steel_sheet"]
frame_cost = angle_cost + sheet_cost

print("-" * 40)
print(f"\nDoor frame quote:")
print(f"  Angle iron (3 x 2m): KES {angle_cost:,}")
print(f"  Mild steel sheet:    KES {sheet_cost:,}")
print(f"  Total:               KES {frame_cost:,}")
print("-" * 40)
print(f"\n")

import json

# Simulated crop market API response
response_text = '''
{
    "market": "Wakulima Market, Nairobi",
    "date": "2026-07-27",
    "prices_per_bag_kes": {
        "maize": 3800,
        "beans": 9200,
        "wheat": 5500,
        "sorghum": 3200
    },
    "bag_weight_kg": 90
}
'''

data = json.loads(response_text)

# Farmer's current stock in bags
stock = {"maize": 12, "beans": 5, "wheat": 8, "sorghum": 20}

print("=" * 50)
print(f"Market: {data['market']}")
print(f"Date: {data['date']}\n")
print("Crop Valuation:")
print("-" * 50)

print(f"{'CROP':<10} {'BAGS':>5} {'PRICE/BAG':>15} {'VALUE':>15}")
print("-" * 50)
total_value = 0
for crop, bags in stock.items():
    price = data["prices_per_bag_kes"][crop]
    value = bags * price
    print(f"{crop.title():<10} {bags:>5} {price:>15,} {value:>15,}")
    total_value += value
print("-" * 50)
print(f"\nTotal stock value: KES {total_value:,}")
print("\n")

import json
#simulated API response for morning exercise data
response_text = '''
{
    "date": "2026-07-27",
    "work outs": [
        {"type": "push-ups", "count": 50},
        {"type": "sit-ups", "count": 40},
        {"type": "squats", "count": 60}
    ],
    "resistant workout": [
        {"type": "Barbell curls", "sets": 3, "reps": 12},
        {"type": "Tricep dips", "sets": 3, "reps": 15},
        {"type": "Shoulder press", "sets": 3, "reps": 10},
        {"type": "Deadlifts", "sets": 3, "reps": 8},
        {"type": "Bench press", "sets": 3, "reps": 10}
    ]
}
'''
data = json.loads(response_text)

print("=" * 50)
print(f"Date: {data['date']}")
print("Morning Exercises:")
print("-" * 50)
print(f"WARM UPS:")
for exercise in data["work outs"]:
    print(f"  {exercise['type'].title():<15}: {exercise['count']} reps")
print("-" * 50)
print("Resistant Workout:")
for exercise in data["resistant workout"]:
    print(f"  {exercise['type'].title():<15}: {exercise['sets']} sets of {exercise['reps']} reps")
#total reps for resistant workout
total_reps = sum(ex["sets"] * ex["reps"] for ex in data["resistant workout"])
print("-" * 50)
#estimate calories burned (approx 0.1 calories per rep)
calories_burned = total_reps * 0.9
print("Total resistant workout reps:", total_reps)
print(f"Total calories burned: {calories_burned:.1f} calories")
print("=" * 50)