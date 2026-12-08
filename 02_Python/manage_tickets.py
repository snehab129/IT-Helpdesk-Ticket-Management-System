import os
import mysql.connector
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = connection.cursor()

print("===== HELP DESK TICKET MANAGEMENT =====")
print("1. View All Tickets")
print("2. Search Ticket")
print("3. Close Ticket")

choice = input("Enter your choice: ")

if choice == "1":

    cursor.execute("SELECT * FROM tickets")
    tickets = cursor.fetchall()

    for ticket in tickets:
        print(ticket)

elif choice == "2":

    ticket_id = input("Enter Ticket ID: ")

    cursor.execute(
        "SELECT * FROM tickets WHERE ticket_id = %s",
        (ticket_id,)
    )

    ticket = cursor.fetchone()

    if ticket:
        print("Ticket Details:", ticket)
    else:
        print("Ticket not found!")

elif choice == "3":

    ticket_id = input("Enter Ticket ID to close: ")

    cursor.execute(
        "UPDATE tickets SET status = 'Closed' WHERE ticket_id = %s",
        (ticket_id,)
    )

    connection.commit()

    if cursor.rowcount > 0:
        print("Ticket closed successfully!")
    else:
        print("Ticket not found!")

else:
    print("Invalid choice!")

cursor.close()
connection.close()



