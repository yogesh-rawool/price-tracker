import csv

products = open("products.txt").read().splitlines()

with open("prices.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Product", "Price"])

    for product in products:
        # dummy price (replace later with scraping)
        writer.writerow([product, "1000"])