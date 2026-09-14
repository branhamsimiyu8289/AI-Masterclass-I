# In VS Code, this creates a file on your computer:
with open("daily_log.txt", "w") as f:
    f.write("Steps: 9200\n")
    f.write("Water: 8 glasses\n")
    f.write("Protocol: OMAD\n")
    f.write("Cold shower: Yes\n")

import io

# Simulating file write using in-memory buffer
file_content = io.StringIO()
file_content.write("Steps: 9200\n")
file_content.write("Water: 8 glasses\n")
file_content.write("Protocol: OMAD\n")
file_content.write("Cold shower: Yes\n")

print("File written. Contents:")
print(file_content.getvalue())



# In VS Code, this reads a file from your computer:
with open("daily_log.txt", "r") as f:
    content = f.read()
    print(content)

import io

# Simulate file content
file_data = """Steps: 9200
Water: 8 glasses
Protocol: OMAD
Cold shower: Yes
Sleep hours: 7.5
"""

# Simulate reading the whole file
f = io.StringIO(file_data)
content = f.read()
print("Full file content:")
print(content)



import io

file_data = """Steps: 9200
Water: 8 glasses
Protocol: OMAD
Cold shower: Yes
Sleep hours: 7.5
"""

f = io.StringIO(file_data)
lines = f.readlines()

print(f"Number of lines: {len(lines)}")
print()
for line in lines:
    line = line.strip()  # Remove newline character at end
    print("Line:", line)
print(f"\n")



# In VS Code:
with open("daily_log.txt", "a") as f:
    f.write("Pages read: 30\n")
    f.write("Workout: bench press\n")

import io

# Start with existing content
file_data = "Steps: 9200\nWater: 8 glasses\nProtocol: OMAD\n"

# Simulate append
file_data += "Pages read: 30\n"
file_data += "Workout: bench press 5x5 at 80kg\n"

print("File after appending:")
print(file_data)



import io

file_data = """Steps: 9200
Water: 8
Protocol: OMAD
Cold shower: Yes
Sleep hours: 7.5
Pages read: 30
"""

log = {}
f = io.StringIO(file_data)
for line in f:
    line = line.strip()
    if ":" in line:
        key, value = line.split(":", 1)
        log[key.strip()] = value.strip()

print("Parsed log:")
for key, value in log.items():
    print(f"  {key}: {value}")
print(f"\n")

#simulate writing a week of disclipline logs as lines then read them and count how many days recorded above 8000 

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