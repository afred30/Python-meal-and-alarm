# Ask for the current time in 24-hour format
current_time = int(input("What time is it now? (0-23): "))

# Ask how many hours until the alarm goes off
hours_to_wait = int(input("How many hours until the alarm goes off? "))

# Calculate the time when the alarm will go off
alarm_time = (current_time + hours_to_wait) % 24

# Display the result
print(f"The alarm will go off at {alarm_time}:00.")