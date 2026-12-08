import mysql.connector
import mysql.connector
import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

connection = None
cursor = None

try:
    connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

    cursor = connection.cursor(buffered=True)

    print("===== IT TROUBLESHOOTING GUIDE =====")

    issue = input("Enter the issue name: ").strip()

    query = """
    SELECT issue_name, possible_cause, solution
    FROM troubleshooting_guide
    WHERE issue_name = %s
    """

    cursor.execute(query, (issue,))
    result = cursor.fetchone()

    if result:
        print("\nIssue:", result[0])
        print("Possible Cause:", result[1])
        print("Solution:", result[2])
    else:
        print("Issue not found in the knowledge base.")

except mysql.connector.Error as error:
    print("Database error:", error)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()