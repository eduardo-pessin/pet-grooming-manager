import json
from datetime import datetime

FILE = "groomings.json"


def load_groomings():
    try:
        with open(FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


def save_groomings(groomings):
    with open(FILE, "w") as file:
        json.dump(groomings, file, indent=4)


def search_groomings(name):
    results = []
    for grooming in groomings:
        if grooming["pet_name"].lower() == name.lower():
            results.append(grooming)
    return results

groomings = load_groomings()





while True:
    print("\n=== Pet Grooming Manager ===")
    print("1 - Add grooming")
    print("2 - List grooming")
    print("3 - Search grooming")
    print("4 - Remove grooming")
    print("0 - Exit")

    option = input("Select an option: ")

    if option == "0":
        break

    elif option == "1":
        date_input = input("Date (DD/MM/YYYY) [Enter = today]: ")

        if date_input == "":
            date_input = datetime.now().strftime("%d/%m/%Y")

        grooming = {
            "date": date_input,
            "customer_type": input("Customer Type (Avulso/Plano): "),
            "pet_name": input("Pet name: "),
            "breed": input("Breed: "),
            "grooming_type": input("Grooming type (Máquina/Tesoura): "),
            "notes": input("Notes (optional, press Enter to skip): ")
        }

        groomings.append(grooming)
        save_groomings(groomings)

        print("✔ Grooming saved!")

    elif option == "2":
        print("\n--- Grooming History ---")

        for index, grooming in enumerate(groomings):
            print(f"{index + 1} - {grooming['pet_name']} | {grooming['date']} | {grooming['customer_type']}")

    elif option == "3":  # aqui eu coloco o search_groomings(groomings) ao inves do codigo todo que esta abaixo
        search = input("Enter a pet name: ")
        results = search_groomings(search)

        if not results:
            print("Pet not found.")
        else:
            for index, grooming in enumerate(results):
                print(f"{index + 1} - {grooming['pet_name']} | {grooming['date']} | {grooming['customer_type']}")

            choice = input("\nChoose a record (or Enter to go back): ")

            if choice != "":
                    chosen = results[int(choice) - 1]

                    print(f"\n=== {chosen['pet_name']} ===")
                    print(f"1 - Name: {chosen['pet_name']}")
                    print(f"2 - Date: {chosen['date']}")
                    print(f"3 - Breed: {chosen['breed']}")
                    print(f"4 - Grooming type: {chosen['grooming_type']}")
                    print(f"5 - Notes: {chosen['notes']}")

                    print("\n1 - Edit")
                    print("2 - Remove")
                    print("0 - Go back")

                    action = input("Choose an option: ")

                    if action == "1":
                        edit_option = input("Choose a field to edit: ")

                        if edit_option == "1":
                            chosen["pet_name"] = input("New name: ")
                        elif edit_option == "2":
                            chosen["date"] = input("New date (DD/MM/YYYY): ")
                        elif edit_option == "3":
                            chosen["breed"] = input("New breed: ")
                        elif edit_option == "4":
                            chosen["grooming_type"] = input("New grooming type (Máquina/Tesoura): ")
                        elif edit_option == "5":
                            chosen["notes"] = input("New notes: ")

                        save_groomings(groomings)
                        print("✔ Pet updated.")

                    elif action == "2":
                        groomings.remove(chosen)
                        save_groomings(groomings)
                        print("✔ Pet removed.")

    elif option == "4":
        search = input("Enter a pet name: ")
        results = search_groomings(search)


        

        if not results:
            print("Pet not found.")
        else:
            for index, grooming in enumerate(results):
                print(f"{index + 1} - {grooming['pet_name']} | {grooming['date']} | {grooming['customer_type']}")

            choice = input("\nChoose a record (or Enter to go back): ")

            if choice != "":
                    chosen = results[int(choice) - 1]

                    print(f"\n=== {chosen['pet_name']} ===")
                    print(f"1 - Name: {chosen['pet_name']}")
                    print(f"2 - Date: {chosen['date']}")
                    print(f"3 - Breed: {chosen['breed']}")
                    print(f"4 - Grooming type: {chosen['grooming_type']}")
                    print(f"5 - Notes: {chosen['notes']}")

                    print("\n1 - Remove")

                    confirm = input("\nRemove this pet? (s/n): ")


                    if confirm.lower() == "s":

                        groomings.remove(chosen)

                        save_groomings(groomings)

                        print("Pet removed.")

                    else:

                        print("Cancelled.")
                    