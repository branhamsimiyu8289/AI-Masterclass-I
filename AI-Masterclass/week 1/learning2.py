#a list of dictionaries
weekly_logs = [
    {"day": "Monday", "steps": 8200, "fasting_protocol": "OMAD"},
    {"day": "Tuesday", "steps": 5100, "fasting_protocol": "OMAD"},
    {"day": "Wednesday", "steps": 11300, "fasting_protocol": "OMAD"},
    {"day": "Thursday", "steps": 6800, "fasting_protocol": "OMAD"},
    {"day": "Friday", "steps": 9400, "fasting_protocol": "OMAD"}
]
print("Weekly Logs:", weekly_logs)
print("Steps on Tuesday:", weekly_logs[1]["steps"])
print("Tuesday Log:", weekly_logs[1])

for log in weekly_logs:
    status = "Target hit." if log["steps"] >= 8000 else "Step goal missed."
    print(f"{log['day']}: {status} Steps: {log['steps']}")

contact = [
    {"name": "Branham Simiyu", "phone": "0786 753 636", "skill": "Carpenter", "location": "Nairobi"},
    {"name": "Alice Johnson", "phone": "0712 345 678", "skill": "JavaScript", "location": "Mombasa"},
    {"name": "David Kimani", "phone": "0722 987 654", "skill": "Welder", "location": "Kisumu"},
    {"name": "Sarah Otieno", "phone": "0733 123 456", "skill": "C++", "location": "Nakuru"},
    {"name": "Michael Mwangi", "phone": "0700 456 789", "skill": "Plumber", "location": "Eldoret"}
]

print("Contact List:", contact)
print("Phone number of Alice Johnson:", contact[1]["phone"])
print("Contacts recorded:", len(contact))

print("==== CONTACT BOOK ====")
for i, contact in enumerate(contact):
    print (f"\n{i+1}.{contact['name']}")
    print (f" Phone: {contact['phone']}")
    print (f" Skill: {contact['skill']}")
    print (f" City : {contact['location']}")

contact = [
    {"name": "Branham Simiyu", "phone": "0786 753 636", "skill": "Carpenter", "location": "Nairobi"},
    {"name": "Alice Johnson", "phone": "0712 345 678", "skill": "JavaScript", "location": "Mombasa"},
    {"name": "David Kimani", "phone": "0722 987 654", "skill": "Welder", "location": "Kisumu"},
    {"name": "Sarah Otieno", "phone": "0733 123 456", "skill": "C++", "location": "Nakuru"},
    {"name": "Michael Mwangi", "phone": "0700 456 789", "skill": "Plumber", "location": "Eldoret"}
]
search_skill = "Carpenter"
found = True
print(f"\nSkill: {search_skill}")

for person in contact:
    if person["skill"] == search_skill:
        print("Contact found:")
        print(f"Name : {person['name']}")
        print(f"Phone : {person['phone']}")
        print(f"Skill : {person['contact']}")
        print(f"City: {person['city']}")
        found = True
        break
if not found:
    print("Contact not found")