import csv

def calculate(total_parts, service_charge, tax=18):
    if service_charge == 0:
        raise Exception("Service charge cannot be zero")

    tax_amount = (total_parts + service_charge) * tax / 100
    return total_parts + service_charge + tax_amount

def save_invoice(name, amount):
    with open("invoices.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, amount])
