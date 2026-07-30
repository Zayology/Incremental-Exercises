# =====================================
# Step 1 - Create a 2D List
# =====================================

# 1. Create a table of employee salaries.
salaries = [
    [5000, 5200, 5100],
    [4800, 4950, 5050],
    [6000, 6100, 6200]
]

# 2. Display the entire table.
print(salaries)
print(" ")

# =====================================
# Step 2 - Display One Row
# =====================================

salaries = [
    [5000, 5200, 5100],
    [4800, 4950, 5050],
    [6000, 6100, 6200]
]

# 1. Display the first department.
print(salaries[0])
print(" ")

# =====================================
# Step 3 - Display One Salary
# =====================================

salaries = [
    [5000, 5200, 5100],
    [4800, 4950, 5050],
    [6000, 6100, 6200]
]

# 1. Display the first employee salary.
print(salaries[0][0])
print(" ")

# =====================================
# Step 4 - Loop Through Rows
# =====================================

salaries = [
    [5000, 5200, 5100],
    [4800, 4950, 5050],
    [6000, 6100, 6200]
]

# 1. Loop through each department.
for row in salaries:

    # 2. Display one department.
    print(row)
print(" ")

# =====================================
# Step 5 - Nested Loops
# =====================================

salaries = [
    [5000, 5200, 5100],
    [4800, 4950, 5050],
    [6000, 6100, 6200]
]

# 1. Loop through each department.
for row in salaries:

    # 2. Loop through each salary.
    for salary in row:

        # 3. Display the salary.
        print(salary)
print(" ")

# =====================================
# Step 6 - Print on One Line
# =====================================

salaries = [
    [5000, 5200, 5100],
    [4800, 4950, 5050],
    [6000, 6100, 6200]
]

# 1. Loop through each department.
for row in salaries:

    # 2. Loop through each salary.
    for salary in row:

        # 3. Display each salary on the same line.
        print(salary, end="\t")

    # 4. Move to the next row.
    print()
print(" ")

# =====================================
# Step 7 - Format Output
# =====================================

salaries = [
    [5000, 5200, 5100],
    [4800, 4950, 5050],
    [6000, 6100, 6200]
]

# 1. Loop through each department.
for row in salaries:

    # 2. Loop through each salary.
    for salary in row:

        # 3. Display salary with a dollar sign.
        print(f"${salary}", end="\t")

    # 4. Move to the next row.
    print()
print(" ")

# =====================================
# Step 8 - Highest Salary
# =====================================

salaries = [
    [5000, 5200, 5100],
    [4800, 4950, 5050],
    [6000, 6100, 6200]
]

# 1. Assume the first salary is the highest.
highest = salaries[0][0]

# 2. Display it.
print(highest)
print(" ")

# =====================================
# Step 9 - Find Highest Salary
# =====================================

salaries = [
    [5000, 5200, 5100],
    [4800, 4950, 5050],
    [6000, 6100, 6200]
]

# 1. Assume the first salary is the highest.
highest = salaries[0][0]

# 2. Check every salary.
for row in salaries:

    for salary in row:

        # 3. Is this salary larger?
        if salary > highest:

            # 4. Save the new highest salary.
            highest = salary

# 5. Display the result.
print("Highest Salary =", highest)
print(" ")

# =====================================
# Step 10 - Lowest Salary
# =====================================

salaries = [
    [5000, 5200, 5100],
    [4800, 4950, 5050],
    [6000, 6100, 6200]
]

# 1. Assume the first salary is the lowest.
lowest = salaries[0][0]

# 2. Display it.
print(lowest)
print(" ")

# =====================================
# Step 11 - Find Lowest Salary
# =====================================

salaries = [
    [5000, 5200, 5100],
    [4800, 4950, 5050],
    [6000, 6100, 6200]
]

# 1. Assume the first salary is the lowest.
lowest = salaries[0][0]

# 2. Check every salary.
for row in salaries:

    for salary in row:

        # 3. Is this salary smaller?
        if salary < lowest:

            # 4. Save the new lowest salary.
            lowest = salary

# 5. Display the result.
print("Lowest Salary =", lowest)
print(" ")

# =====================================
# Step 12 - Complete Solution
# =====================================

# 1. Create the salary table.
salaries = [
    [5000, 5200, 5100],
    [4800, 4950, 5050],
    [6000, 6100, 6200]
]

# 2. Assume the first salary is both the highest and lowest.
highest = salaries[0][0]
lowest = salaries[0][0]

# 3. Loop through each department.
for row in salaries:

    # 4. Loop through each employee salary.
    for salary in row:

        # 5. Display the salary.
        print(f"${salary}", end="\t")

        # 6. Is this the highest salary?
        if salary > highest:
            highest = salary

        # 7. Is this the lowest salary?
        if salary < lowest:
            lowest = salary

    # 8. Move to the next department.
    print()

# 9. Display the highest salary.
print("\nHighest Salary = $", highest)

# 10. Display the lowest salary.
print("Lowest Salary = $", lowest)
print(" ")