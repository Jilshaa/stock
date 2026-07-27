import csv

input_file = "stock.csv"
output_file = "restock_report.csv"

restock_items = []

try:
    with open(input_file, mode="r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                item = row["item_name"].strip()
                quantity = int(row["current_quantity"])
                threshold = int(row["reorder_threshold"])

                if quantity < threshold:

                    # Priority
                    if quantity <= threshold * 0.25:
                        priority = "Critical"
                    else:
                        priority = "Low"

                    reorder_qty = threshold - quantity

                    restock_items.append({
                        "Item": item,
                        "Current Quantity": quantity,
                        "Threshold": threshold,
                        "Priority": priority,
                        "Suggested Reorder": reorder_qty
                    })

            except (ValueError, KeyError):
                print("Skipped malformed row:", row)

except FileNotFoundError:
    print("Input file not found.")
    exit()

# Console Report
print("\n========== RESTOCK REPORT ==========")

if restock_items:
    for item in restock_items:
        print(
            f"{item['Item']} | Qty: {item['Current Quantity']} | "
            f"Threshold: {item['Threshold']} | "
            f"{item['Priority']} | "
            f"Reorder: {item['Suggested Reorder']}"
        )
else:
    print("All items have sufficient stock.")

# Export CSV
with open(output_file, mode="w", newline="") as file:
    fieldnames = [
        "Item",
        "Current Quantity",
        "Threshold",
        "Priority",
        "Suggested Reorder"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(restock_items)

print(f"\nCSV report saved as '{output_file}'")

# Simulated Email Alert
if restock_items:
    print("\n===== EMAIL ALERT =====")
    print("Subject: Restock Alert")
    print("The following items require restocking:\n")

    for item in restock_items:
        print(
            f"- {item['Item']} ({item['Priority']}) "
            f"- Reorder {item['Suggested Reorder']} units"
        )

# Reflection Note
print("\nReflection:")
print("With more time, I would automate daily execution using a scheduler,")
print("integrate supplier APIs for automatic purchase orders,")
print("and maintain historical stock trends for demand forecasting.")
