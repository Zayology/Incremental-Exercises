# Step 1 - Display Customer Ratings

ratings = [
    [5, 4, 5],
    [3, 5, 4],
    [5, 5, 5]
]

# Loop through each row.
for row in ratings:

    # Loop through each rating.
    for rating in row:

        # Display each rating.
        print(rating, end=" ")

    # Move to the next line.
    print()
print(" ")

# Step 2 - Find Total Rating

ratings = [
    [5, 4, 5],
    [3, 5, 4],
    [5, 5, 5]
]

# Store the total.
total = 0

# Loop through each row.
for row in ratings:

    # Loop through each rating.
    for rating in row:

        # Display the rating.
        print(rating, end=" ")

        # Add the rating to the total.
        total += rating

    print()

# Display total.
print("\nTotal Rating =", total)
print(" ")

# Step 3 - Count Ratings

ratings = [
    [5, 4, 5],
    [3, 5, 4],
    [5, 5, 5]
]

# Store total.
total = 0

# Count ratings.
count = 0

for row in ratings:

    for rating in row:

        print(rating, end=" ")

        total += rating

        # Count one rating.
        count += 1

    print()

print("\nTotal Rating =", total)
print("Number of Ratings =", count)
print(" ")

# Step 4 - Calculate Average Rating

ratings = [
    [5, 4, 5],
    [3, 5, 4],
    [5, 5, 5]
]

total = 0
count = 0

for row in ratings:

    for rating in row:

        print(rating, end=" ")

        total += rating
        count += 1

    print()

# Calculate average.
average = total / count

print("\nAverage Rating =", average)
print(" ")

# Step 5 - Round the Average

ratings = [
    [5, 4, 5],
    [3, 5, 4],
    [5, 5, 5]
]

total = 0
count = 0

for row in ratings:

    for rating in row:

        print(rating, end=" ")

        total += rating
        count += 1

    print()

average = total / count

print("\nAverage Rating =", round(average, 2))
print(" ")

# Step 6 - Count Perfect Ratings

ratings = [
    [5, 4, 5],
    [3, 5, 4],
    [5, 5, 5]
]

total = 0
count = 0

# Count perfect ratings.
perfect = 0

for row in ratings:

    for rating in row:

        print(rating, end=" ")

        total += rating
        count += 1

        # Check for a perfect rating.
        if rating == 5:

            perfect += 1

    print()

average = total / count

print("\nAverage Rating =", round(average, 2))
print("Perfect Ratings =", perfect)
print(" ")

# Step 7 - Complete Customer Ratings Report

ratings = [
    [5, 4, 5],
    [3, 5, 4],
    [5, 5, 5]
]

# 1. Store the total rating.
total = 0

# 2. Count the number of ratings.
count = 0

# 3. Count perfect ratings.
perfect = 0

# 4. Loop through each customer's ratings.
for row in ratings:

    # 5. Loop through each rating.
    for rating in row:

        # 6. Display the rating.
        print(rating, end=" ")

        # 7. Add the rating to the total.
        total += rating

        # 8. Count the rating.
        count += 1

        # 9. Check for a perfect rating.
        if rating == 5:

            # 10. Increase the perfect rating counter.
            perfect += 1

    # 11. Move to the next row.
    print()

# 12. Calculate the average.
average = total / count

# 13. Display the average.
print("\nAverage Rating =", round(average, 2))

# 14. Display perfect ratings.
print("Perfect Ratings =", perfect)
print(" ")