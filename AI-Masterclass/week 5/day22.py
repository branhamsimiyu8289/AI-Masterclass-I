response = {
    "status": "success",
    "user": {
        "id": 42,
        "name": "Kevin Mwangi",
        "location": {
            "city": "Kisumu",
            "country": "Kenya"
        }
    },
    "today": {
        "steps": 10800,
        "cold_shower": True,
        "fasting": {
            "protocol": "OMAD",
            "window_hours": 23
        },
        "workout": {
            "completed": True,
            "bench_press_kg": 90,
            "duration_minutes": 55
        }
    }
}

# Navigate layer by layer
name = response["user"]["name"]
city = response["user"]["location"]["city"]
steps = response["today"]["steps"]
protocol = response["today"]["fasting"]["protocol"]
bench = response["today"]["workout"]["bench_press_kg"]

print(f"Name:     {name}")
print(f"City:     {city}")
print(f"Steps:    {steps}")
print(f"Protocol: {protocol}")
print(f"Bench:    {bench} kg")
print("\n")

users = [
    {"name": "James Omondi",  "workout": {"bench_press_kg": 80, "duration_minutes": 45}},
    {"name": "Sandra Weru",   "workout": None},   # did not train today
    {"name": "Grace Achieng", "workout": {"bench_press_kg": 60, "duration_minutes": 40}},
]

for user in users:
    name = user["name"]
    workout = user["workout"]
    if workout is None:
        print(f"{name}: rest day")
    else:
        bench = workout.get("bench_press_kg", "not recorded")
        mins = workout.get("duration_minutes", "?")
        print(f"{name}: bench={bench}kg, duration={mins}min")
print("\n")

# Raw API response: list of full user records
raw = [
    {"id": 1, "name": "James Omondi",  "email": "james@smp.ke", "steps": 9200,  "protocol": "OMAD", "sleep": 7.5, "active": True},
    {"id": 2, "name": "Sandra Weru",   "email": "sw@smp.ke",    "steps": 10500, "protocol": "2MAD", "sleep": 8.0, "active": True},
    {"id": 3, "name": "Patrick Njiru", "email": "pn@smp.ke",    "steps": 8100,  "protocol": "OMAD", "sleep": 6.5, "active": False},
    {"id": 4, "name": "Grace Achieng", "email": "ga@smp.ke",    "steps": 11000, "protocol": "OMAD", "sleep": 7.0, "active": True},
    {"id": 5, "name": "Brian Kamau",   "email": "bk@smp.ke",    "steps": 7400,  "protocol": "2MAD", "sleep": 9.0, "active": True},
]

# Extract only active users with name, steps, protocol
clean = [
    {
        "name": r["name"],
        "steps": r["steps"],
        "protocol": r["protocol"]
    }
    for r in raw if r["active"]
]

for record in clean:
    print(f"{record['name']:20} {record['steps']:6} steps  {record['protocol']}")
print("\n")

# What page 1 of a paginated API looks like
page_1 = {
    "page": 1,
    "total_pages": 3,
    "per_page": 3,
    "next_page": 2,
    "data": [
        {"name": "James Omondi",  "steps": 9200},
        {"name": "Sandra Weru",   "steps": 10500},
        {"name": "Patrick Njiru", "steps": 8100},
    ]
}

page_2 = {
    "page": 2,
    "total_pages": 3,
    "per_page": 3,
    "next_page": 3,
    "data": [
        {"name": "Grace Achieng", "steps": 11000},
        {"name": "Brian Kamau",   "steps": 7400},
        {"name": "Kevin Mwangi",  "steps": 10800},
    ]
}

# Combine pages manually
all_records = page_1["data"] + page_2["data"]
print(f"Total records collected: {len(all_records)}")
for r in all_records:
    print(f"  {r['name']:<20}: {r['steps']} steps")
print("\n")

api_response = {
    "week": "2026-08-10to 2026-08-16",
    "members": [
        {"name": "Branham Simiyu",  "daily_steps": [9200, 10100, 8800, 11000, 9400, 10200, 8600]},
        {"name": "Owen Lugalia",   "daily_steps": [10500, 9800, 10200, 11500, 9100, 10800, 10000]},
        {"name": "Francis Odhiambo", "daily_steps": [8100, 7900, 8500, 9200, 8800, 7600, 9000]},
        {"name": "Brian Obege", "daily_steps": [11000, 10800, 9900, 12000, 10500, 11200, 10300]},
    ]
}

print(f"Week: {api_response['week']}")
print("=" * 60)
print(f"{'Name':<20} {'Avg Steps':>10}  {'Days 10k+':>10} {'Best Day':>10}")
print("_" * 60)

for member in api_response["members"]:
    steps = member["daily_steps"]
    avg = round(sum(steps) / len(steps))
    days_hit = sum(1 for s in steps if s >= 10000)
    best_day = max(steps)
    print(f"{member['name']:<20} {avg:>10,}  {days_hit:>10}  {best_day:>10,}")
print("_" * 60)
print(f"Total members: {len(api_response['members'])}")
print("\n")

#building a formated summary of the weekly topics in biochemstry for Branham Simiyu and Francis Odhiambo
api_response = {
    "week": "2026-08-10to 2026-08-16",
    "topics": [
        {"name": "Branham Simiyu", "topics": ["Introduction to Biochemistry", "Carbohydrate Metabolism", "Lipid Metabolism"]},
        {"name": "Francis Odhiambo", "topics": ["Introduction to Biochemistry", "Carbohydrate Metabolism", "Lipid Metabolism", "Protein Structure and Function"]}
    ]
}
print(f"Week: {api_response['week']}")
print("_" * 125)
for member in api_response["topics"]:
    print(f"{member['name']:<20}: {', '.join(member['topics'])}")
print("_" * 125)
print(f"\n")
#total topics covered by each member
print("-" * 50)
for member in api_response["topics"]:
    total_topics = len(member["topics"])
    print(f"{member['name']:<20}: Total topics covered: {total_topics}")
print("-" * 50)
print(f"\n")

#combining nested data into one clean record for each member
raw_members = [
    {"profile": {"name": "Branham Simiyu", "age": 25, "city": "Nairobi"},
     "metrics": {"steps": 9200, "sleep_hours": 7.5, "bench_press_kg": 80},
     "discipline": {"workout_completed": True, "cold_shower": True}, "protocol": "OMAD"},
    {"profile": {"name": "Francis Odhiambo", "age": 28, "city": "Mombasa"},
     "metrics": {"steps": 8100, "sleep_hours": 6.5, "bench_press_kg": 70},
     "discipline": {"workout_completed": True, "cold_shower": True}, "protocol": "OMAD"},
    {"profile": {"name": "Brian Obege", "age": 30, "city": "Kisumu"},
     "metrics": {"steps": 11000, "sleep_hours": 8.0, "bench_press_kg": 90},
     "discipline": {"workout_completed": True, "cold_shower": True}, "protocol": "OMAD"},
    {"profile": {"name": "Owen Lugalia", "age": 27, "city": "Eldoret"},
     "metrics": {"steps": 10500, "sleep_hours": 7.0, "bench_press_kg": 85},
     "discipline": {"workout_completed": True, "cold_shower": True}, "protocol": "OMAD"},
]
#flatten each nested data into a single clean record and print the summary
# Flatten each nested record into one clean dict
flattened = []
for m in raw_members:
    record = {
        "name":       m["profile"]["name"],
        "city":       m["profile"]["city"],
        "steps":      m["metrics"]["steps"],
        "sleep":      m["metrics"]["sleep_hours"],
        "bench":      m["metrics"]["bench_press_kg"],
        "cold_shower": m["discipline"]["cold_shower"],
    }
    flattened.append(record)

for r in flattened:
    shower = "yes" if r["cold_shower"] else "no"
    print(f"{r['name']}, {r['city']}: {r['steps']} steps, shower={shower}")
print("\n")

# This is what the X API v2 returns when you fetch a post
# Structure: data (the post) + includes (the author details)
x_response = {
    "data": {
        "id": "2076589716036608320",
        "text": "Live by a code:\n\n* Loyalty.\n* Strength.\n* Honour.\n* Discipline.\n\nIf you stand for nothing, you fall for anything.",
        "created_at": "2026-07-14T05:30:00Z",
        "author_id": "748352990",
        "public_metrics": {
            "retweet_count": 2104,
            "reply_count":    487,
            "like_count":   11380,
            "quote_count":    319,
            "bookmark_count": 4251
        }
    },
    "includes": {
        "users": [
            {
                "id": "748352990",
                "name": "Amerix",
                "username": "amerix",
                "public_metrics": {
                    "followers_count": 2300000,
                    "following_count": 487
                }
            }
        ]
    }
}
#calculate the total engagement rate as percentage of total engagement (likes + retweets + replies + bookmarks) over total followers
engagement = x_response["data"]["public_metrics"]
total_engagement = sum(engagement.values())
followers = x_response["includes"]["users"][0]["public_metrics"]["followers_count"]
engagement_rate = (total_engagement / followers) * 100 if followers > 0 else 0

# Parse it exactly as you have been parsing all lesson
post    = x_response["data"]
author  = x_response["includes"]["users"][0]
metrics = post["public_metrics"]
print("-" * 50)
print("POST")
print(f"  Author:    @{author['username']} ({author['name']})")
print(f"  Text:      {post['text'][:60]}...")
print(f"  Posted:    {post['created_at']}")
print()
print("-" * 50)
print("ENGAGEMENT")
print(f"  Likes:     {metrics['like_count']:,}")
print(f"  Retweets:  {metrics['retweet_count']:,}")
print(f"  Replies:   {metrics['reply_count']:,}")
print(f"  Bookmarks: {metrics['bookmark_count']:,}")
print()
print("-" * 50)
print(f"AUTHOR: @{author['username']} has {author['public_metrics']['followers_count']:,} followers")
print(f"Read more at: https://x.com/{author['username']}")
print("-" * 50)
print(f"Engagement Rate: {engagement_rate:.2f}%")
print("\n")

