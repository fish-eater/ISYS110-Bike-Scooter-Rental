# ------------------------------------------------------------
# bike and scooter rental manager
# lab 6 - functions, exceptions, tuples, and dictionaries
# ------------------------------------------------------------
# description: manage rental records and rental type rates
#
# pseudocode
# 1. create starting rental records, fixed information, and rental rates
# 2. display the fixed information
# 3. show the main menu until the user quits
# 4. let the user display, add, or delete rental records
# 5. let the user display, add, look up, modify, or delete rental rates
# 6. protect numeric input with try/except ValueError
# 7. show helpful messages when a key or record does not exist

# ------------------------------------------------------------
# STARTING DATA
# ------------------------------------------------------------
rentals = [
    ["Avery", "Bike", 3, 12.50, 41.25],
    ["Jordan", "Scooter", 2, 15.00, 33.00],
    ["Taylor", "E-bike", 4, 18.00, 79.20]
]

# fixed information belongs in a tuple
rental_info = ("Monday-Friday: 8 AM-6 PM", "Saturday-Sunday: 9 AM-5 PM",
               "Maintenance fee: 10%")

# users can manage these dictionary values
rental_rates = {
    "Bike": 12.50,
    "Scooter": 15.00,
    "E-bike": 18.00
}

# ------------------------------------------------------------
# DISPLAY FIXED INFORMATION
# ------------------------------------------------------------
def show_rental_info():
    print("\nRENTAL INFORMATION")
    for item in rental_info:
        print("-", item)

# ------------------------------------------------------------
# DISPLAY RENTAL RECORDS
# ------------------------------------------------------------
def display_rentals():
    if len(rentals) == 0:
        print("\nNo rental records are available.")
        return

    print("\nRENTAL RECORDS")
    for number, rental in enumerate(rentals, start=1):
        print(f"{number}. Customer: {rental[0]} | Type: {rental[1]} | "
              f"Hours: {rental[2]} | Hourly rate: ${rental[3]:.2f} | "
              f"Total: ${rental[4]:.2f}")

# ------------------------------------------------------------
# ADD A RENTAL
# ------------------------------------------------------------
def add_rental():
    name = input("Customer name: ").strip()
    if name == "":
        print("Customer name cannot be blank.")
        return

    rental_type = input("Rental type (Bike, Scooter, E-bike): ").strip().title()
    if rental_type not in rental_rates:
        print("That rental type is not in the rate list.")
        return

    try:
        hours = float(input("Number of rental hours: "))
        if hours <= 0:
            print("Hours must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid number for hours.")
        return

    rate = rental_rates[rental_type]
    total = rate * hours * 1.10
    rentals.append([name, rental_type, hours, rate, total])
    print(f"Rental for {name} was added. Total with maintenance: ${total:.2f}")
    answer = input("Display the updated rental list? (y/n): ").strip().lower()
    if answer == "y":
        display_rentals()

# ------------------------------------------------------------
# DELETE A RENTAL
# ------------------------------------------------------------
def delete_rental():
    display_rentals()
    if len(rentals) == 0:
        return

    try:
        number = int(input("Enter the record number to delete: "))
    except ValueError:
        print("Please enter a whole-number record number.")
        return

    if number < 1 or number > len(rentals):
        print("That record number does not exist.")
    else:
        removed = rentals.pop(number - 1)
        print(f"Removed the rental for {removed[0]}.")

# ------------------------------------------------------------
# DICTIONARY OPERATIONS
# ------------------------------------------------------------
def manage_rates():
    while True:
        print("\nRENTAL RATE MENU")
        print("1. Display rates")
        print("2. Add a rate")
        print("3. Look up a rate")
        print("4. Modify a rate")
        print("5. Delete a rate")
        print("q. Return to main menu")
        choice = input("Choose an option: ").strip().lower()

        if choice == "1":
            for key, value in rental_rates.items():
                print(f"{key}: ${value:.2f}")

        elif choice == "2":
            key = input("New rental type: ").strip().title()
            if key in rental_rates:
                print("That rental type already exists.")
            elif key == "":
                print("Rental type cannot be blank.")
            else:
                try:
                    value = float(input("Hourly rate: "))
                    if value <= 0:
                        print("Rate must be greater than zero.")
                    else:
                        rental_rates[key] = value
                        print(f"{key} was added.")
                except ValueError:
                    print("Please enter a valid number for the rate.")

        elif choice == "3":
            key = input("Rental type to look up: ").strip().title()
            if key in rental_rates:
                print(f"{key}: ${rental_rates[key]:.2f}")
            else:
                print("That rental type was not found.")

        elif choice == "4":
            key = input("Rental type to modify: ").strip().title()
            if key in rental_rates:
                try:
                    value = float(input("New hourly rate: "))
                    if value <= 0:
                        print("Rate must be greater than zero.")
                    else:
                        rental_rates[key] = value
                        print(f"{key} was updated.")
                except ValueError:
                    print("Please enter a valid number for the rate.")
            else:
                print("That rental type was not found.")

        elif choice == "5":
            key = input("Rental type to delete: ").strip().title()
            if key in rental_rates:
                removed = rental_rates.pop(key)
                print(f"Deleted {key}, which had a rate of ${removed:.2f}.")
            else:
                print("That rental type was not found.")

        elif choice == "q":
            break
        else:
            print("Invalid rate menu choice.")

# ------------------------------------------------------------
# MAIN MENU
# ------------------------------------------------------------
def main():
    show_rental_info()

    while True:
        print("\nBIKE AND SCOOTER RENTAL MANAGER")
        print("1. Display rentals")
        print("2. Add a rental")
        print("3. Delete a rental")
        print("4. Manage rental rates")
        print("q. Quit")
        choice = input("Choose an option: ").strip().lower()

        if choice == "1":
            display_rentals()
        elif choice == "2":
            add_rental()
        elif choice == "3":
            delete_rental()
        elif choice == "4":
            manage_rates()
        elif choice == "q":
            print("Rental manager closed.")
            break
        else:
            print("Invalid menu choice. Please try again.")

if __name__ == "__main__":
    main()
