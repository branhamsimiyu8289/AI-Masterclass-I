# List of 7 daily step counts for one week of the SMP
steps = [8200, 5100, 11300, 6800, 9400, 4200, 10100]

# --- Task 1: For loop to print each day's count and target status ---
print("--- Daily Step Counts and Targets ---")
for day_num, count in enumerate(steps, start=1):
    status = "hit" if count >= 8000 else "did not hit"
    print(f"Day {day_num}: {count} steps ({status} the 8000 steps target)")

# --- Task 2: Calculate weekly average skipping days below 5000 ---
valid_steps_sum = 0
valid_days_count = 0

for count in steps:
    if count < 5000:
        continue  # Skip any day below 5000 steps
    valid_steps_sum += count
    valid_days_count += 1

# Prevent division by zero if all days were under 5000
weekly_average = valid_steps_sum / valid_days_count if valid_days_count > 0 else 0

# --- Task 3: While loop to count consecutive streak days ---
streak_count = 0
index = 0

# Check consecutive days starting from the beginning (index 0)
while index < len(steps) and steps[index] >= 8000:
    streak_count += 1
    index += 1

# --- Final Weekly Summary ---
print("\n--- Final Weekly Summary ---")
print(f"Total Valid Days (>= 5000 steps): {valid_days_count}")
print(f"Average Steps (excluding < 5000): {weekly_average:.2f}")
print(f"Consecutive Streak Count from start: {streak_count}")