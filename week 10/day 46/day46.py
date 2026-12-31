projects = [
    {
        "title":   "SMP Performance Coach",
        "problem": "Manually tracking fitness data and writing coaching notes took 30+ minutes per day.",
        "solution":"Automated pipeline that trains a classifier on 28 days of data, predicts daily goal achievement, and generates a coaching message.",
        "tools":   ["Python", "scikit-learn", "pandas", "FastAPI"],
        "result":  "Prediction + coaching in under 2 seconds. Exports weekly JSON report.",
        "github":  "github.com/branhamsimiyu8289/smp-tracker",
        "type":    "ML + API"
    },
    {
        "title":   "Multi-Endpoint API Dashboard",
        "problem": "Three separate data sources with no unified view. Reporting was manual and inconsistent.",
        "solution":"Dashboard that fetches from three endpoints, processes each independently, and outputs a combined summary with protocol comparison.",
        "tools":   ["Python", "requests", "pandas"],
        "result":  "Single command produces a full multi-source report. Reduced prep time by 90%.",
        "github":  "github.com/branhamsimiyu8289/api-dashboard",
        "type":    "Data Pipeline"
    },
    {
        "title":   "Amerix Health Advisor",
        "problem": "People were tracking fasting, hydration, sleep, steps, and health metrics in scattered notes, making it hard to assess metabolic progress consistently.",
        "solution":"A browser-based health app with login flow, baseline health tracking, habit logging, fasting timer, and tailored advice generated from user inputs.",
        "tools":   ["HTML", "CSS", "JavaScript", "DOM API", "Local Storage"],
        "result":  "Interactive health dashboard that helps users monitor BMI, fasting goals, hydration, movement, sleep, and summary insights in one place.",
        "github":  "github.com/branhamsimiyu8289/amerix-health-app",
        "type":    "Health Tech Web App"
    },
    {
        "title":   "Student Tracker",
        "problem": "Teachers needed a reliable way to read CSV test scores, handle invalid values, and summarize student performance without manual spreadsheet cleanup.",
        "solution":"Created a Python script that parses CSV scores, ignores invalid entries, calculates averages, assigns letter grades, and exports a clean JSON-style summary for the class.",
        "tools":   ["Python", "CSV", "JSON", "Data Cleaning"],
        "result":  "Generated a class report with averages, grades, invalid-score warnings, and an exportable summary for each student.",
        "github":  "github.com/branhamsimiyu8289/student-tracker",
        "type":    "Data Processing"
    },
]

SEPARATOR = "=" * 64

print(SEPARATOR)
print("  DEVELOPER PORTFOLIO SUMMARY")
print(SEPARATOR)

for i, p in enumerate(projects, 1):
    print(f"\nProject {i}: {p['title']}  [{p['type']}]")
    print(f"  Problem:  {p['problem']}")
    print(f"  Solution: {p['solution']}")
    print(f"  Tools:    {', '.join(p['tools'])}")
    print(f"  Result:   {p['result']}")
    print(f"  Code:     {p['github']}")

print()
print(SEPARATOR)
print(f"  Total projects: {len(projects)}")
all_tools = set(t for p in projects for t in p["tools"])
print(f"  Tech stack:     {', '.join(sorted(all_tools))}")
print(SEPARATOR)
