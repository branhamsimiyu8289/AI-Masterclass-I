week_log = [
    {"day": "Monday", "steps": 8200, "fasting_protocol": "OMAD"},
    {"day": "Tuesday", "steps": 5100, "fasting_protocol": "2MAD"}, 
    {"day": "Wednesday", "steps": 11300, "fasting_protocol": "OMAD"},
    {"day": "Thursday", "steps": 6800, "fasting_protocol": "Autophagy marathon"},
    {"day": "Friday", "steps": 9400, "fasting_protocol": "OMAD"}
]
total = 0
for log in week_log:
    total += log["steps"]
    print(f"{log['day']} |  {log['steps']} steps, | {log['fasting_protocol']}")
print(f"Total steps for the week: {total}")
average_steps = total // len(week_log)
print(f"Average steps per day: {average_steps}")