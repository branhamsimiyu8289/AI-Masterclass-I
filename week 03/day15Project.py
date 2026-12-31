#a BMI calculator that takes in a user's weight and height and calculates their BMI
def calculate_bmi(weight, height):
    # BMI formula: weight (kg) / (height (m))^2
    bmi = weight / (height ** 2)
    return round(bmi, 2)

def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obesity"

#test the BMI calculator
weight = 84
height = 1.75
bmi = calculate_bmi(weight, height)
category = get_bmi_category(bmi)
print(f"Weight: {weight} kg")
print(f"Height: {height} m")
print(f"BMI   : {bmi}")
print(f"Status: {category}")
print(f"\n")

#a step goal checker that takes in a user's daily steps and checks if they met their goal and returns a summary of the week.
def weekly_step_summary(daily_steps, goal = 8000):
    goal_days = [steps for steps in daily_steps if steps >= goal]
    below_goal_days = [steps for steps in daily_steps if steps < goal]
    best_day = max(daily_steps)
    worst_day = min(daily_steps)
    average_steps = sum(daily_steps) / len(daily_steps)
    
    summary = {
        "total_steps": sum(daily_steps),
        "goal_days": len(goal_days),
        "below_goal_days": len(below_goal_days),
        "goal_met": len(goal_days) >= 4,  # Assuming goal is met if 4 or more days meet the goal
        "best_day": best_day,
        "worst_day": worst_day,
        "average_steps": average_steps
    }
    
    return summary
weekly_steps = [9200, 7500, 10500, 8800, 6900, 11000, 9600]
weekly_summary = weekly_step_summary(weekly_steps)
print("Weekly Step Summary:")
print(f"Total Steps     : {weekly_summary['total_steps']}")
print(f"Days Met Goal   : {weekly_summary['goal_days']}")
print(f"Days Below Goal : {weekly_summary['below_goal_days']}")
print(f"Best Day        : {weekly_summary['best_day']}")
print(f"Worst Day       : {weekly_summary['worst_day']}")
print(f"Average Steps   : {weekly_summary['average_steps']}")
print(f"\n")

#est calories burned based on daily steps
import math

def estimate_calories_burned(steps, calories_per_step = 0.04):
    calories = steps * calories_per_step
    return math.floor(calories)

weekly_steps = [9200, 7500, 10500, 8800, 6900, 11000, 9600]
calories_burned = [estimate_calories_burned(steps) for steps in weekly_steps]
print("Estimated Calories Burned Each Day:")
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for day, calories in zip(days, calories_burned):
    print(f"{day}: {calories} kcal")
print(f"\n")

#a list of daily fasting protocols and returns a count of how many days used each protocol
def fasting_protocol_summary(daily_protocols):
    protocol_count = {}
    for protocol in daily_protocols:
        if protocol in protocol_count:
            protocol_count[protocol] += 1
        else:
            protocol_count[protocol] = 1
    return protocol_count

daily_protocols = ["OMAD", "2MAD", "AUTOPHAGY MARATHON", "OMAD", "2MAD", "OMAD", "AUTOPHAGY MARATHON"]
protocol_summary = fasting_protocol_summary(daily_protocols)
print("Fasting Protocol Summary:")
for protocol, count in protocol_summary.items():
    print(f"{protocol}: {count} day(s)")
print(f"\n")

#this combines all the above functions into a full week summary report
import math
from datetime import date

#DATA
client_name = "BRANHAM SIMIYU"
age = 20
weight_kg = 69
height_m = 1.78
daily_steps = [9200, 7500, 10500, 8800, 6900, 11000, 9600]
daily_protocols = ["OMAD", "2MAD", "AUTOPHAGY MARATHON", "OMAD", "2MAD", "OMAD", "AUTOPHAGY MARATHON"]
steps_goal = 8000

#FUNCTIONS
def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return round(bmi, 2)

def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obesity"

def weekly_step_summary(daily_steps, goal = 8000):
    goal_days = [steps for steps in daily_steps if steps >= goal]
    below_goal_days = [steps for steps in daily_steps if steps < goal]
    best_day = max(daily_steps)
    worst_day = min(daily_steps)
    average_steps = sum(daily_steps) / len(daily_steps)
    
    summary = {
        "total_steps": sum(daily_steps),
        "goal_days": len(goal_days),
        "below_goal_days": len(below_goal_days),
        "goal_met": len(goal_days) >= 4,  # Assuming goal is met if 4 or more days meet the goal
        "best_day": best_day,
        "worst_day": worst_day,
        "average_steps": average_steps
    }
    
    return summary
def estimate_calories_burned(steps, calories_per_step = 0.04):
    calories = steps * calories_per_step
    return math.floor(calories)

def fasting_protocol_summary(daily_protocols):
    protocol_count = {}
    for protocol in daily_protocols:
        if protocol in protocol_count:
            protocol_count[protocol] += 1
        else:
            protocol_count[protocol] = 1
    return protocol_count

#REPORT
today = date.today()
bmi = calculate_bmi(weight_kg, height_m)
bmi_category = get_bmi_category(bmi)
weekly_summary = weekly_step_summary(daily_steps, steps_goal)
calories_burned = [estimate_calories_burned(steps) for steps in daily_steps]
protocol_summary = fasting_protocol_summary(daily_protocols)

print("="*50)
print(f"{client_name} | (Age: {age})")
print(f"\n")
print(f"Date: {today}")
print("="*50)
print(f"\nBODY")
print(f"Weight: {weight_kg} kg")
print(f"Height: {height_m} m")
print(f"BMI   : {bmi} ({bmi_category})")
print(f"\nSTEPS")
print(f"Total Steps     : {weekly_summary['total_steps']}")
print(f"Days Met Goal   : {weekly_summary['goal_days']}")
print(f"Days Below Goal : {weekly_summary['below_goal_days']}")
print(f"Best Day        : {weekly_summary['best_day']}")
print(f"Worst Day       : {weekly_summary['worst_day']}")
print(f"Average Steps   : {weekly_summary['average_steps']:.2f}")
print(f"\nCALORIES BURNED")
for day, calories in zip(days, calories_burned):
    print(f"{day}: {calories} kcal")
print(f"\nFASTING PROTOCOLS")
for protocol, count in protocol_summary.items():
    print(f"{protocol}: {count} day(s)")
print(f"\n")
print("="*50)