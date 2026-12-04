
# bike and scooter rental manager v4
# by wyatt karnes

# version 4 = list management
# users can display, add, and delete rental records

# -------------------- PSEUDOCODE --------------------
# initialize at least three sample rental records
# store each rental as a list inside a larger list
# repeat the menu until the user enters q
# if the user chooses 1
#     display all rental records
# if the user chooses 2
#     collect information for a new rental
#     calculate rental cost, maintenance fee, and total
#     add the new rental using append()
#     ask whether to display the updated records
# if the user chooses 3
#     display numbered rental records
#     ask which record to delete
#     check that the selected number is valid
#     remove the selected record using pop()
# if the user chooses q
#     quit the program
# otherwise
#     display an invalid selection message

# -------------------- INITIALIZE RENTALS --------------------

print("===================================")
print("   BIKE AND SCOOTER RENTAL MANAGER")
print("===================================")

# each record contains customer name, rental type, membership,
# hourly rate, rental hours, and total cost

rentals = [
    ["Avery", "Bike", "Standard", 12.50, 3, 41.25],
    ["Jordan", "Scooter", "Premium", 15.00, 2, 33.00],
    ["Taylor", "Bike", "Premium", 10.00, 4, 44.00]
]

# -------------------- MAIN MENU --------------------

choice = ""

while choice.lower() != "q":

    print()
    print("----- RENTAL MENU -----")
    print("1. Display all rentals")
    print("2. Add a rental")
    print("3. Delete a rental")
    print("Q. Quit")
    print("-----------------------")

    choice = input("enter your choice: ")

    # -------------------- DISPLAY RENTALS --------------------

    if choice == "1":

        print()
        print("========== ALL RENTALS ==========")

        if len(rentals) == 0:
            print("there are no rentals to display.")

        else:
            for rental in rentals:
                print()
                print("customer name:", rental[0])
                print("rental type:", rental[1])
                print("membership:", rental[2])
                print(f"hourly rate: ${rental[3]:.2f}")
                print("rental hours:", rental[4])
                print(f"total cost: ${rental[5]:.2f}")
                print("--------------------------------")

        print("total rental records:", len(rentals))

    # -------------------- ADD A RENTAL --------------------

    elif choice == "2":

        print()
        print("========== ADD A RENTAL ==========")

        customer_name = input("enter customer name: ")
        rental_type = input("enter rental type (bike or scooter): ")
        membership = input("enter membership (standard or premium): ")

        hourly_rate = float(input("enter hourly rental rate: $"))
        rental_hours = int(input("enter number of rental hours: "))

        # calculate rental cost and maintenance fee
        rental_cost = hourly_rate * rental_hours
        maintenance_fee = rental_cost * 0.10
        total_cost = rental_cost + maintenance_fee

        # create a new rental record
        new_rental = [
            customer_name,
            rental_type,
            membership,
            hourly_rate,
            rental_hours,
            total_cost
        ]

        # add the new record to the rentals list
        rentals.append(new_rental)

        print()
        print("rental successfully added!")
        print(f"rental cost: ${rental_cost:.2f}")
        print(f"maintenance fee (10%): ${maintenance_fee:.2f}")
        print(f"total cost: ${total_cost:.2f}")

        # ask whether the user wants to see the updated list
        display_choice = input("display the records now? (y/n): ")

        if display_choice.lower() == "y":

            print()
            print("========== UPDATED RENTALS ==========")

            for rental in rentals:
                print()
                print("customer name:", rental[0])
                print("rental type:", rental[1])
                print("membership:", rental[2])
                print(f"hourly rate: ${rental[3]:.2f}")
                print("rental hours:", rental[4])
                print(f"total cost: ${rental[5]:.2f}")
                print("--------------------------------")

            print("total rental records:", len(rentals))

    # -------------------- DELETE A RENTAL --------------------

    elif choice == "3":

        print()
        print("========== DELETE A RENTAL ==========")

        if len(rentals) == 0:
            print("there are no rentals to delete.")

        else:
            # display numbered rental records
            for index in range(len(rentals)):
                print()
                print(index + 1, ".", rentals[index][0],
                      "-", rentals[index][1])

            # ask which rental should be deleted
            delete_number = int(input("enter the rental number to delete: "))

            # check whether the selected number is valid
            if delete_number >= 1 and delete_number <= len(rentals):

                removed_rental = rentals.pop(delete_number - 1)

                print()
                print("rental successfully deleted!")
                print("removed customer:", removed_rental[0])

            else:
                print("invalid rental number. no records were deleted.")

    # -------------------- INVALID SELECTION --------------------

    elif choice.lower() != "q":

        print("invalid selection. please choose 1, 2, 3, or Q.")

# -------------------- QUIT PROGRAM --------------------

print()
print("thank you for using the bike and scooter rental manager!")
print("goodbye!")
