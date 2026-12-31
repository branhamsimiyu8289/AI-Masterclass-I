def check_steps(steps, goal=8000):
    if steps >= goal:
        print(f"{steps} steps - Goal of {goal} hit.")
    else:
        print(f"{steps} steps - Goal of {goal} missed.")

# Uses the default goal of 8000
check_steps(9200)
check_steps(7500)

# Override the default goal
check_steps(9200, goal=10000)
check_steps(11500, goal=10000)

print("\n")

def log_day(steps, water=8, protocol="OMAD"):
    print(f"Steps: {steps} | Water: {water} glasses | Protocol: {protocol}")

log_day(9200)                        # Uses both defaults
log_day(10500, water=9)              # Override water only
log_day(8800, water=7, protocol="2MAD")  # Override both

print("\n")

def client_report(name, goal, sessions=4, bench_kg=60):
    print(f"{name} | Goal: {goal} | Sessions/week: {sessions} | Bench: {bench_kg}kg")

# Positional arguments
client_report("James", "fat loss")

# Keyword arguments: order does not matter
client_report(goal="muscle gain", name="Mwangi", bench_kg=100)

# Mix of positional and keyword
client_report("Sandra", "endurance", bench_kg=50)

print(f"\n")

step_goal = 8000  # Global variable

def check_today(steps):
    result = "hit" if steps >= step_goal else "missed"  # result is local
    print(f"Goal {result}: {steps} steps")

check_today(9200)
check_today(7000)

# This would cause an error - result does not exist here:
# print(result)

print(f"\n")

def calculate_bmi(weight_kg, height_m):
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 1)

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

weight = 68.56
height = 1.78
bmi = calculate_bmi(weight, height)
category = bmi_category(bmi)

print(f"Weight: {weight}kg | Height: {height}m")
print(f"BMI: {bmi} | Category: {category}")

print(f"\n")

def weekly_report(name, steps_list, goal=8000):
    days_on_target = 0
    for steps in steps_list:
        if steps >= goal:
            days_on_target += 1
    avg_steps = sum(steps_list) / len(steps_list)
    print(f"===={name}'s Weekly Report====")
    print(f"Days Tracked: {len(steps_list)}")
    print(f"Days on Target: {days_on_target}/{len(steps_list)}")
    print(f"Average Steps: {avg_steps:.0f}")
    print()

weekly_report("Branham", [9200, 7500, 10500, 8800, 10000, 12000, 8000])
weekly_report("Owen", [7000, 8000, 7500, 9000, 8500, 9500, 10000], goal=9000)