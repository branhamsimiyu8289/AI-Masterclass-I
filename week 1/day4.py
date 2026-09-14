steps = 7500
sleep_hours = 6
water_glass = 5
cold_shower = False
pages_read = 15

if steps >= 10000:
    print("Exellent!")
elif steps >= 7500:
    print("Good!")
else:
    print("Needs to work out.")

if sleep_hours >= 7:
    print("Good")
else:
    print("Low")
if cold_shower == False:
   print("Skipped.")
else:
    print("Completed")
if pages_read >= 10:
    print("Good")
else:
    print("Low")
    