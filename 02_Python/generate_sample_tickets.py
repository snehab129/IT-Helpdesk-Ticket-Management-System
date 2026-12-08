
import mysql.connector
import random
import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)
from datetime import datetime, timedelta

# Connect to MySQL
connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = connection.cursor()

# Sample ticket details
employees = [
    "Rahul Sharma", "Priya Patil", "Amit Verma",
    "Sneha Joshi", "Neha Singh", "Rohan Mehta",
    "Pooja Shah", "Karan Gupta", "Anjali More",
    "Vikas Kumar"
]

departments = ["HR", "IT", "Finance", "Sales", "Marketing"]

issues = [
    "Wi-Fi Not Working",
    "Computer Running Slowly",
    "Printer Not Responding",
    "Login Issue",
    "Software Installation",
    "Email Not Working",
    "Keyboard Not Working",
    "System Crashing",
    "Network Connectivity Issue",
    "Password Reset"
]

priorities = ["High", "Medium", "Low"]
statuses = ["Open", "Closed", "In Progress"]

# Generate 94 tickets
tickets = []

for i in range(94):
    employee = random.choice(employees)
    department = random.choice(departments)
    issue = random.choice(issues)
    priority = random.choice(priorities)
    status = random.choice(statuses)

    # Random date within the last 6 months
    days_ago = random.randint(0, 180)
    created_date = datetime.now() - timedelta(days=days_ago)

    tickets.append((
        employee,
        department,
        issue,
        priority,
        status,
        created_date
    ))

# Insert tickets into MySQL
query = """
INSERT INTO tickets
(employee_name, department, issue, priority, status, created_at)
VALUES (%s, %s, %s, %s, %s, %s)
"""

cursor.executemany(query, tickets)
connection.commit()

print("94 sample tickets inserted successfully!")
print("Total sample tickets:", cursor.rowcount)

cursor.close()
connection.close()

