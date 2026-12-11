import running



# menus.py
def run_menu(title, actions):
    """Show a menu from a dict and run the chosen action."""
    while True:
        print(f"\n--- {title} ---")
        for key, (label, _) in actions.items():
            print(f"{key} - {label}")
        print("0 - Back")

        choice = input("Choose: ").strip()

        if choice == "0":
            break
        elif choice in actions:
            actions[choice][1]()
        else:
            print("Invalid choice, try again.")


def running_menu():
    run_menu("Running", {
        "1": ("Add new entry", running.add_run),
        "2": ("Edit entry", running.edit_run),
        "3": ("Delete entry", running.delete_run),
    })


def sneakers_menu():
    print("comming soon")

def investing_menu():
    print("Comming soon")

def main_menu():
    run_menu("Tables", {
        "1": ("Running", running_menu),
        "2": ("Sneakers", sneakers_menu),
        "3": ("Investing", investing_menu),
    })








# def running_menu():
#     actions = {
#         "1": ("Add New Run", add_run),
#         "2": ("Edit Run", edit_run),
#         "3": ("Delete Run", delete_run)
#     }

#     while True:
#         print("\n---Running---")
#         for key, (label, _) in actions.items():
#             print(f"{key} - {label}")
#         print("0 - Back")

#         choice = input("Choose: ").strip()
#         if choice == "0":
#             break
#         elif choice in actions:
#             actions[choice][1]()
#         else:
#             print("Invalid choice, try again.")




# def main_menu():
#     tables = {
#         "1": ("Running", running_menu),
#         "2": ("Sneakers", sneaker_menu),
#         "3": ("Investing", investing_menu)
#     }

#     while True:
#         print("\n===== Tables ====")
#         for key, (label, _) in tables.items():
#             print(f"{key} - {label}")
#         print("0 - Exit")

#         choice = input("Choose: ").strip()

#         if choice == "0":
#             break
#         elif choice in tables:
#             tables[choice][1]()
#         else:
#             print("Invalid choice, try again")


