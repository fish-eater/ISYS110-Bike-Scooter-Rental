
# bike and scooter rental manager v2

# by wyatt karnes

# Version two adds in a RENTAL DURATION if/elif/else check! 

# customer information
print("welcome to the bike and scooter rental manager!")

customer_name = input("enter your name: ")
customer_age = int(input("enter your age: "))

# rental information
rental_type = input("enter rental type (bike or scooter): ")
hourly_rate = float(input("enter hourly rental rate: $"))
rental_hours = float(input("enter number of rental hours: "))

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

# display summary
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
print("--------------------------")
