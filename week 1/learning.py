steps = 9200
water_glass = 8
fasting =  True
page_read = 30
bench_press_reps = 10
name = "Amerix Student"

print(steps)
print(water_glass)
print(fasting)
print(page_read)
print(bench_press_reps)
print(name)

#int
steps = 9200
#float
body_weight_kgs = 69.8
#str
skill_of_the_day = "python"
#bool
cold_shower = True

print("Steps Today:", steps)
print("Body Weight:", body_weight_kgs, "kg")
print("Skill:", skill_of_the_day)
print("Cold shower done:", cold_shower)

steps = 9200
water_glass = 8
fasting =  True
page_read = 30
bench_press_reps = 10

print(type(steps))
print(type(water_glass))
print(type(fasting))
print(type(page_read))
print(type(bench_press_reps))

steps = 10000
water_glass = 7
skill = "Javascript"
cold_shower = True

print(f"Steps: {steps}")
print(f"Water: {water_glass} glasses")
print(f"Skills Today: {skill}")
print(f"Took a cold bath: {cold_shower}")
print(f"You walked {steps} and drank {water_glass} glasses of water.")

steps = 8200
print("Morning steps:", steps)

steps = 9400 #update the variable
print("End of the day steps:", steps)

steps = steps + 1000 #add 1000 to the current value
print("Steps after the evening walk")

#int
steps = 8400
steps = 9000
#float
mpesa_balance = 200.9
#bool
cold_bath = True
#str
activity = "Zipling"

print(f"Today I walked {steps} steps, then I went for {activity}.")

morning_steps = 4200
afternoon_steps = 5000

#addition
total_steps = morning_steps + afternoon_steps
print(f"Total Steps: {total_steps}")

#substraction
steps_remaining = 10000 - total_steps
print("Steps to reach 10000: {steps_remaining}")

#multiplication
weekly_target = 8000*7
print(f"Weekly steps target {weekly_target}")

#division
daily_average = 65000/7
print(f"Daily average this week: {daily_average}")

bench_press_sets = 7
reps_per_set = 10
weight_per_rep_kg = 80

total_reps = bench_press_sets * reps_per_set
total_volume_kg = total_reps * weight_per_rep_kg
reps_per_minute = total_reps // 4

print("===BENCH PRESS SESSION.==")
print(f"Sets: {bench_press_sets}")
print(f"Reps per Set: {reps_per_set}")
print(f"Reps per minute: {reps_per_minute}")

steps = 7200
water_glass = 8
sleep_hours = 6
fasting = "OMAD"

print(steps >= 8000)
print (water_glass == 6)
print(sleep_hours > 6)
print(fasting != "None")

if steps >= 9200:
    print("Steps target hit.")

print("Daily check complete.")

steps = 9000

if steps >= 8000:
    print("Target hit. Well done.")
else:
    print(f"Target missed. You need {8000 - steps} more steps.")

steps = 4000

if steps >= 8000:
    print("Exellent. 10,000 steps exceeded.")
elif steps >= 8000:
    print("On target. 8000 steps hit.")
elif steps >= 5000:
    print("Halfway. Below target but moving.")
else:
    print("Below 5000. Today was sedentary.")

steps = 9200
water_glass = 8
cold_shower = True
sleep_hours = 7

if steps >= 8000 and water_glass >= 8:
    print("Steps and water: both on target.")
else:
    print("Steps or water below target.")
if sleep_hours >= 7 and cold_shower:
    print("Sleep and cold shower: both done.")
else:
    print("Sleep or cold shower missed.")

workout_done = True
weight_lifted_kg = 5200
personal_best_kg = 5000

if workout_done:
    print("Workout logged.")
    if weight_lifted_kg > personal_best_kg:
        print("New personal best! Previous:", personal_best_kg, "kg")
    else:
        print("Solid session. No new record today.")
else:
    print("Rest day. No workout logged.")

import math

steps = 9400
target = 10000

progress_pct = (steps / target) * 100
rounded = math.floor(progress_pct)   # math.floor rounds DOWN to nearest whole number

print("Steps today:", steps)
print("Progress:", rounded, "%")

if progress_pct >= 100:
    print("Target hit.")
elif progress_pct >= 80:
    print("Close. Push the last", target - steps, "steps.")
else:
    print("Still", target - steps, "steps to go.")

for day in range(1, 8):
        print("Steps goat: 8000 steps")
glasses = 0
while glasses < 8:
    glasses = glasses + 1
    print("Glasses of water drank:", glasses)

daily_steps = [8000, 9200, 10000, 7500, 8800, 9400, 10200]
target = 10000

for steps in daily_steps:
    print(f"Checking: {steps} steps")
    if steps >= target:
        print("Target hit.")
        break

daily_steps = [3200, 7100, 8000, 9200, 10000, 7500, 8800, 9400, 10200]
minimum = 7000

total = 0
valid_days = 0

for steps in daily_steps:
    if steps < minimum:
        print(f"Skipping {steps} steps. Below minimum.")
        continue
    total += steps
    valid_days += 1
    print(f"\nValid day: {valid_days}")
    print(f"Total steps (valid days): {total}")
    print(f"Average: {total / valid_days}")

water_glasses = [0, 6, 8, 7, 5, 9, 10]
print("Last day water intake:", water_glasses[-1])
print("Days tracked:", len(water_glasses))

daily_habits = ["8 glasses, 8000 steps, 7 hours sleep"]
for habit in daily_habits:
    print("Daily habit:", habit)

weekly_steps = [8200, 5100, 11300, 6800, 9400, 4200, 10100]
for steps in weekly_steps:
    if steps >= 8000:
        print(f"Steps: {steps} - Target hit.")
    elif steps >= 5000:
        print(f"Steps: {steps} - Below target but moving.")
    else:


        print(f"Steps: {steps} - Sedentary day.")

skills = ["welding", "python", "javascript", "html", "css", "sql"]
print("Before:", skills)
skills.append("git")
print("After:", skills)
skills.insert(2, "docker")
print("Final:", skills)

weekly_steps = [8200, 5100, 11300, 6800, 9400, 4200, 10100]
print("Before:", weekly_steps)
removed = weekly_steps.pop(1)  # remove the second item (index 1)
print("After:", weekly_steps)
print("Removed value:", removed)  # print the removed value
weekly_steps.remove(6800)  # remove the value 6800
print("Final:", weekly_steps)

weekly_steps = [8200, 5100, 11300, 6800, 9400, 4200, 10100]
print("Unsorted:", weekly_steps)

weekly_steps.sort()  # sort the list in ascending order
print("Sorted:", weekly_steps)

weekly_steps.reverse()  # reverse the order of the list
print("Reversed:", weekly_steps)

daily_log = {
    "steps": 9200,
    "water_glasses": 8,
    "cold_shower": True,
    "sleep_hours": 7,
    "fasting_protocol": "OMAD"
}

print("Before update:", daily_log)
daily_log["steps"] = 10000  # update steps
print("After update:", daily_log)
del daily_log["fasting_protocol"]  # remove fasting_protocol
print("After deletion:", daily_log)

#loop through keys and values
for key, value in daily_log.items():
    print(f"{key}: {value}")
#loop through keys only
for key in daily_log:
    print(f"Key: {key}")

client_info = {
    "name": "Amerix Student",
    "age": 20,
    "weight_kg": 69.8,
    "height_cm": 182,
    "goals": ["build muscle", "increase stamina", "improve flexibility"]
}
print("Client Profile:")
for key, value in client_info.items():
    print(f"{key}: {value}")

