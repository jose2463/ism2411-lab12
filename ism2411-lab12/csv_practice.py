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

# import csv

# with open("data/sales.csv", "r") as file:
#     reader = csv.reader(file)

#     header = next(reader)
#     print("Header:", header)

#     total_revenue = 0

#     for row in reader:
#         print(row)
#         product = row[0]
#         price = float(row[1])
#         quantity = int(row[2])

#         revenue = price * quantity

#         print(f"{product}: {quantity} units * ${price:.2f} = ${revenue:.2f}")

#         total_revenue += revenue

#     print(f"\nTotal revenue: ${total_revenue:.2f}")

# Exercise 5 - 
# import csv

# with open("data/sales.csv", "r") as file:
#     reader = csv.reader(file)

#     header = next(reader)
#     print("Header:", header)

#     total_rows = 0  
#     written_rows = 0

#     with open("data/cleaned.csv", "w", newline="") as output_file:
#         writer = csv.writer(output_file)

#         writer.writerow(["Product", "Price", "Qty", "Total"])

#         for row in reader:
#             total_rows += 1

#             product = row[0]
#             price = float(row[1])
#             quantity = int(row[2])

#             total = price * quantity

#             if total > 100:
#                 writer.writerow([product, price, quantity, total])
#                 written_rows += 1

#     print(f"Rows written: {written_rows}")
#     print(f"Original rows: {total_rows}")

# Exercise 6 - csv.dictReader


# import csv

# with open("data/sales.csv", "r") as file:
#     reader = csv.DictReader(file)

#     total_rows = 0
#     written_rows = 0
#     total_revenue = 0

#     for row in reader:
#         total_rows += 1

#         product = row["product"]
#         price = float(row["price"])
#         quantity = int(row["quantity"])

#         total = price * quantity
#         total_revenue += total

#         if total > 100:
#             written_rows += 1

#     print(f"Original rows: {total_rows}")
#     print(f"Rows over $100: {written_rows}")
#     print(f"Total revenue: ${total_revenue:.2f}")

# csv.reader is useful accessing columns by their position.
# DictReader is better used when you want readable code and access columns by name.

# Exercise 7 - Sales Summary


# import csv

# with open("data/sales.csv", "r") as file:
#     reader = csv.DictReader(file)

#     summary = {}

#     for row in reader:
#         product = row["product"]
#         price = float(row["price"])
#         quantity = int(row["quantity"])

#         revenue = price * quantity

#         if product in summary:
#             summary[product] += revenue
#         else:
#             summary[product] = revenue

#     for product in sorted(summary):
#         print(f"{product}: ${summary[product]:.2f}")

# Exercise 8 - Append mode log


import csv
from datetime import datetime

total_revenue = 0

with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        price = float(row["price"])
        quantity = int(row["quantity"])

        revenue = price * quantity
        total_revenue += revenue

timestamp = datetime.now()

with open("data/run_log.txt", "a") as log_file:
    log_file.write(
        f"{timestamp} - Total revenue: ${total_revenue:.2f}\n"
    )

print(f"Total revenue: ${total_revenue:.2f}")
print("Revenue saved to run_log.txt")
