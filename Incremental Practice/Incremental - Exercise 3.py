# Step 1 - Create a 2D List

inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]

print(inventory)
print(" ")

# Step 2 - Print One Row

inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]

print(inventory[0])
print(" ")

# Step 3 - Print One Item

inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]

print(inventory[0][1])
print(" ")

# Step 4 - Loop Through Each Row

inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]

for row in inventory:
    print(row)
print(" ")

# Step 5 - Loop Through Every Item

inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]

for row in inventory:

    for item in row:
        print(item)
print(" ")

# Step 6 - Display Items Like a Table

inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]

for row in inventory:

    for item in row:
        print(item, end="\t")

    print()
print(" ")

# Step 7 - Create a Total Variable

inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]

total = 0

print(total)
print(" ")

# Step 8 - Calculate Total Inventory

inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]

total = 0

for row in inventory:

    for item in row:

        total += item

print("Total Inventory =", total)
print(" ")

# Step 9 - Display and Add

inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]

total = 0

for row in inventory:

    for item in row:

        print(item, end="\t")
        total += item

    print()

print("\nTotal Inventory =", total)
print(" ")

# Step 10 - Create a Counter

inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]

count = 0

print(count)
print(" ")

# Step 10 - Create a Counter

inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]

count = 0

print(count)
print(" ")

# Step 11 - Count Products Above 20

inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]

count = 0

for row in inventory:

    for item in row:

        if item > 20:

            count += 1

print("Products Above 20 Units =", count)
print(" ")

# Step 12 - Total and Counter Together

inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]

total = 0
count = 0

for row in inventory:

    for item in row:

        total += item

        if item > 20:
            count += 1

print("Total Inventory =", total)
print("Products Above 20 Units =", count)
print(" ")

# Exercise 3 - Inventory Management (Final Solution)

# 1. Create a variable to store the total inventory.
total = 0

# 2. Create a variable to count products with more than 20 units.
count = 0

# 3. Create the inventory table.
inventory = [
    [15, 22, 18],
    [30, 12, 25],
    [10, 28, 35]
]

# 4. Loop through each warehouse row.
for row in inventory:

    # 5. Loop through each inventory quantity.
    for item in row:

        # 6. Display the inventory quantity.
        print(item, end="\t")

        # 7. Add the quantity to the total inventory.
        total += item

        # 8. Check if the quantity is greater than 20.
        if item > 20:

            # 9. Increase the counter.
            count += 1

    # 10. Move to the next row.
    print()

# 11. Display the total inventory.
print("\nTotal Inventory =", total)

# 12. Display the number of products with more than 20 units.
print("Products Above 20 Units =", count)
print(" ")