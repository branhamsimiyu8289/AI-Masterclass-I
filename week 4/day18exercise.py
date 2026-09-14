import json

week_report = {
    "name": "Branham Simiyu",
    "steps": [9200, 10500, 8800, 11000, 7600, 12000],
    "fasting_protocols": ["OMAD", "2MAD", "OMAD", "Autophagy Marathon", "OMAD", "2MAD"],
    "water_glasses": [8, 7, 0, 9, 6, 10],
    "sleep_hours": [7.5, 8, 6.5, 7, 8.5, 9]
}
#convert to JSON string
json_string = json.dumps(week_report, indent=2)
print("JSON output:")
print(json_string)

#load back and calculate average steps
parsed_report = json.loads(json_string)
average_steps = sum(parsed_report["steps"]) / len(parsed_report["steps"])
print(f"\nAverage steps for the week: {average_steps:.2f}")
print("\n")
print(parsed_report)