def timers_text(timers):
    if not timers:
        return "No timers yet."
    text = "Timers:\n"
    for number, timer in enumerate(timers, start=1):
        text += f"{number} - {timer}\n"
    return text

print(timers_text([]))
print(timers_text([10, 20, 30]))