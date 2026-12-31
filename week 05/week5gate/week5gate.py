# Paste the data dict above and extract the values
data = {
    "user": "Amerix",
    "followers": 1200000,
    "last_post": {
        "title": "Cold shower protocol",
        "likes": 4800
    }
}

# Extract the required values from the dictionary
follower_count = data["followers"]
last_likes = data["last_post"]["likes"]

# Print the values to match the expected output exactly
print(f"Followers: {follower_count}")
print(f"Last post likes: {last_likes}")
print("\n")

# Provided data dictionary
data = {
    "supplier": "Nairobi Steel Ltd",
    "prices": {
        "mild_steel_sheet": 4500,
        "angle_iron": 2800
    }
}

# Extract prices from the dictionary
sheet_price = data["prices"]["mild_steel_sheet"]
angle_iron_price = data["prices"]["angle_iron"]

# Calculate the costs
mild_steel_cost = sheet_price * 3
angle_iron_cost = angle_iron_price * 6
total = mild_steel_cost + angle_iron_cost

# Print the results in the exact requested format
print(f"Mild steel sheets (3): KES {mild_steel_cost}")
print(f"Angle iron (6m): KES {angle_iron_cost}")
print(f"Total: KES {total}")
print("\n")

data = {
    "driver": "Kamau Njoroge",
    "date": "2026-08-13",
    "trips": [
        {"route": "Westlands to CBD", "fare_kes": 560},
        {"route": "CBD to South B", "fare_kes": 420},
        {"route": "South B to Karen", "fare_kes": 980},
        {"route": "Karen to Westlands", "fare_kes": 720},
        {"route": "Westlands to Airport", "fare_kes": 740},
    ]
}

# Initialize tracking variables
total_trips = 0
total_earned = 0
highest_fare = 0
highest_route = ""

# Loop through each trip to count, sum, and find the highest fare
for trip in data["trips"]:
    total_trips += 1
    total_earned += trip["fare_kes"]
    
    # Track the highest paying trip
    if trip["fare_kes"] > highest_fare:
        highest_fare = trip["fare_kes"]
        highest_route = trip["route"]

# Print the results in the exact requested format
print(f"Total trips: {total_trips}")
print(f"Total earned: KES {total_earned}")
print(f"Highest trip: {highest_route} | KES {highest_fare}")