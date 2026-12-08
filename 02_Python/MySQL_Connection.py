
import mysql.connector
from dotenv import load_dotenv
import os
from pathlib import Path

# Load .env from the main project folder
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

connection = None

try:
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    if connection.is_connected():
        print("MySQL database connected successfully!")

except mysql.connector.Error as error:
    print("Connection error:", error)

finally:
    if connection is not None and connection.is_connected():
        connection.close()
        print("Database connection closed.")