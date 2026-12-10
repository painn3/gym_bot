workouts = {
    "day1": ["3 sets of 10 push ups", "3 sets of 15 squats", "3 sets of 20 sit ups"],
    "day2": ["3 sets of 10 pull ups", "3 sets of 15 lunges", "3 sets of 20 crunches"],
    "day3": ["3 sets of 10 burpees", "3 sets of 15 jumping jacks", "3 sets of 20 mountain climbers"]
}

def show_day(day_name):
    if day_name in workouts:
        text = f"Workout for {day_name}:\n"
        for exercise in workouts[day_name]:
            text += f"- {exercise}\n"
        return text
    else:
        return f"No workout found for {day_name}."

print(show_day("day2"))