#Filtering using multiple conditions in pandas(boolean indexing)
import pandas as pd

df = pd.DataFrame({
    "day":      ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "steps":    [9200, 10500, 8800, 11000, 7600, 9400, 10200],
    "sleep_hr": [7.5, 8.0, 6.5, 7.0, 9.0, 7.5, 8.0],
    "protocol": ["OMAD", "2MAD", "OMAD", "OMAD", "2MAD", "OMAD", "OMAD"],
    "cold_shower": [True, True, False, True, True, True, True],
})

# OMAD days with 10k+ steps
omad_goal = df[(df["protocol"] == "OMAD") & (df["steps"] >= 10000)]
print("OMAD days with 10k+ steps:")
print(omad_goal[["day", "steps", "protocol"]].to_string())

print()
# Days with either goal steps OR 8+ hours sleep
either = df[(df["steps"] >= 10000) | (df["sleep_hr"] >= 8.0)]
print("Days with 10k+ steps OR 8+ hrs sleep:")
print(either[["day", "steps", "sleep_hr"]].to_string())
print()
print()

#filtering using .isin() to get members from Nairobi or Mombasa
import pandas as pd

df = pd.DataFrame({
    "name":     ["James Omondi", "Sandra Weru", "Patrick Njiru", "Grace Achieng", "Brian Kamau", "Kevin Mwangi"],
    "city":     ["Nairobi", "Mombasa", "Nairobi", "Kisumu", "Nairobi", "Mombasa"],
    "steps":    [9200, 10500, 8100, 11000, 7400, 10800],
    "protocol": ["OMAD", "2MAD", "OMAD", "OMAD", "2MAD", "OMAD"],
})

# Members from Nairobi or Mombasa
nbi_msa = df[df["city"].isin(["Nairobi", "Mombasa"])]
print("Nairobi and Mombasa members:")
print(nbi_msa[["name", "city", "steps"]].to_string())
print()
print()

#adding new column to the dataframe based on a condition
import pandas as pd

df = pd.DataFrame({
    "day":          ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "steps":        [9200, 10500, 8800, 11000, 7600, 9400, 10200],
    "sleep_hr":     [7.5, 8.0, 6.5, 7.0, 9.0, 7.5, 8.0],
    "water_glasses":[7, 8, 6, 9, 8, 7, 8],
    "protocol":     ["OMAD", "2MAD", "OMAD", "OMAD", "2MAD", "OMAD", "OMAD"],
})

# Boolean column: did we hit the step goal?
df["hit_goal"] = df["steps"] >= 10000

# Numeric column: steps deficit or surplus vs 10k goal
df["steps_vs_goal"] = df["steps"] - 10000

# Category column: water rating
df["hydration"] = df["water_glasses"].apply(lambda x: "Good" if x >= 8 else "Low")

print(df[["day", "steps", "hit_goal", "steps_vs_goal", "hydration"]].to_string())
print()
print()


#renaming and dropping columns in pandas
import pandas as pd

df = pd.DataFrame({
    "day":      ["Mon", "Tue", "Wed", "Thu", "Fri"],
    "steps":    [9200, 10500, 8800, 11000, 7600],
    "sleep_hr": [7.5, 8.0, 6.5, 7.0, 9.0],
    "protocol": ["OMAD", "2MAD", "OMAD", "OMAD", "2MAD"],
    "notes":    ["ok", "great", "tired", "best", "rest"],
})

# Rename column
df = df.rename(columns={"sleep_hr": "sleep_hours"})
print("After rename:")
print(list(df.columns))

# Drop a column
df = df.drop(columns=["notes"])
print("After drop:")
print(df.to_string())
print()
print()

#sorting and arranging data in pandas
import pandas as pd

df = pd.DataFrame({
    "day":      ["Mon", "Tue", "Wed", "Thu", "Fri"],
    "steps":    [9200, 10500, 8800, 11000, 7600],
    "sleep_hr": [7.5, 8.0, 6.5, 7.0, 9.0],
    "protocol": ["OMAD", "2MAD", "OMAD", "OMAD", "2MAD"],
    "notes":    ["ok", "great", "tired", "best", "rest"],
})

# Rename column
df = df.rename(columns={"sleep_hr": "sleep_hours"})
print("After rename:")
print(list(df.columns))

# Drop a column
df = df.drop(columns=["notes"])
print("After drop:")
print(df.to_string())
print()
#add a "wake_up_score" column using sleep_hours and steps/1000
df["wake_up_score"] = df["sleep_hours"] * (df["steps"] / 1000)
print("After adding wake_up_score:")
print(df[["day", "sleep_hours", "steps", "wake_up_score"]].to_string(index=False))
print()
#sort by sleep hours descending who gets most sleep
sorted_df = df.sort_values(by="sleep_hours", ascending=False)
print("Sorted by sleep hours (descending):")
print(sorted_df[["day", "sleep_hours"]].to_string(index=False))

