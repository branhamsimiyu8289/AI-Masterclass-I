my_log = {
    "steps": 7200,
    "water_glasses": 8,
    "fasting_protocol": "OMAD",
    "cold_shower": True,
    "sleep_hours": 7
    }
for key, value in my_log.items():
        print(f"{key}: {value}")
print()
if my_log["steps"] >= 8000:
    print("Target hit.")
else:
    print("Step goal missed.")
print("Steps Today:", my_log["steps"])
print("Water Glasses Today:", my_log["water_glasses"])

