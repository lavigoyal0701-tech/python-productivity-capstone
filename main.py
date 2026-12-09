from task_manager import (
    add_task, update_task, delete_task, display_tasks,
    search_tasks, VALID_CATEGORIES, VALID_PRIORITIES
)
from analytics import generate_productivity_report


def print_menu():
    print("\n" + "*" * 50)
    print("   INTEGRATED TASK & PRODUCTIVITY TRACKER")
    print("*" * 50)
    print("1. Add New Task")
    print("2. Display All Tasks")
    print("3. Update Task (Status / Priority)")
    print("4. Search Tasks")
    print("5. Delete Task")
    print("6. Run Productivity Analysis & Generate Charts")
    print("7. Exit")
    print("*" * 50)


def main():
    while True:
        print_menu()
        choice = input("Enter your choice (1-7): ").strip()

        try:
            if choice == "1":
                title = input("Enter Task Title: ")
                category = input(f"Enter Category {VALID_CATEGORIES}: ").strip().title()
                priority = input(f"Enter Priority {VALID_PRIORITIES}: ").strip().title()
                mins_input = input("Enter Estimated Time (in minutes): ").strip()
                if not mins_input.isdigit():
                    raise ValueError("Estimated minutes must be a valid positive integer.")
                add_task(title, category, priority, int(mins_input))

            elif choice == "2":
                display_tasks()

            elif choice == "3":
                display_tasks()
                task_id = input("\nEnter Task ID to update: ").strip()
                print("Leave blank if you do not want to change a field.")
                status = input("New Status (Completed / Pending): ").strip().title()
                priority = input(f"New Priority {VALID_PRIORITIES}: ").strip().title()
                update_task(
                    task_id,
                    new_status=status if status else None,
                    new_priority=priority if priority else None
                )

            elif choice == "4":
                keyword = input("Enter search keyword (Title/Category/Status): ")
                search_tasks(keyword)

            elif choice == "5":
                display_tasks()
                task_id = input("\nEnter Task ID to delete: ").strip()
                delete_task(task_id)

            elif choice == "6":
                generate_productivity_report()

            elif choice == "7":
                print("\nThank you for using the Productivity Management System. Goodbye!")
                break

            else:
                print("\n[ERROR] Invalid menu selection. Please enter a number between 1 and 7.")

        except ValueError as ve:
            print(f"\n[INPUT ERROR] {ve}")
        except LookupError as le:
            print(f"\n[NOT FOUND] {le}")
        except PermissionError:
            print("\n[FILE ERROR] Please close 'tasks.csv' if it is open in Excel and try again.")
        except Exception as e:
            print(f"\n[UNEXPECTED ERROR] {e}")


if __name__ == "__main__":
    main()