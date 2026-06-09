import calendar

year = int(input("Enter Year: "))
month = int(input("Enter Month (1-12): "))

print("\n")
print(calendar.month(year, month))

reminder = input("Enter Reminder: ")

with open("reminders.txt", "a") as file:
    file.write(reminder + "\n")

print("Reminder Saved Successfully!")