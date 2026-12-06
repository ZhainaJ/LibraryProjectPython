# main.py
from library import LibraryManager
from media import Book, Magazine


def validate_integer_input(prompt):
    """Custom Function 5: Error Handling via robust text input validation."""
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Error: Negative values are not allowed.")
                continue
            return value
        except ValueError:
            print("Invalid format. Please enter a valid whole number.")


def validate_text_input(prompt):
    """Asks again until the user types something other than spaces."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: This field cannot be empty.")


def ask_new_id(manager, prompt):
    """Asks for an ID until it is not already used in the catalogue."""
    while True:
        item_id = validate_integer_input(prompt)
        if manager.find_by_id(item_id) is None:
            return item_id
        print(f"Error: ID {item_id} is already used. Please choose another one.")


def main():
    manager = LibraryManager()

    while True:
        print("\n===========================================")
        print("    LIBRARY MANAGEMENT BACKEND SYSTEM      ")
        print("===========================================")
        print("1. Add a New Book")
        print("2. Add a New Magazine")
        print("3. View Catalog (Sorted by ID)")
        print("4. Search Items by Title")
        print("5. Delete an Item")
        print("6. Show Collection Statistics")
        print("7. Exit Application")
        print("===========================================")

        choice = input("Select an option (1-7): ").strip()

        if choice == "1":
            item_id = ask_new_id(manager, "Enter unique Book ID: ")
            title = validate_text_input("Enter Book Title: ")
            author = validate_text_input("Enter Book Author: ")
            pages = validate_integer_input("Enter Number of Pages: ")

            manager.add_item(Book(item_id, title, author, pages))
            print(f"Success: Book '{title}' added!")

        elif choice == "2":
            item_id = ask_new_id(manager, "Enter unique Magazine ID: ")
            title = validate_text_input("Enter Magazine Title: ")
            author = validate_text_input("Enter Magazine Publisher: ")
            issue = validate_integer_input("Enter Issue Number: ")

            manager.add_item(Magazine(item_id, title, author, issue))
            print(f"Success: Magazine '{title}' added!")

        elif choice == "3":
            inventory = manager.get_sorted_inventory()
            if not inventory:
                print("The library catalog is currently empty.")
            else:
                print("\n--- Current Inventory Catalog ---")
                for item in inventory:
                    print(item.get_details())  # Polymorphism dynamically processes types

        elif choice == "4":
            search_title = validate_text_input("Enter keyphrase to look up: ")
            results = manager.search_by_title(search_title)
            if not results:
                print("No matches discovered for that keyword.")
            else:
                print(f"\n--- Search Matches Found ({len(results)}) ---")
                for item in results:
                    print(item.get_details())

        elif choice == "5":
            item_id = validate_integer_input("Enter Item ID to remove: ")
            if manager.remove_item(item_id):
                print(f"Success: Item ID {item_id} has been removed.")
            else:
                print(f"Error: Item ID {item_id} does not exist.")

        elif choice == "6":
            stats = manager.stats
            print("\n--- System Metrics Summary ---")
            print(f"Total Registered Books: {stats['total_books']}")
            print(f"Total Registered Magazines: {stats['total_magazines']}")
            # Arithmetic Operation
            grand_total = stats["total_books"] + stats["total_magazines"]
            print(f"Grand Total Inventory Items: {grand_total}")

        elif choice == "7":
            print("Shutting down core engine. Goodbye!")
            break
        else:
            print("Invalid command! Choose an index selection from 1 to 7.")


if __name__ == "__main__":
    main()
