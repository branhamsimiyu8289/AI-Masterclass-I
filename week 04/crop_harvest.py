import csv, io

harvest_csv = """field,crop,bags_harvested,target_bags
Field A,Maize,150,200
Field B,Wheat,80,100
Field C,Rice,120,150
Field D,Soybeans,90,100
Field E,Sorghum,60,80"""

reader = csv.DictReader(io.StringIO(harvest_csv))
print(f"{'Field':<15}  {'Crop':<10}  {'Bags Harvested':>10}  {'Target Bags':>8}   {'Status':>12}   {'% of Target':>15}")
print("-" * 90)
for row in reader:
    harvested = int(row["bags_harvested"])
    target = int(row["target_bags"])
    pct = (harvested / target) * 100
    status = "On Target" if harvested >= target else f"Short by {target - harvested} bags"
    print(f"{row['field']:<15}  {row['crop']:<10}  {harvested:<10}  {target:>8}  {status:>25}  ({pct:.2f}%)")