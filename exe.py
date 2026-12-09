
import mysql.connector

def run_query(sql):
    connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="kodkod",
    database="school",
    use_pure=True
    )
    try:
        cursor = connection.cursor()
        cursor.execute(sql)
        print("OK:", "->", cursor.fetchall())
        connection.commit()
    finally:
        connection.close()

# database_and_mysql_exercise
# exe 1 
