#write a function that introduces me and my goals for this project. 
def introduce_me():
    name = "BRANHAM SIMIYU"
    age = 20
    goals = "My goal for this project is to track my daily steps and fasting protocols, calculate my BMI, and analyze my weekly performance to improve my health and fitness."
    introduction = f"Hello, my name is {name}. I am {age} years old. {goals}"
    return introduction

print(introduce_me())
print("\n")
#a function with a parameter that calculates the BMI and returns the BMI value and category
def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    if bmi < 18.5:
        category = "Underweight"
    elif 18.5 <= bmi < 24.9:
        category = "Normal weight"
    elif 25 <= bmi < 29.9:
        category = "Overweight"
    else:
        category = "Obesity"
    return bmi, category

Branham = [
    {"weight": 70, "height": 1.75}
]
Owen = [
    {"weight": 58, "height": 1.66}
]
Francis = [
    {"weight": 80, "height": 1.80}
]

#calculate the BMI for each individual and print the results
for person in [Branham, Owen, Francis]:
    for data in person:
        bmi, category = calculate_bmi(data["weight"], data["height"])
#print each person and his results below their name
for p in enumerate([Branham, Owen, Francis]):
    for data in p[1]:
        bmi, category = calculate_bmi(data["weight"], data["height"])
        print(f"{['Branham', 'Owen', 'Francis'][p[0]]}: BMI = {bmi:.2f} | Category is {category}")
print("\n")

#use a list comprehension to get all even numbers between 1 and 20
even_numbers = [num for num in range(1, 21) if num % 2 == 0]
print("Even numbers between 1 and 20:", even_numbers)

#get the squares of those even numbers using a list comprehension
squares_of_even_numbers = [num ** 2 for num in even_numbers]
print("Squares of even numbers:", squares_of_even_numbers)
print("\n")
print("\n")

#write a function that takes a list of grades of my 7 biochemistry units and returns the average, lowest and the highest grade.
def analyze_grades(grades):
    average_grade = sum(grades) / len(grades)
    lowest_grade = min(grades)
    highest_grade = max(grades)
    pass_fail = "Pass" if average_grade >= 50 else "Fail"
    return average_grade, lowest_grade, highest_grade, pass_fail

grades = [85, 60, 40, 90, 75, 80, 95]
average, lowest, highest, pass_fail = analyze_grades(grades)
print("===REPORT CARD===")
print(f"\n")
print(f"Student Name : Branham Simiyu")
print(f"Grades       : {grades}")
print(f"Average Grade: {average:.2f}")
print(f"Lowest Grade : {lowest}")
print(f"Highest Grade: {highest}")
print(f"Pass/Fail    : {pass_fail}")
print(f"\n")

def greet (name):
    return f"Hello, {name}"

print(greet("Amerix"))
print(greet("SMP Meamber"))
print(greet("Guest"))