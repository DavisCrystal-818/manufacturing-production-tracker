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



