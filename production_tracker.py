# Manufacturing Production Tracker
# CSC121 - Final Project
# Purpose: View, add, search, and update manufaturing production records using a command-line application.
# Data Source: Synthetic manufacturing data

# importing Libraries

import csv
import re
import math
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


# Production Job Class


class ProductionJob:
    def __init__(self, job_number, part_name, production_hours, status, last_modified_by):
        self.job_number = job_number
        self.part_name = part_name
        self.production_hours = production_hours
        self.status = status
        self.last_modified_by = last_modified_by

# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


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



# The Welcome Screen (Shows the welcome message and asks for the users name)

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
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------




# Main Menu (Shows avaiable menu options and returns user selection)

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
# --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


# Production Managment Operationgs: (View production Jobs, Shows existing production records, and total job count.)
 
# VIEW JOBS
def view_jobs(jobs):
    print("\n" + "=" * 60)
    print("CURRENT PRODUCTION JOBS")
    print("=" * 60)

    if not jobs:
        print("No production jobs found.")
        return

    for job in jobs:
        print(f"\nJob Number: {job.job_number}")
        print(f"Part Name: {job.part_name}")
        print(f"Production Hours: {job.production_hours}")
        print(f"Status: {job.status}")
        print(f"Last Modified By: {job.last_modified_by}")
        print("-" * 60)

    print(f"\nTotal Production Jobs: {len(jobs)}")

# ADD JOBS
def add_job(jobs, username):
    print("\n" + "=" * 60)
    print("ADD PRODUCTION JOB")
    print("=" * 60)

    while True:
        job_number = input("Enter job number (or CANCEL): ").strip().upper()

        if job_number == "CANCEL":
            print("Add production job cancelled.")
            return

        elif not job_number:
            print("Job number cannot be blank.")

        elif any(job.job_number.upper() == job_number for job in jobs):
            print("Job number already exists.")

        else:
            break
        
    # Collect and validate part name
    while True:
        part_name = input("Enter part name (or CANCEL): ").strip()

        if part_name.upper() == "CANCEL":
            print("Add production job cancelled.")
            return

        elif not part_name:
            print("Part name cannot be blank.")

        else:
            break    

    # Collect and validate production hours
    while True:
        hours_input = input("Enter production hours (or CANCEL): ").strip()

        if hours_input.upper() == "CANCEL":
            print("Add production job cancelled.")
            return

        try:
            production_hours = float(hours_input)

            if not math.isfinite(production_hours) or production_hours < 0:
                print("Enter a real number that is not negative.")

            else:
                break

        except ValueError:
            print("Invalid input. Please enter a number.")

    # Collect and validate job status
    while True:
        status = input("Enter status (Open/Closed or CANCEL): ").strip().title()

        if status == "Cancel":
            print("Add production job cancelled.")
            return

        elif status not in ["Open", "Closed"]:
            print("Invalid status. Please enter Open or Closed.")

        else:
            break

     # Create new production job object
    new_job = ProductionJob(
        job_number,
        part_name,
        production_hours,
        status,
        username)

     # Add new job to the existing jobs list
    jobs.append(new_job)

    # Save updated production records to CSV
    save_jobs(jobs)

    # Confirm successful entry
    print(f"\nProduction job {job_number} added successfully!")


# --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Search Jobs (Searches production record uing regular expressions (pattern that tells python what to look for in the text))

def search_jobs(jobs):
    print("\n" + "=" * 60)
    print("SEARCH PRODUCTION JOBS")
    print("=" * 60)

    if not jobs: # If there are no jobs output  will say no jobs available
        print("No production jobs available to search.")
        return

    search_term = input("Enter search pattern (or CANCEL): ").strip()

    if search_term.upper() == "CANCEL": 
        print("Search cancelled.")
        return

    if not search_term: # Search cannot be blank
        print("Search  cannot be blank.")
        return
    
    
    # Compile the search pattern (preparing work instructions)
    try:
        pattern = re.compile(search_term, re.IGNORECASE)  # re.compile prepares the search pattern and re,IGNORECASE ignores capitalization when matching

    except re.error: #Returns a regex error
        print("Invalid search pattern.")
        return 

    # Search and collect matching production jobs
    matching_jobs = []

    for job in jobs: #Checks if the matching jobs list is empty after searching all product records.
        if pattern.search(job.job_number) or pattern.search(job.part_name):
            matching_jobs.append(job)
    
    # Check if any matching production jobs were found
    if not matching_jobs:
        print("No matching production jobs found.")
        return
    
     # Show the total number of matching production jobs
    print(f"\nMatching Production Jobs: {len(matching_jobs)}")

    # Show matching records using the existing view_jobs function
    view_jobs(matching_jobs)
# --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------




# Updating production jobs (allows updates to be made to specific jobs such as hours, status, and last modified user)

def update_job(jobs, username):

    # Shows the update production job heading
    print("\n" + "=" * 60)
    print("UPDATE PRODUCTION JOB")
    print("=" * 60)

    # Checks whether any production records exist to update
    if not jobs:
        print("No production jobs available to update.")
        return

    # Request the job number the user wants to update also removes surrounding spaces and converts input to uppercase
    job_number = input("Enter job number (or CANCEL): ").strip().upper()

    if job_number == "CANCEL":
        print("Update cancelled.")
        return

    # Stops the user from entering an empty job number
    if not job_number:
        print("Job number cannot be blank.")
        return
    # Creates a variable to store the production job selected for updating
    selected_job = None

    # Goes through (Loop) all existing production records
    for job in jobs:

        # Compares the existing job number with the user's input and also converts the existing job number to uppercase for consistency.
        if job.job_number.upper() == job_number:

            # Stores the exact production job object that was found
            selected_job = job

            # Stops the loop once the correct production job is located
            break

    # Checks whether an exact production job was found
    if selected_job is None:

        # Tells the user that the requested job doesn't exist
        print("Production job not found.")

        # Exits the update function without modifying any records
        return


# shows the current information for the selected production job
    print("\n" + "-" * 60)
    print("SELECTED PRODUCTION JOB")
    print("-" * 60)

    # Shows the existing attributes before any changes are made
    print(f"Job Number: {selected_job.job_number}")
    print(f"Part Name: {selected_job.part_name}")
    print(f"Production Hours: {selected_job.production_hours}")
    print(f"Status: {selected_job.status}")
    print(f"Last Modified By: {selected_job.last_modified_by}")
    print("-" * 60)

# Repeats  until valid production hours are entered
    while True:

        # Requests new production hours and removes surrounding spaces
        hours_input = input("Enter new production hours (or CANCEL): ").strip()

        if hours_input.upper() == "CANCEL":
            print("Update cancelled.")
            return

        try:
            # changes the user's input from a string to a decimal number
            new_hours = float(hours_input)

            # Rejects unexpected numbers such as negatives
            if not math.isfinite(new_hours) or new_hours < 0:
                print("Production hours must be a finite, nonnegative number.")
                continue

            # Exits the validation loop once valid hours are entered
            break

        except ValueError: # Handles input that cannot be converted to a number
            print("Invalid input. Please enter a numerical value.")


    # Repeats the prompt until a valid production status is entered
    while True:

        # Requests the new status and standardizes capitalization
        new_status = input("Enter new status (Open/Closed or CANCEL): ").strip().title()

        # Checks for cancellation regardless of capitalization
        if new_status.upper() == "CANCEL":
            print("Update cancelled.")
            return

        # confirms that the status is either Open or Closed
        if new_status not in ("Open", "Closed"):
            print("Invalid status. Please enter Open or Closed.")
            continue

        # Exits the loop once a valid status is entered
        break

# Apply and check changes to the selected production job

    # Replaces the original production hours with the new hours
    selected_job.production_hours = new_hours

    # Replaces the original status with the new status
    selected_job.status = new_status

    # Records the username of the person modifying the record
    selected_job.last_modified_by = username

    # Saves all production records to the CSV file
    save_jobs(jobs)

    # Confirms that the production job was successfully updated
    print(f"\nProduction job {selected_job.job_number} updated successfully.")

# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------




# Main Program and Option Operations (controls program startup and menu options)
def main():
    jobs = load_jobs()
    username = welcome_screen()

    while True:
        choice = show_menu(username)

        if choice == "1":
            view_jobs(jobs)

        elif choice == "2":
            add_job(jobs, username)

        elif choice == "3":
            search_jobs(jobs)

        elif choice == "4":
            update_job(jobs, username)

        elif choice == "5":
            print(f"\nGoodbye, {username}!")
            break

        else:
            print("Invalid selection. Please try again.")

# --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


# Program Entry Point
if __name__ == "__main__":
    main()