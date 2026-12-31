import csv
import io

csv_data = """day,steps,water,protocol,cold_shower
Monday,9200,8,OMAD,True
Tuesday,10500,9,2MAD,True
Wednesday,7600,6,OMAD,False
Thursday,11000,8,Autophagy Marathon,True
Friday,8000,7,OMAD,True
Saturday,6500,8,2MAD,False
Sunday,8500,7,OMAD,True"""

f = io.StringIO(csv_data)
reader = csv.DictReader(f)

valid_steps = []
for row in reader:
    steps = int(row["steps"])
    if steps >= 7000:
        valid_steps.append(steps)
        print(f"{row['day']} | {steps} steps | {row['protocol']}")
    else:
        print(f"{row['day']} | {steps} steps - flagged as invalid")

avg = sum(valid_steps) / len(valid_steps)
print(f"\nAverage steps for the week (valid days): {round(avg, 2)} steps")