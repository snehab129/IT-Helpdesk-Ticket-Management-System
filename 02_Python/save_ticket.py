import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)
import mysql.connector

connection = None
cursor = None

try:
    connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

    cursor = connection.cursor()

    print("===== IT HELPDESK TICKET SYSTEM =====")
    employee_name = input("Employee name: ").strip()
    department = input("Department: ").strip()
    issue = input("Technical issue: ").strip()

    print("\nSelect Priority:")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    choice = input("Enter choice: ").strip()

    priorities = {
        "1": "High",
        "2": "Medium",
        "3": "Low"
    }

    if not employee_name or not department or not issue:
        print("ERROR: All fields are compulsory!")

    elif choice not in priorities:
        print("ERROR: Invalid priority!")

    else:
        priority = priorities[choice]

        query = """
        INSERT INTO tickets
        (employee_name, department, issue, priority)
        VALUES (%s, %s, %s, %s)
        """

        values = (employee_name, department, issue, priority)

        cursor.execute(query, values)
        connection.commit()

        print("\nTicket saved successfully!")
        print("Generated Ticket ID:", cursor.lastrowid)

except mysql.connector.Error as error:
    print("Database error:", error)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()
