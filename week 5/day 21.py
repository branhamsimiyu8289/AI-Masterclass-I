# In VS Code (requires: pip install requests)
import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)

print(response.status_code)
print(response.json())

{
  "id": 1,
  "name": "Leanne Graham",
  "username": "Bret",
  "email": "Sincere@april.biz"
}

import requests

user_id = 1
url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

response = requests.get(url)

if response.status_code == 200:
    user = response.json()
    print(f"Name: {user['name']}")
    print(f"Email: {user['email']}")
    print(f"Username: {user['username']}")
else:
    print("Request failed:", response.status_code)
print("\n")

# Simulates what response.json() returns from a fitness API
data = {
    "user_id": 1,
    "name": "Branham Simiyu",
    "date": "2024-11-18",
    "steps": 9200,
    "water_glasses": 8,
    "cold_shower": True,
    "fasting_protocol": "OMAD",
    "sleep_hours": 7.5,
    "workout_completed": True
}

print("Name:", data["name"])
print("Steps:", data["steps"])
print("Protocol:", data["fasting_protocol"])
print("Cold shower:", data["cold_shower"])
print("Sleep:", data["sleep_hours"], "hours")
print("\n")

data = {
    "user": {
        "id": 1,
        "name": "Sandra Weru",
        "city": "Nairobi"
    },
    "metrics": {
        "steps": 10500,
        "sleep_hours": 8.0,
        "bench_press_kg": 80
    },
    "skills": ["welding", "tiling", "copywriting"]
}

print(data["user"]["name"])
print(data["user"]["city"])
print(data["metrics"]["steps"])
print(data["metrics"]["bench_press_kg"], "kg bench press")
print("Skills:", data["skills"])
print("First skill:", data["skills"][0])
print("\n")

records = [
    {"name": "Patrick Njiru", "steps": 9100, "water_glasses": 7},
    {"name": "Grace Achieng", "steps": 8400},           # no water logged
    {"name": "Brian Kamau",   "steps": 10200, "water_glasses": 9},
]

for r in records:
    water = r.get("water_glasses", "not logged")
    print(f"{r['name']}: steps={r['steps']}, water={water}")
print("\n")

logs = [
    {"name": "James Omondi",  "steps": 9200,  "protocol": "OMAD"},
    {"name": "Sandra Weru",   "steps": 10500, "protocol": "2MAD"},
    {"name": "Patrick Njiru", "steps": 8100,  "protocol": "OMAD"},
    {"name": "Grace Achieng", "steps": 11000, "protocol": "OMAD"},
    {"name": "Brian Kamau",   "steps": 7400,  "protocol": "2MAD"},
    {"name": "Kevin Mwangi",  "steps": 10800, "protocol": "OMAD"},
]

# OMAD users who hit 10,000 steps
goal_hitters = [
    r for r in logs
    if r["protocol"] == "2MAD" and r["steps"] >= 10000
]

print("2MAD users who hit 10k steps:")
for r in goal_hitters:
    print(f"  {r['name']}: {r['steps']} steps")
