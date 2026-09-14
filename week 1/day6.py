weekly_steps = [8200, 5100, 11300, 6800, 9400, 4200, 10100]
for steps in weekly_steps:
    if steps >= 8000:
        print(f"{steps} steps - Goal hit!")
    else:
        print(f"{steps} steps. Keep pushing!")

print("Days tracked:", len(weekly_steps))