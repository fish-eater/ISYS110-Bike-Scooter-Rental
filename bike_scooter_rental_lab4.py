
# bike and scooter rental manager v3
# by wyatt karnes

# Version 2 added if/elif/else
# Version 3 adds while and for loops to process multiple rentals

# PLANNING BELOW !!!!!!!!!!!!!!!!!!!!!!!!!!!!

# PSEUDOCODE ----
# get the customer information
# ask the user to enter rental information repeatedly
# stop when the user enters done for the rental type
# skip a rental if the hours are zero or less
# calculate the rental cost, fee, and total
# classify the rental duration
# display the rental summary
# use a for loop to display three summary steps

# WHILE LOOP PSEUDOCODE ------
# while the user has not entered done
#     get the rental information
#     if the hours are zero or less
#         skip this rental
#     calculate the rental costs
#     classify the rental duration
#     display the rental summary

# FOR LOOP PSEUDOCODE ----
# repeat three times
#     display the summary step number

# customer information
print("welcome to the bike and scooter rental manager!")

customer_name = input("enter your name: ")
customer_age = int(input("enter your age: "))

# while loop for multiple rentals
while True:

    # rental information
    rental_type = input("enter rental type (bike or scooter), or done to finish: ")

    # stop entering rentals when the user types done
    if rental_type.lower() == "done":
        print("finished entering rentals.")
        break

    hourly_rate = float(input("enter hourly rental rate: $"))
    rental_hours = float(input("enter number of rental hours: "))

    # skip rentals with invalid hours
    if rental_hours <= 0:
        print("rental hours must be greater than zero. skipping this rental.")
        continue

    # calculations
    rental_cost = hourly_rate * rental_hours
    maintenance_fee = rental_cost * 0.10
    total_cost = rental_cost + maintenance_fee

    # classify rental duration
    if rental_hours <= 1:
        rental_category = "short rental"
    elif rental_hours <= 4:
        rental_category = "medium rental"
    else:
        rental_category = "long rental"

    # display rental summary
    print()
    print("----- rental summary -----")
    print(f"customer name: {customer_name}")
    print(f"customer age: {customer_age}")
    print(f"rental type: {rental_type}")
    print(f"hourly rate: ${hourly_rate:.2f}")
    print(f"rental hours: {rental_hours:.1f}")
    print(f"rental category: {rental_category}")
    print(f"rental cost: ${rental_cost:.2f}")
    print(f"maintenance fee (10%): ${maintenance_fee:.2f}")
    print(f"total cost: ${total_cost:.2f}")

    # for loop to show three summary steps
    print("rental processing steps:")
    for step in range(1, 4):
        print(f"step {step}: rental summary checked")

    print("--------------------------")
    print("you can enter another rental or type done to finish.")

# final message
print("thank you for using the bike and scooter rental manager!")
