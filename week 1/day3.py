number_of_exercise = 6
sets_per_exercise = 4
reps_per_set = 10
average_weight_per_rep = 60
session_duration_in_minutes = 45

#total sets
total_sets = sets_per_exercise * number_of_exercise
print(f"Total sets: {total_sets}")

#total reps
total_reps = reps_per_set * number_of_exercise * sets_per_exercise
print(f"Total reps: {total_reps}")

#total volume
total_volume = total_reps * average_weight_per_rep
print(f"Total volume: {total_volume}")

#reps per minute
reps_per_minute = total_reps // session_duration_in_minutes  
print(f"Reps per minute: {reps_per_minute}")


print("Exceeded 10,000 kg target:", total_volume > 10,000)

