# Manufacturing Production Tracker - Automated Testing
# CSC121 - Final Project
# Purpose: Check application functionality using pytest

# Importing pytest and production_tracker.py
import pytest
import production_tracker as tracker
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# ------------------------------------------------------------
# TEST PRODUCTION JOB CLASS
# ------------------------------------------------------------
def test_production_job():

    # Creates a fake production job object for testing
    job = tracker.ProductionJob(
        "JOB-9001",
        "Test Assembly",
        10.5,
        "Open",
        "TestUser"
    )

    # Verifies that each attribute contains the expected value
    assert job.job_number == "JOB-9001"
    assert job.part_name == "Test Assembly"
    assert job.production_hours == 10.5
    assert job.status == "Open"
    assert job.last_modified_by == "TestUser"

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    
# ------------------------------------------------------------
# TEST PRODUCTION JOB CLASS
# ------------------------------------------------------------

def test_production_job():

    # Creates a fake production job for testing
    job = tracker.ProductionJob(
        "JOB-9001",
        "Test Assembly",
        10.5,
        "Open",
        "TestUser")

    # Checks that each attribute has the expected value
    assert job.job_number == "JOB-9001"
    assert job.part_name == "Test Assembly"
    assert job.production_hours == 10.5
    assert job.status == "Open"
    assert job.last_modified_by == "TestUser"

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# ------------------------------------------------------------
# TEST CSV FILE OPERATIONS
# ------------------------------------------------------------

def test_save_and_load_jobs(tmp_path, monkeypatch):

    # Creates a temporary CSV file path specifically for testing
    test_file = tmp_path / "test_production_jobs.csv"

    # Temporarily redirects the application to the test CSV file
    monkeypatch.setattr(tracker, "CSV_FILE", str(test_file))

    # Creates fake production records for testing
    jobs = [
        tracker.ProductionJob(
            "JOB-9001", "Test Panel", 10.5, "Open", "TestUser"
        ),
        tracker.ProductionJob(
            "JOB-9002", "Test Door", 8.0, "Closed", "TestUser"
        )
    ]

    # Saves the fake records to the temporary CSV file
    tracker.save_jobs(jobs)

    # Verifies that the CSV file was created
    assert test_file.exists()

    # Loads the saved production records back into Python
    loaded_jobs = tracker.load_jobs()

    # Verifies that both production records were loaded
    assert len(loaded_jobs) == 2

    # Verifies the accuracy of the first saved production record
    assert loaded_jobs[0].job_number == "JOB-9001"
    assert loaded_jobs[0].part_name == "Test Panel"
    assert loaded_jobs[0].production_hours == 10.5
    assert loaded_jobs[0].status == "Open"
    assert loaded_jobs[0].last_modified_by == "TestUser"

    # Verifies the accuracy of the second saved production record
    assert loaded_jobs[1].job_number == "JOB-9002"
    assert loaded_jobs[1].part_name == "Test Door"
    assert loaded_jobs[1].production_hours == 8.0
    assert loaded_jobs[1].status == "Closed"
    assert loaded_jobs[1].last_modified_by == "TestUser"


def test_load_missing_csv(tmp_path, monkeypatch): # tmp_path is a temporary directory for testing  while monkeypatch changes application variables or behavior during testing and restores them afterward.

    # Creates a path to a CSV file that does not exist
    test_file = tmp_path / "missing.csv"

    # Redirects the application to the nonexistent CSV file
    monkeypatch.setattr(tracker, "CSV_FILE", str(test_file))

    # Verifies that the application returns an empty list instead of crashing
    assert tracker.load_jobs() == []
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


# ------------------------------------------------------------
# TEST ADD PRODUCTION JOB
# ------------------------------------------------------------

def test_add_job(tmp_path, monkeypatch):

    # Creates a temporary CSV file to protect the original data
    test_file = tmp_path / "test_production_jobs.csv"

    # Redirects the application to the temporary CSV file
    monkeypatch.setattr(tracker, "CSV_FILE", str(test_file))

    # Creates an empty production jobs list
    jobs = []

    # Creates simulated user inputs in the order requested
    inputs = iter(["JOB-9003", "Test Frame", "12.5", "Open"])

    # Replaces manual keyboard input with simulated test inputs
    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))

    # Executes the add production job function
    tracker.add_job(jobs, "TestUser")

    # Verifies that exactly one production job was added
    assert len(jobs) == 1

    # Verifies that all attributes were assigned correctly
    assert jobs[0].job_number == "JOB-9003"
    assert jobs[0].part_name == "Test Frame"
    assert jobs[0].production_hours == 12.5
    assert jobs[0].status == "Open"
    assert jobs[0].last_modified_by == "TestUser"

    # Verifies that the production record was saved to the CSV
    loaded_jobs = tracker.load_jobs()
    assert len(loaded_jobs) == 1
    assert loaded_jobs[0].job_number == "JOB-9003"
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# ------------------------------------------------------------
# TEST CANCELLATIONS
# ------------------------------------------------------------

def test_add_job_cancel(tmp_path, monkeypatch):

    # Creates a temporary CSV file path
    test_file = tmp_path / "test_production_jobs.csv"

    # Protects the original production CSV file
    monkeypatch.setattr(tracker, "CSV_FILE", str(test_file))

    # Creates an empty production jobs list
    jobs = []

    # Simulates cancellation after entering a job number
    inputs = iter(["JOB-9003", "CANCEL"])

    # Replaces manual input with simulated input
    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))

    # Executes the add production job function
    tracker.add_job(jobs, "TestUser")

    # Checks that no production records were added
    assert len(jobs) == 0

    # Checks that no CSV file was created
    assert not test_file.exists()
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# ------------------------------------------------------------
# TEST SEARCHING (SUCCESSFUL SEARCHES)
# ------------------------------------------------------------

def test_search_jobs(monkeypatch, capsys):

    # Creates fake production records to search
    jobs = [
        tracker.ProductionJob(
            "JOB-9001", "Test Panel", 10.5, "Open", "TestUser"),
        tracker.ProductionJob(
            "JOB-9002", "Test Door", 8.0, "Closed", "TestUser")]

    # Simulates a search using uppercase letters
    monkeypatch.setattr("builtins.input", lambda prompt: "PANEL")

    # Executes the search function
    tracker.search_jobs(jobs)

    # Grabs and looks at the information printed to the terminal
    output = capsys.readouterr().out

    # Checks that the correct production record was shown
    assert "JOB-9001" in output
    assert "Test Panel" in output

    # Checks that the unrelated production record was not shown
    assert "JOB-9002" not in output

    # Checks that the original jobs list remains unchanged
    assert len(jobs) == 2


# ------------------------------------------------------------
# TEST SEARCHING (UNSUCCESSFUL SEARCHES)
# ------------------------------------------------------------
def test_search_no_match(monkeypatch, capsys):

    # Creates a fake production record
    jobs = [tracker.ProductionJob("JOB-9001", "Test Panel", 10.5, "Open", "TestUser")]

    # Simulates searching for a nonexistent production job
    monkeypatch.setattr("builtins.input", lambda prompt: "JOB-9999")

    # Executes the search function
    tracker.search_jobs(jobs)

    # Captures the terminal output
    output = capsys.readouterr().out

    # Verifies that the appropriate message was displayed
    assert "No matching production jobs found." in output

#--------------------------------------------------------------------------------------------------------------------------------------

# ------------------------------------------------------------
# TEST SEARCHING (UNSUCCESSFUL SEARCHES)
# ------------------------------------------------------------

def test_search_invalid_regex(monkeypatch, capsys):

    # Creates a fake production record
    jobs = [tracker.ProductionJob("JOB-9001", "Test Panel", 10.5, "Open", "TestUser")]

    # Simulates entering an invalid regular expression
    monkeypatch.setattr("builtins.input", lambda prompt: "[")

    # Executes the search function
    tracker.search_jobs(jobs)

    # Captures the terminal output
    output = capsys.readouterr().out

    # Verifies that the error was handled without crashing
    assert "Invalid search pattern." in output

#--------------------------------------------------------------------------------------------------------------------------------------
# ------------------------------------------------------------
# TEST INVALID REGULAR EXPRESSIONS
# ------------------------------------------------------------

def test_search_invalid_regex(monkeypatch, capsys):

    # Creates a fake production record
    jobs = [tracker.ProductionJob("JOB-9001", "Test Panel", 10.5, "Open", "TestUser")]

    # Simulates entering an invalid regular expression
    monkeypatch.setattr("builtins.input", lambda prompt: "[")

    # Executes the search function
    tracker.search_jobs(jobs)

    # Grabs the terminal output
    output = capsys.readouterr().out

    # Verifies that the error was handled without crashing
    assert "Invalid search pattern." in output

#--------------------------------------------------------------------------------------------------------------------------------------
# ------------------------------------------------------------
# TESTING UPDATES SUCCESSFUL
# ------------------------------------------------------------
# ------------------------------------------------------------
# TEST UPDATE PRODUCTION JOB
# ------------------------------------------------------------

def test_update_job(tmp_path, monkeypatch):

    # Creates a temporary CSV file path to protect original data
    test_file = tmp_path / "test_production_jobs.csv"

    # Redirects the application to the temporary CSV file
    monkeypatch.setattr(tracker, "CSV_FILE", str(test_file))

    # Creates a fake production record
    jobs = [tracker.ProductionJob("JOB-9001", "Test Panel", 10.5, "Open", "TestUser")]

    # Simulates selecting a job and entering new information
    inputs = iter(["JOB-9001", "15.5", "Closed"])

    # Replaces manual keyboard input with simulated input
    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))

    # Executes the update function using a different username
    tracker.update_job(jobs, "UpdatedUser")

    # Checks that the correct attributes were modified
    assert jobs[0].production_hours == 15.5
    assert jobs[0].status == "Closed"
    assert jobs[0].last_modified_by == "UpdatedUser"

    # Checks that the original identifying information remains unchanged
    assert jobs[0].job_number == "JOB-9001"
    assert jobs[0].part_name == "Test Panel"

    # Reloads the saved CSV to verify that changes were saved
    loaded_jobs = tracker.load_jobs()

    assert len(loaded_jobs) == 1
    assert loaded_jobs[0].production_hours == 15.5
    assert loaded_jobs[0].status == "Closed"
    assert loaded_jobs[0].last_modified_by == "UpdatedUser"

#--------------------------------------------------------------------------------------------------------------------------------------
# ------------------------------------------------------------
# TESTING UPDATES CANELLATION
# ------------------------------------------------------------
def test_update_job_cancel(tmp_path, monkeypatch):

    # Creates a temporary CSV file path
    test_file = tmp_path / "test_production_jobs.csv"

    # Protects the original production CSV file
    monkeypatch.setattr(tracker, "CSV_FILE", str(test_file))

    # Creates a fictional production record
    jobs = [tracker.ProductionJob("JOB-9001", "Test Panel", 10.5, "Open", "TestUser")]

    # Saves the original production record
    tracker.save_jobs(jobs)

    # Stores the original CSV contents for comparison
    original_data = test_file.read_text(encoding="utf-8")

    # Simulates cancellation after entering new production hours
    inputs = iter(["JOB-9001", "20", "CANCEL"])

    # Replaces manual input with simulated input
    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))

    # Executes the update function
    tracker.update_job(jobs, "UpdatedUser")

    # Verifies that the original object was not modified
    assert jobs[0].production_hours == 10.5
    assert jobs[0].status == "Open"
    assert jobs[0].last_modified_by == "TestUser"

    # Verifies that the CSV file remains unchanged
    assert test_file.read_text(encoding="utf-8") == original_data
    
#--------------------------------------------------------------------------------------------------------------------------------------