# Week 02

Dictionaries, lists of dictionaries, list comprehensions, functions, and standard-library modules (`math`, `random`, `datetime`).

## Day 8 — `day8.py`
Storing and iterating over a daily habit dictionary.
```text
steps: 7200
water_glasses: 8
fasting_protocol: OMAD
cold_shower: True
sleep_hours: 7

Step goal missed.
Steps Today: 7200
Water Glasses Today: 8
```

## Day 9 — `day9.py`
Weekly step log as a list of dictionaries with total and integer average.
```text
Monday |  8200 steps, | OMAD
Tuesday |  5100 steps, | 2MAD
...
Total steps for the week: 40800
Average steps per day: 8160
```

## Day 10 — `day10.py`
Contact book list of dictionaries with append, enumerate, and city filtering.
```text
1. Branham Simiyu
   Phone : 0786753636
   Skill : programming
   City  : Nairobi
...
===== NAIROBI CONTACTS =====
  Branham Simiyu | programming
  Allan Masinde | zipline construction
  Brian Obege | debt collector

Total contacts: 6
```

## Day 11 — `day11.py`
List indexing, negative indexing, `len()`, `in` / `not in` checks, and step classification.
```text
8 glasses water
cold shower
workout
...
Days tracked: 7
Skills in list: 5
...
Welding is in the list.
Beekeeping not found. Add it to the list.
```

## Day 12 — `day12.py` (and duplicate `day12b.py`)
List comprehensions for filtering, transforming steps to km, and nested queries.
```text
[9200, 10500, 8800, 11000, 9600]
Steps: [9200, 7500, 10500, 8800, 6900, 11000, 9600]
km   : [11.96, 9.75, 13.65, 11.44, 8.97, 14.3, 12.48]
Fat loss clients: ['James', 'Patrick', 'Grace']
Active clients: ['James', 'Mwangi', 'Patrick']
Steps above 10,000: [10500, 11000, 11500, 12000, 10500, 11000, 10800]
High average performers: ['James', 'Mwangi']
```

## Day 13 — `day13.py`
Functions with default, positional, and keyword arguments, local vs. global scope, BMI calculator, and weekly reports.
```text
9200 steps - Goal of 8000 hit.
7500 steps - Goal of 8000 missed.
...
Weight: 68.56kg | Height: 1.78m
BMI: 21.6 | Category: Normal

====Branham's Weekly Report====
Days Tracked: 7
Days on Target: 6/7
Average Steps: 9429
```

## Day 14 — `day14.py`
Using `math`, `random`, and `datetime`, plus a simulated 7-day step generator.
```text
Square root of 144: 12.0
Floor of 7.9: 7
Ceiling of 7.1: 8
Direct distance: 5.0 km
...
  Mon: 9421 steps
  Tue: 7815 steps
  ...
Average steps : 8842
Days on goal  : 4/7
```
*(Simulated step counts and date lines vary on each run.)*

## Assignment 2 — `assignment2.py.py`
List sorting/reversing, student dictionaries, and a formatted phonebook.
```text
Before ['mango', 'banana', 'apple', 'orange', 'grape']
Sorted ['orange', 'mango', 'grape', 'banana', 'apple']
After ['orange', 'mango', 'grape', 'banana', 'apple', 'avocado']
...
==Contacts==
Branham: 0786753636
Protus: 0718863392
Rachel: 0725881665
```
