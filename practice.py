workouts = {
    "day1": ["3 sets of 10 push ups", "3 sets of 15 squats", "3 sets of 20 sit ups"],
    "day2": ["3 sets of 10 pull ups", "3 sets of 15 lunges", "3 sets of 20 crunches"],
    "day3": ["3 sets of 10 burpees", "3 sets of 15 jumping jacks", "3 sets of 20 mountain climbers"]
}

def show_day(day_name):
    if day_name in workouts:
        print(f"Workout for {day_name}:")
        for exercise in workouts[day_name]:
            print(f"- {exercise}")
        print()
    else:
        print(f"No workout found for {day_name}.")

show_day("day7")