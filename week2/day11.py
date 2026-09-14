daily_habits = ["8 glasses water", "8000 steps", "cold shower", "OMAD fast", "workout"]
print(daily_habits[0])  # First item
print(daily_habits[2])  # Third item
print(daily_habits[4])  # Last item
print("\n")  

weekly_steps = [9200, 10500, 8800, 11000, 7600, 9400, 10200]
print("Last day:", weekly_steps[-1])
print("Second to last:", weekly_steps[-2])
print("First day:", weekly_steps[-7])
print("\n")

weekly_steps = [9200, 10500, 8800, 11000, 7600, 9400, 10200]
print("Days tracked:", len(weekly_steps))

skills = ["welding", "tiling", "upholstery", "phone repair", "copywriting"]
print("Skills in list:", len(skills))
print("\n")

weekly_steps = [9200, 10500, 8800, 11000, 7600, 9400, 10200]

for steps in weekly_steps:
    if steps >= 10000:
        print(steps, "steps - Goal exceeded")
    elif steps >= 8000:
        print(steps, "steps - Goal hit")
    else:
        print(steps, "steps - Below goal")
print("\n")

skills_learned = ["welding", "tiling", "copywriting", "phone repair"]

if "welding" in skills_learned:
    print("Welding is in the list.")

if "beekeeping" not in skills_learned:
    print("Beekeeping not found. Add it to the list.")
print("\n")

week_steps = [9200, 7400, 10500, 8800, 6900, 11000, 9600]

for steps in week_steps:
    if steps >= 8000:
        print(steps, "- Goal hit")
    else:
        print(steps, "- Below goal")

print("Days tracked:", len(week_steps))