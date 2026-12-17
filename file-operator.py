
import os
from datetime import datetime

class JournalManager:

    def __init__(self):
        self.filename = "journal.txt"

    def add_entry(self):
        try:
            entry = input("Enter your journal entry:\n")

            if entry.strip() == "":
                print("Journal entry cannot be empty.")
                return

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            try:
                with open(self.filename, "x") as file:
                    pass
            except FileExistsError:
                pass

            with open(self.filename, "a") as file:
                file.write(f"[{timestamp}]\n{entry}\n---\n")

            print("Entry added successfully!")

        except PermissionError:
            print("Error: Permission denied.")
        except OSError as e:
            print("Error:", e)

    def view_entries(self):
        try:
            with open(self.filename, "r") as file:
                data = file.read()

                if data.strip() == "":
                    print("No journal entries found.")
                else:
                    print("\nYour Journal Entries:")
                    print("------------------------------")
                    print(data)

        except FileNotFoundError:
            print("Error: The journal file does not exist. Please add a new entry first.")
        except PermissionError:
            print("Error: Permission denied.")

    def search_entry(self):
        try:
            keyword = input("Enter a keyword or date to search: ").lower()

            with open(self.filename, "r") as file:
                data = file.read()

            entries = data.split("---")
            found = False

            print("\nMatching Entries:")

            for entry in entries:
                if keyword in entry.lower():
                    if entry.strip():
                        print(entry.strip())
                        print("------------------------------")
                        found = True

            if not found:
                print("No entries were found for the keyword:", keyword)

        except FileNotFoundError:
            print("Error: The journal file does not exist. Please add a new entry first.")
        except PermissionError:
            print("Error: Permission denied.")

    def delete_entries(self):
        try:
            if not os.path.exists(self.filename):
                print("No journal entries to delete.")
                return

            confirm = input("Are you sure you want to delete all entries? (yes/no): ").lower()

            if confirm == "yes":
                with open(self.filename, "w") as file:
                    file.write("")

                os.remove(self.filename)
                print("All journal entries have been deleted.")

            else:
                print("Deletion cancelled.")

        except FileNotFoundError:
            print("No journal entries to delete.")
        except PermissionError:
            print("Error: Permission denied.")
        except OSError as e:
            print("Error:", e)


journal = JournalManager()

print("Welcome to Personal Journal Manager!")

while True:
    print("\nPlease select an option:")
    print("1. Add a New Entry")
    print("2. View All Entries")
    print("3. Search for an Entry")
    print("4. Delete All Entries")
    print("5. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            journal.add_entry()

        elif choice == 2:
            journal.view_entries()

        elif choice == 3:
            journal.search_entry()

        elif choice == 4:
            journal.delete_entries()

        elif choice == 5:
            print("Thank you for using Personal Journal Manager. Goodbye!")
            break

        else:
            print("Invalid option. Please select a valid option from the menu.")

    except ValueError:
        print("Invalid input. Please enter a number.")
