# ----------------------------------------
# Step 1 - Create a 2D List
# ----------------------------------------

# 1. Create a 2D list to store monthly sales.
sales = [
    [1200, 1500, 1800],
    [2000, 2100, 2200],
    [1600, 1700, 1900]
]

# 2. Print the entire 2D list.
print(sales)
print(" ")

# ----------------------------------------
# Step 2 - Print One Row
# ----------------------------------------

sales = [
    [1200, 1500, 1800],
    [2000, 2100, 2200],
    [1600, 1700, 1900]
]

# 1. Print the first store's sales.
print(sales[0])
print(" ")

# ----------------------------------------
# Step 3 - Print One Value
# ----------------------------------------

sales = [
    [1200, 1500, 1800],
    [2000, 2100, 2200],
    [1600, 1700, 1900]
]

# 1. Print the first month's sales from Store 1.
print(sales[0][0])

# 2. Print the second month's sales from Store 2.
print(sales[1][1])
print(" ")

# ----------------------------------------
# Step 4 - Loop Through Each Store
# ----------------------------------------

sales = [
    [1200, 1500, 1800],
    [2000, 2100, 2200],
    [1600, 1700, 1900]
]

# 1. Loop through every store.
for row in sales:

    # 2. Print the current store.
    print(row)
print(" ")

# ----------------------------------------
# Step 5 - Nested Loops
# ----------------------------------------

sales = [
    [1200, 1500, 1800],
    [2000, 2100, 2200],
    [1600, 1700, 1900]
]

# 1. Loop through every store.
for row in sales:

    # 2. Loop through every month's sales.
    for amount in row:

        # 3. Print one sales amount.
        print(amount)
print(" ")

# ----------------------------------------
# Step 6 - Print Like a Table
# ----------------------------------------

sales = [
    [1200, 1500, 1800],
    [2000, 2100, 2200],
    [1600, 1700, 1900]
]

# 1. Loop through each store.
for row in sales:

    # 2. Loop through each sales amount.
    for amount in row:

        # 3. Print on the same line.
        print(amount, end="\t")

    # 4. Move to the next row.
    print()
print(" ")

# ----------------------------------------
# Step 7 - Report Heading
# ----------------------------------------

sales = [
    [1200, 1500, 1800],
    [2000, 2100, 2200],
    [1600, 1700, 1900]
]

# 1. Print the report title.
print("Monthly Sales Report")

# 2. Print every store.
for row in sales:

    for amount in row:
        print(f"${amount}", end="\t")

    print()
print(" ")

# ----------------------------------------
# Step 8 - Grand Total
# ----------------------------------------

sales = [
    [1200, 1500, 1800],
    [2000, 2100, 2200],
    [1600, 1700, 1900]
]

# 1. Create a variable to store the total.
grand_total = 0

# 2. Loop through every sales amount.
for row in sales:

    for amount in row:

        # 3. Add each value to the total.
        grand_total += amount

# 4. Display the total.
print("Grand Total = $", grand_total)
print(" ")

# ----------------------------------------
# Step 9 - Count Values
# ----------------------------------------

sales = [
    [1200, 1500, 1800],
    [2000, 2100, 2200],
    [1600, 1700, 1900]
]

# 1. Create a counter.
count = 0

# 2. Loop through every value.
for row in sales:

    for amount in row:

        # 3. Increase the counter.
        count += 1

# 4. Print the number of values.
print("Count =", count)
print(" ")

# ----------------------------------------
# Step 10 - Calculate Average
# ----------------------------------------

sales = [
    [1200, 1500, 1800],
    [2000, 2100, 2200],
    [1600, 1700, 1900]
]

grand_total = 0
count = 0

# 1. Process every sales amount.
for row in sales:

    for amount in row:

        grand_total += amount
        count += 1

# 2. Calculate the average.
average = grand_total / count

# 3. Print the average.
print("Average = $", round(average, 2))
print(" ")

# ----------------------------------------
# Step 11 - Complete Monthly Sales Report
# ----------------------------------------

# 1. Create the 2D list.
sales = [
    [1200, 1500, 1800],
    [2000, 2100, 2200],
    [1600, 1700, 1900]
]

# 2. Create variables.
grand_total = 0
count = 0

# 3. Print the heading.
print("Monthly Sales Report")

# 4. Process each store.
for row in sales:

    # 5. Process each month's sales.
    for amount in row:

        # 6. Display the sales amount.
        print(f"${amount}", end="\t")

        # 7. Add to the grand total.
        grand_total += amount

        # 8. Increase the counter.
        count += 1

    # 9. Move to the next line.
    print()

# 10. Calculate the average.
average = grand_total / count

# 11. Display the results.
print("\nGrand Total = $", grand_total)
print("Average Monthly Sales = $", round(average, 2))
print(" ")