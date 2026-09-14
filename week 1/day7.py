steps = [8200, 5100, 11300, 6800, 9400]
steps.append(4200)
steps.remove(5100)
steps.sort(reverse=True)

print("Final steps list:", steps)

#counting the number of days with steps above 8000
high_days = 0
for step in steps:
    if step >= 8000:
        high_days += 1

print("Number of days with steps above 8000:", high_days)