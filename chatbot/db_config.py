import mysql.connector

def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",         # change if needed
        password="Scientist@$2024BIT",  # replace with your actual MySQL password
        database="chatbot_db"     # we’ll create this next
    )
    return connection
