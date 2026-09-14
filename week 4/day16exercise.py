#simulate writing a week of disclipline logs as lines then read tem and count how many days recorded above 8000 

import io

week_data = """Steps: 9200
Tuesday: 7500
Wednesday: 8000
Thursday: 10000
Friday: 6500
Saturday: 8500
Sunday: 9000
"""

goal = 8000
days_count = 0

f = io.StringIO(week_data)
for line in f:
    line = line.strip()
    if ":" in line:
            day, steps_str = line.split(":", 1)
            steps = int(steps_str.strip())
            status = "Goal hit" if steps >= goal else "Goal not hit"
            print(f"{day}: {steps} steps - {status}")
            if steps >= goal:
                days_count += 1

print(f"\nTotal days with steps above {goal}: {days_count}")
print(f"\nDays on goal: {days_count}/7")
print(f"\n")

import io
#daily egg collection log: eggs_collection, feed_kg, water_liters
farm_log = """Pen X: 12 eggs, 5 kg feed, 10 liters water
Pen Y: 15 eggs, 6 kg feed, 12 liters water
Pen Z: 10 eggs, 4 kg feed, 8 liters water

"""

total_eggs = 0
total_feed = 0
total_water = 0
low_egg_pens = []

f = io.StringIO(farm_log)
for line in f:
    line = line.strip()
    if ":" in line:
        pen, data_str = line.split(":", 1)
        data_parts = data_str.split(",")
        eggs = int(data_parts[0].strip().split()[0])
        feed = int(data_parts[1].strip().split()[0])
        water = int(data_parts[2].strip().split()[0])

        total_eggs += eggs
        total_feed += feed
        total_water += water

        if eggs < 12:
            low_egg_pens.append(pen.strip())
print(f"\nTotal eggs collected: {total_eggs}")
print(f"Total feed used: {total_feed} kg")
print(f"Total water used: {total_water} liters")
print(f"Pens with low egg production: {', '.join(low_egg_pens)}")