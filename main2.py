
# College Canteen Order Queue

# Empty list
orders = []



# 1. Enter number of orders
count = int(input("Enter number of orders: "))

# 2. Collect food orders
for i in range(count):

    food = input("Enter food name: ")

    while food.strip() == "":
        print("Food name cannot be empty!")
        food = input("Enter food name: ")

    orders.append(food)

# 3. Display all orders
print("\nCurrent Orders:", ", ".join(orders))

# 4. Complete first order
if len(orders) > 0:

    completed = orders.pop(0)

    print("Completed Order:", completed)

else:
    print("No order to complete!")

# 5. Display remaining orders
if len(orders) > 0:

    print("Remaining Orders:", ", ".join(orders))

else:
    print("No orders remaining!")

print("Thank you!")
