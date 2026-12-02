# Manufacturing Production Tracker
# CSC121 - Final Project
# Purpose: View, add, search, and update manufaturing production records using a command-line application.
# Data Source: Synthetic manufacturing data




# importing Libraries

import csv
import re
#--------------------




# Production Job Class

class ProductionJob:
    def __init__(self, job_number, part_name, production_hours, status, last_modified_by):
        self.job_number = job_number
        self.part_name = part_name
        self.production_hours = production_hours
        self.status = status
        self.last_modified_by = last_modified_by

# -----------------------------------------------------------------------------------------

# CSV File Operations
CSV_FILE = "production_jobs.csv"

# Load Jobs
# Load existing production records from CSV file

def load_jobs():
    jobs = []

    try:
        with open(CSV_FILE, "r", newline = "", encoding = "utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                job = ProductionJob(
                    row["job_number"],
                    row["part_name"],
                    float(row["production_hours"]),
                    row["status"],
                    row["last_modified_by"])
                jobs.append(job)
    except FileNotFoundError:
        return jobs
    
    return jobs
# -----------------------------------------------------------------------------------------




# Save Jobs
# Saves production records to the CSV file

def save_jobs(jobs):
    with open(CSV_FILE, "w", newline = "", encoding = "utf-8") as file:

        fieldnames = ["job_number", "part_name", "production_hours", "status", "last_modified_by"]

        writer = csv.DictWriter(file, fieldnames = fieldnames)
        writer.writeheader()

        for job in jobs:
            writer.writerow({
                "job_number": job.job_number, 
                "part_name": job.part_name, 
                "production_hours": job.production_hours, 
                "status": job.status, 
                "last_modified_by": job.last_modified_by})
# -----------------------------------------------------------------------------------------



# The Welcome Screen (Displays the welcome message and asks for the users name)

def welcome_screen():
    print("=" * 60)
    print("MANUFACTURING PRODUCTION TRACKER")
    print("=" * 60)

    input("Press enter to continue")
    username = input("Enter your name: ").strip()

    while not username:
        print("user name can not be blank.")
        username = input("Enter your name: ").strip()

    print(f"\nWelcome, {username}!")
    return username
# ---------------------------------------------------------------------------------




# Main Menu (Displays avaiable menu options and returns user selection)

def show_menu(username):
    print("\n" + "=" * 60)
    print("MANUFACTURING PRODUCTION TRACKER")
    print(f"Current User: {username}")
    print("=" * 60)

    print("1. View Production Jobs")
    print("2. Add Production Job")
    print("3. Search Production Jobs")
    print("4. Update Production Job")
    print("5. Exit")

    choice = input("\nSelect an option (1-5): ").strip()

    return choice

# Main Program and Option Operations (controls program startup and menu options)
def main():
    jobs = load_jobs()
    username = welcome_screen()

    while True:
        choice = show_menu(username)

        if choice == "1":
            print("View Production Jobs")

        elif choice == "2":
            print("Add Production Job")

        elif choice == "3":
            print("Search Production Jobs")

        elif choice == "4":
            print("Update Production Job")

        elif choice == "5":
            print(f"\nGoodbye, {username}!")
            break

        else:
            print("Invalid selection. Please try again.")

# --------------------------------------------------

# Program Entry Point
if __name__ == "__main__":
    main()