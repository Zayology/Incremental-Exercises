# Step 1 - Display Product Prices

prices = [
    [12.99, 8.50, 15.75],
    [5.99, 9.49, 14.99],
    [20.00, 18.50, 7.25]
]

# Loop through each row.
for row in prices:

    # Loop through each price.
    for price in row:

        # Display the price.
        print(price, end="\t")

    # Move to the next line.
    print()
print(" ")

# Step 2 - Format Prices

prices = [
    [12.99, 8.50, 15.75],
    [5.99, 9.49, 14.99],
    [20.00, 18.50, 7.25]
]

for row in prices:

    for price in row:

        # Display with two decimal places.
        print(f"${price:.2f}", end="\t")

    print()
print(" ")

# Step 3 - Find Total Value

prices = [
    [12.99, 8.50, 15.75],
    [5.99, 9.49, 14.99],
    [20.00, 18.50, 7.25]
]

# Store the total.
total = 0

for row in prices:

    for price in row:

        print(f"${price:.2f}", end="\t")

        # Add the current price.
        total += price

    print()

print("\nTotal Value = $", round(total, 2))
print(" ")

# Step 4 - Find Highest Price

prices = [
    [12.99, 8.50, 15.75],
    [5.99, 9.49, 14.99],
    [20.00, 18.50, 7.25]
]

# Assume the first price is the highest.
highest = prices[0][0]

for row in prices:

    for price in row:

        print(f"${price:.2f}", end="\t")

        # Is this price larger?
        if price > highest:
            highest = price

    print()

print("\nMost Expensive = $", highest)
print(" ")

# Step 5 - Find Lowest Price

prices = [
    [12.99, 8.50, 15.75],
    [5.99, 9.49, 14.99],
    [20.00, 18.50, 7.25]
]

# Assume the first price is the lowest.
lowest = prices[0][0]

for row in prices:

    for price in row:

        print(f"${price:.2f}", end="\t")

        # Is this price smaller?
        if price < lowest:
            lowest = price

    print()

print("\nCheapest = $", lowest)
print(" ")

# Step 6 - Total and Highest

prices = [
    [12.99, 8.50, 15.75],
    [5.99, 9.49, 14.99],
    [20.00, 18.50, 7.25]
]

total = 0
highest = prices[0][0]

for row in prices:

    for price in row:

        print(f"${price:.2f}", end="\t")

        total += price

        if price > highest:
            highest = price

    print()

print("\nTotal Value = $", round(total, 2))
print("Most Expensive = $", highest)
print(" ")

# Step 7 - Total and Lowest

prices = [
    [12.99, 8.50, 15.75],
    [5.99, 9.49, 14.99],
    [20.00, 18.50, 7.25]
]

total = 0
lowest = prices[0][0]

for row in prices:

    for price in row:

        print(f"${price:.2f}", end="\t")

        total += price

        if price < lowest:
            lowest = price

    print()

print("\nTotal Value = $", round(total, 2))
print("Cheapest = $", lowest)
print(" ")

# Step 8 - Complete Program

prices = [
    [12.99, 8.50, 15.75],
    [5.99, 9.49, 14.99],
    [20.00, 18.50, 7.25]
]

# Assume the first price is both the highest and lowest.
highest = prices[0][0]
lowest = prices[0][0]

# Store the total value.
total = 0

# Loop through each row.
for row in prices:

    # Loop through each price.
    for price in row:

        # Display the formatted price.
        print(f"${price:.2f}", end="\t")

        # Add to the total.
        total += price

        # Update the highest price.
        if price > highest:
            highest = price

        # Update the lowest price.
        if price < lowest:
            lowest = price

    print()

print("\nTotal Value = $", round(total, 2))
print("Most Expensive = $", highest)
print("Cheapest = $", lowest)
print(" ")
