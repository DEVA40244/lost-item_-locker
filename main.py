from models import ItemReport
from services import LostItemLoggerSystem
from utils import print_menu

system = LostItemLoggerSystem()

while True:
    print_menu()

    try:
        choice = int(input("Enter choice: "))

        if choice in [1, 2]:
            item = input("Item: ")
            date = input("Date: ")
            time = input("Time: ")
            location = input("Location: ")
            name = input("Name: ")
            sid = input("Student ID: ")
            contact = input("Contact: ")

            status = "lost" if choice == 1 else "found"

            report = ItemReport(item, date, time, location,
                                name, sid, contact, status)

            system.log_item(report)

        elif choice == 3:
            key = input("Search keyword: ")
            results = system.search_items(key)
            for r in results:
                print(r)

        elif choice == 4:
            system.generate_report()

        elif choice == 5:
            system.pandas_analysis()

        elif choice == 6:
            system.plot_graph()

        elif choice == 7:
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print(" Enter a valid number!")
    except Exception as e:
        print("Error:", e)