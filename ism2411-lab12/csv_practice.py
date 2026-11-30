# Exercise 2 - Read and print raw rows
# import csv

# with open("data/sales.csv", "r") as file:
#     reader = csv.reader(file)

#     for row in reader:
#         print(row) 

# Exercise 3 - Skip the Header

# import csv

# with open("data/sales.csv", "r") as file:
#     reader = csv.reader(file)

#     header = next(reader) # Skip the header row
#     print("Header:", header)

#     for row in reader:
#         print(row)

# Exercise 4 - Compute Totals

import csv

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    header = next(reader)
    print("Header:", header)

    total_revenue = 0

    for row in reader:
        print(row)
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])

        revenue = price * quantity

        print(f"{product}: {quantity} units * ${price:.2f} = ${revenue:.2f}")

        total_revenue += revenue

    print(f"\nTotal revenue: ${total_revenue:.2f}")