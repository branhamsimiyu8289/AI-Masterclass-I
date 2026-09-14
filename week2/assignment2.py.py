# Create a list of 5 fruits
# Sort it, reverse it, then add one more item
fruits = ["mango", "banana", "apple", "orange", "grape"]
print("Before", fruits)
fruits.sort()
fruits.reverse()
print("Sorted", fruits)
fruits.append("avocado")
print("After", fruits)

# Create a dictionary for a student with name, age and grade
# Print each value using the key
student = {"name": "Branham", "age": 20, "grade": "A"}
for key, value in student.items():
    print(f"\n{key}: {value}")



students = [
    {"name": "David", "grade": "A"},
    {"name": "Joshua", "grade": "B"},
    {"name": "Allan", "grade": "B"},
]
for s in students:
    print(f"\n")
    print(f"{s['name']}: {s['grade']}")

# Build a simple phonebook
# Store 3 contacts as a dictionary of name: number
# Print a formatted contact list
phonebook = {
              "Branham": "0786753636", 
              "Protus": "0718863392", 
              "Rachel": "0725881665"
              }
print(f"\n==Contacts==")
for name, number in phonebook.items():
    print(f"{name}: {number}")
