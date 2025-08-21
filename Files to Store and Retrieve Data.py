# Swastika Ghimire
# CIS261011VA001-1256-001
# Week 7 - Course Project Phase 3: Using Files to Store and Retrieve Data
# August 25, 2025

import os

FILENAME = "employees.txt"

# Function to add records
def add_records():
    with open(FILENAME, "a") as f:
        while True:
            from_date = input("From date (YYYY-MM-DD): ")
            to_date = input("To date (YYYY-MM-DD): ")
            name = input("Employee name: ")
            hours = input("Total hours: ")
            rate = input("Hourly rate: ")
            tax = input("Tax rate (%): ")

            record = f"{from_date}|{to_date}|{name}|{hours}|{rate}|{tax}\n"
            f.write(record)

            another = input("Add another employee? (y/n): ").lower()
            if another != "y":
                break

# Function to run report
def run_report():
    if not os.path.exists(FILENAME):
        print("No employee data found.")
        return

    date_filter = input("Enter a from-date for report (YYYY-MM-DD) or 'All': ")

    total_hours = 0.0
    total_gross = 0.0
    total_tax = 0.0
    total_net = 0.0

    with open(FILENAME, "r") as f:
        for line in f:
            from_date, to_date, name, hours, rate, tax = line.strip().split("|")
            hours = float(hours)
            rate = float(rate)
            tax = float(tax)

            gross = hours * rate
            tax_amount = gross * (tax / 100)
            net = gross - tax_amount

            if date_filter == "All" or date_filter == from_date:
                print(f"{from_date} to {to_date} | {name} | Hours: {hours} | Rate: {rate} | Gross: {gross:.2f} | Tax: {tax_amount:.2f} | Net: {net:.2f}")

                total_hours += hours
                total_gross += gross
                total_tax += tax_amount
                total_net += net

    print("\nTOTALS")
    print(f"Total Hours: {total_hours}")
    print(f"Total Gross: {total_gross:.2f}")
    print(f"Total Tax: {total_tax:.2f}")
    print(f"Total Net: {total_net:.2f}")

# Main program
def main():
    print("Employee Payroll Data Program\n")
    add_records()
    run_report()

if __name__ == "__main__":
    main()
