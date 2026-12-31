import csv
import io

csv_data = """name,score1,score2,score3
James Omondi,85,90,78
Sandra Weru,72,,88
Patrick Njiru,91,87,94
Grace Achieng,60,bad data,70
Brian Kamau,55,48,62"""

f = io.StringIO(csv_data)
reader = csv.DictReader(f)

for row in reader:
    print(dict(row))

def parse_scores(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None
print("\n")
#test
print(parse_scores("85"))  # Should print 85
print(parse_scores("bad data"))  # Should print None
print(parse_scores(""))  # Should print None
print(parse_scores(None))  # Should print None

def calculate_average(scores):
    valid_scores = [score for score in scores if score is not None]
    if not valid_scores:
        return None
    return sum(valid_scores) // len(valid_scores)

def letters_to_grades(average):
    if average is None:
        return "N/A"
    elif average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


#test
print("\n")
scores_a = [85, 90, 78]
scores_b = [72, None, 88]
scores_c = [91, None, None]
for s in [scores_a, scores_b, scores_c]:
    avg = calculate_average(s)
    print(f"Scores: {s}, Average: {avg}, Grade: {letters_to_grades(avg)}")

import csv
import io
import json

csv_data = """name,score1,score2,score3
Branham Simiyu,85,90,78
Owen Chole,67,,87
Francis Odhiambo,77,78,56
Brian Obege,60,bad data,80
David Wafula,55,60,78"""

#functions
def parse_score(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None

def calculate_average(scores):
    valid = [s for s in scores if s is not None]
    if not valid:
        return None
    return round(sum(valid)/len(valid), 1)

def letter_grade(avg):
    if avg is None: return "N/A"
    if avg >= 90:   return "A"
    elif avg >= 80: return "B"
    elif avg >= 70: return "C"
    elif avg >= 60: return "D"
    else:           return "E"

#process CSV
f = io.StringIO(csv_data)
reader = csv.DictReader(f)
results = [] 

print("=" * 50)
print(f"{'NAME':<20} {'AVG':>5} {'GRADE':>5} NOTES")
print("=" * 50)

for row in reader:
    scores = [
        parse_score(row["score1"]),
        parse_score(row["score2"]),
        parse_score(row["score3"]),
    ]
    invalid_count = scores.count(None)
    avg = calculate_average(scores)
    grade = letter_grade(avg)
    notes = f"{invalid_count} Invalid score(s)" if invalid_count else "All scores valid"

    print(f"{row['name']:<20} {str(avg):>5} {grade:>5} {notes}")

    results.append({
        "name": row["name"],
        "scores": [row["score1"], row["score2"], row["score3"]],
        "average": avg,
        "grade": grade
    })

print("=" * 50)
#class summary
valid_avgs = [r["average"] for r in results if r["average"] is not None]
class_avg = round(sum(valid_avgs) / len(valid_avgs), 1)
print(f"\nClass average: {class_avg}")
print(f"Students: {len(results)}")

#Expert as JSON
print ("\nJSON export:")
print(json.dumps(results, indent=2))