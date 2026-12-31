contacts = [
    {"name": "Branham Simiyu",  "phone": "0786753636", "skill": "programming",      "city": "Nairobi"},
    {"name": "Francis Odhiambo",   "phone": "0719263710", "skill": "reseaching",       "city": "Kisumu"},
    {"name": "Allan Masinde", "phone": "0796537159", "skill": "zipline construction", "city": "Nairobi"},
    {"name": "Owen Chole", "phone": "0795393089", "skill": "copywriting",  "city": "Kahawa Wendani"},
    {"name": "Brian Obege",   "phone": "0715191295", "skill": "debt collector",   "city": "Nairobi"},
]

# Add one more contact
contacts.append({
    "name": "David Wafula",
    "phone": "0111632968",
    "skill": "masonry",
    "city": "Kitale"
})

# Display all contacts=")
for i, contact in enumerate(contacts):
    print(f"\n{i+1}. {contact['name']}")
    print(f"   Phone : {contact['phone']}")
    print(f"   Skill : {contact['skill']}")
    print(f"   City  : {contact['city']}")

# Search by city
print("\n===== NAIROBI CONTACTS =====")
for contact in contacts:
    if contact["city"] == "Nairobi":
        print(f"  {contact['name']} | {contact['skill']}")

# Summary
print(f"\nTotal contacts: {len(contacts)}")