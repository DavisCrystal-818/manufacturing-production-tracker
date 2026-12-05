# Manufacturing Production Tracker

**Created by:** Crystal Davis  
**Course:** CSC121-01E  
**Project:** Final Project- EXAM  
**Programming Language:** Python

## About My Project
I created this program based on my experience working in
manufacturing as a Production Manager.

The purpose of this program is to help users keep track of
production jobs, production hours, and job statuses.

All production information used in this project is fictional.
No actual company or employee information was used.

## What Can This Program Do?

- View production jobs.
- Add new production jobs.
- Search for jobs by job number or part name.
- Update production hours and job status.
- Keep track of who last updated a job.
- Save information for future use.
- Handle incorrect user entries.
- Allow users to cancel an operation.

## Project Files

| File | What It Does |
| --- | --- |
| production_tracker.py | Runs the program |
| production_jobs.csv | Stores production information |
| test_production_tracker.py | Tests the program |
| requirements.txt | Lists what needs to be installed |
| README.md | Explains how to use the program |
| .gitignore | Keeps unnecessary files out of GitHub |
| tests.yml | Automatically runs tests through GitHub |

## What You Need

- Python 3.14
- Git
- Access to my private GitHub repository

## How to Install the Program

### Step 1: Download the project from GitHub

Open your terminal and enter:

```bash
git clone --branch development https://github.com/DavisCrystal-818/manufacturing-production-tracker.git
```

### Step 2: Open the project folder

```bash
cd manufacturing-production-tracker
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Install the required software

For Windows:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

For Mac or Linux:

```bash
.venv/bin/python -m pip install -r requirements.txt
```

## How to Run the Program

For Windows:

```powershell
.\.venv\Scripts\python.exe production_tracker.py
```

For Mac or Linux:

```bash
.venv/bin/python production_tracker.py
```

Once the program opens, follow the instructions on the
screen and enter your username. (In this case would be your name)

## Main Menu
1. View Production Jobs
2. Add Production Job
3. Search Production Jobs
4. Update Production Job
5. Exit

Enter the number that matches what you would like to do.

Production hours must be valid numbers and cannot be negative.
Job statuses must be either Open or Closed.

You can enter CANCEL when prompted if you no longer wish
to complete an operation.

## Searching for Jobs

I used regular expressions to allow users to search for
production jobs without having to enter the entire job
number or part name.

For example:

- Enter panel to find jobs containing the word panel.
- Enter JOB-1001 to search for that job number.
- Enter ^JOB to find job numbers beginning with JOB.

Searches work with both uppercase and lowercase letters.

## Updating Jobs

Enter the exact job number you would like to update.

You can change the production hours and job status.
The new production hours will replace the previous hours.

The program will also save your username so that users
can see who last updated the job.

## Saving Information

The program uses a CSV file to save production information.

When a user adds or updates a job, the information is saved.

The saved information will still be available when the
program is closed and reopened.

## Testing the Program

I tested the program manually and also created 10 automated
tests using pytest.

The tests check that:

- Production information is stored correctly.
- Information can be saved and loaded.
- The program handles a missing CSV file.
- New jobs can be added.
- Jobs can be searched and updated.
- Incorrect search patterns are handled.
- Operations can be cancelled without saving changes.

To run the tests on Windows:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

For Mac or Linux:

```bash
.venv/bin/python -m pytest -v
```

The tests use temporary files so that they do not change
the original production information.

## GitHub Actions

I set up GitHub Actions to automatically test my program
when changes are pushed to GitHub or when a pull request
is created or updated for the main branch.

This helps me catch problems before merging my work
into the main branch.

## Development Process

Throughout this project, I followed the four steps
covered in CSC121:

1. Plan
2. Code
3. Build
4. Test

- Google AI and ChatGPT were used to help me understand
  programming concepts, simplify technical language,
  provide examples, help troubleshoot complicated errors, and learn
  how to set up automated testing through GitHUb.  

- I reviewed previous CSC121 course materials and assignments
  to refresh my memory and apply what I learned throughout
  the semester.

- Allowed co-worker of Computer Science Major to check my work and help me with troubleshooting errors, Justin Trim.

## Learning Resources

- GitHub Documentation - Building and Testing Python
  https://docs.github.com/en/actions/tutorials/build-and-test-code/python

- GitHub Actions Quickstart
  https://docs.github.com/en/actions/get-started/quickstart

- Book Tracker assignment - Used as a reference for
  organizing records, creating functions, and building
  a menu-driven program, and automated pytests.

## Course Resources and Previous Assignments

- Book Tracker assignment - Used as a reference for
  organizing records, creating functions, and building
  a menu-driven program.