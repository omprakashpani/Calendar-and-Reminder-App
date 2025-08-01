import calendar

reminder = {}

def cal():
    year = int(input("Enter year: "))
    month = int(input("Enter month (1-12): "))
    print("\n" + calendar.month(year, month))

def rem():
    dt = input("Enter date (yyyy-mm-dd): ")
    note = input("Enter note: ")
    if dt in reminder:
        reminder[dt].append(note)
    else:
        reminder[dt] = [note]
    print(" Reminder added.")

def vrem():
    dt = input("Enter date (yyyy-mm-dd): ")
    if dt in reminder:
        print(f" Reminders for {dt}:")
        for r in reminder[dt]:
            print("-", r)
    else:
        print(" There is no reminder.")

def remove():
    dt = input("Enter date (yyyy-mm-dd): ")
    if dt in reminder:
        print(f" Current notes for {dt}:")
        for r in reminder[dt]:
            print("-", r)

        choice = input("Do you want to (1) Add new note or (2) Delete this date? ")
        if choice == "1":
            new_note = input("Enter new note: ")
            reminder[dt].append(new_note)
            print("Note added.")
        elif choice == "2":
            del reminder[dt]
            print("All notes for that date deleted.")
        else:
            print("Invalid choice.")
    else:
        print("No reminder found for that date.")

def showall():
    if not reminder:
        print("No reminders added yet.")
    else:
        print("All Reminders:")
        for dt, notes in reminder.items():
            print(f"{dt}:")
            for r in notes:
                print(f"  - {r}")

def main():
    while True:
        print("\n Calendar and Reminder App")
        print("1. Show Calendar")
        print("2. Add Reminder")
        print("3. View Reminders")
        print("4. Remove or Edit Reminders")
        print("5. Show All Reminders")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            cal()
        elif choice == "2":
            rem()
        elif choice == "3":
            vrem()
        elif choice == "4":
            remove()
        elif choice == "5":
            showall()
        elif choice == "6":
            print("Exit")
            break
        else:
            print("Invalid choice. Try again.")

main()

